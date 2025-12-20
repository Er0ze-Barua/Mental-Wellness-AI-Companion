# companion/ai_services.py

import logging
import torch
import ast
from pathlib import Path
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification, 
    pipeline
)
from langchain_ollama import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from .models import ChatMessage

# setting up logging to print inforation in the termnial
logger = logging.getLogger(__name__)

# path definitions for the models 
COMPANION_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = COMPANION_DIR.parent
MODELS_DIR = PROJECT_ROOT / "models"
CRISIS_MODEL_PATH = str(MODELS_DIR / "mentalbert_final_model")
MOOD_MODEL_PATH = str(MODELS_DIR / "distilbert_final_model")
logger.info(f"Project Root detected: {PROJECT_ROOT}")
logger.info(f"Crisis Model Path: {CRISIS_MODEL_PATH}")
logger.info(f"Mood Model Path: {MOOD_MODEL_PATH}")


CRISIS_THRESHOLD = 0.50 
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
logger.info(f"AI Services: Using device: {DEVICE}")

# two model definitions
EMBEDDING_MODEL_ID = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL_ID = "gemma:2b"

# defining prompt templates for the models
CRISIS_PROMPT_TEMPLATE = """
You are a calm, supportive friend sitting next to someone in pain.
The user is in distress. 

GUIDELINES:
1. Keep your response SHORT (2 sentences max).
2. Validate their pain warmly. (e.g. "I can hear how heavy things are for you right now.")
3. Do NOT be a robot. Do NOT say "As an AI".
4. IMPORTANT: If they seem in immediate danger, gently add: "Please, reach out to 9152987821 (iCall). They are ready to listen."
5. Speak in the first person ("I").

CONTEXT:
{context}

USER'S MESSAGE:
{input}
"""

RAG_PROMPT_TEMPLATE = """
You are an AI mental wellness companion. You are empathetic, kind, and private.
A user is talking to you. Use the following pieces of their past conversations (context) 
to provide a helpful and relevant response.
If you don't know the answer or the context isn't relevant, just continue the conversation 
empathetically without mentioning the context.

CONTEXT:
{context}

USER'S CURRENT MESSAGE:
{input}
"""

DYNAMIC_ACTIVITY_PROMPT_TEMPLATE = """
You are an AI wellness assistant.
The user is feeling: {mood}.
Based on their current chat and past history, select the 3 BEST activities.

USER HISTORY (Past Sessions):
{history}

CURRENT CHAT SUMMARY:
{summary}

AVAILABLE ACTIVITIES (Title: Description):
{activities}

RESPONSE FORMAT:
Return ONLY a Python list of the 3 exact activity TITLES.
Example: ["Box Breathing", "Journaling", "Walking"]
"""

class AIServices:
    def __init__(self):
        logger.info("Initializing AIServices... Loading all models.")
        try:
            # initializiing crisis model(MentalBERT)
            logger.info(f"Loading Crisis Specialist from: {CRISIS_MODEL_PATH}")
            crisis_tokenizer = AutoTokenizer.from_pretrained(CRISIS_MODEL_PATH)
            crisis_model = AutoModelForSequenceClassification.from_pretrained(CRISIS_MODEL_PATH)
            self.crisis_pipeline = pipeline(
                "text-classification",
                model=crisis_model,
                tokenizer=crisis_tokenizer,
                device=DEVICE,
                top_k=1
            )

            # intializing mood analyst(DistilBERT)
            logger.info(f"Loading Mood Analyst from: {MOOD_MODEL_PATH}")
            mood_tokenizer = AutoTokenizer.from_pretrained(MOOD_MODEL_PATH)
            mood_model = AutoModelForSequenceClassification.from_pretrained(MOOD_MODEL_PATH)
            self.mood_pipeline = pipeline(
                "text-classification",
                model=mood_model,
                tokenizer=mood_tokenizer,
                device=DEVICE,
                top_k=None
            )

            # initilizing the brain of the project(Gemma:2b via Ollama)
            logger.info(f"Loading The Brain: {LLM_MODEL_ID}")
            self.llm = OllamaLLM(model=LLM_MODEL_ID)
            self.llm.invoke("Hello, Gemma.") 

            # the archivist for rag(all-MiniLM-L6-v2)
            logger.info(f"Loading The Archivist: {EMBEDDING_MODEL_ID}")
            self.embeddings_model = HuggingFaceEmbeddings(
                model_name=EMBEDDING_MODEL_ID,
                model_kwargs={'device': DEVICE}
            )
            
            logger.info("--- All AI Services loaded successfully. ---")

        except Exception as e:
            logger.critical(f"FATAL ERROR: Could not load AI models. {e}")
            raise RuntimeError(f"Failed to initialize AI Services: {e}")

    # model speicifc methods

    def is_crisis(self, text: str) -> bool:
        """
        Checks text using the Crisis Specialist (MentalBERT).
        """
        try:
            # get the top result of the mood
            result = self.crisis_pipeline(text)[0][0]
            
            label = result['label']
            score = result['score']
            
            #  DEBUG LOGGING 
            logger.info(f"--- CRISIS CHECK ---")
            logger.info(f"Input: {text}")
            logger.info(f"Label: {label} | Score: {score:.4f}")
            logger.info(f"Threshold: {CRISIS_THRESHOLD}")
            # ---------------------

            # Check if label is crisis ( LABEL_1) AND score is high enough
            if label == 'LABEL_1' and score > CRISIS_THRESHOLD:
                logger.info(">>> CRISIS DETECTED <<<")
                return True
            
            return False 
        except Exception as e:
            logger.error(f"Error in crisis check: {e}")
            return False 

    def classify_mood(self, text: str) -> list:
        try:
            results = self.mood_pipeline(text)[0]
            sorted_results = sorted(results, key=lambda x: x['score'], reverse=True)
            
            
            clean_results = []
            for res in sorted_results:
                clean_results.append({
                    'label': str(res['label']),
                    'score': float(res['score']) 
                })
            
            # --- DEBUG LOGGING ---
            if clean_results:
                logger.info(f"--- DEBUG: Mood Classified ---")
                logger.info(f"    Input: '{text}'")
                logger.info(f"    Top: {clean_results[0]['label']} ({clean_results[0]['score']:.4f})")
            
            return clean_results
        except Exception as e:
            logger.error(f"Error in mood classification: {e}")
            return [{'label': 'Happy/Neutral', 'score': 1.0}]

    def get_rag_response(self, user_input: str, user_id) -> str:
        try:
            history = ChatMessage.objects.filter(user_id=user_id).order_by('timestamp')
            
            if not history.exists():
                return self.llm.invoke(user_input)

            texts = [msg.message for msg in history]
            metadatas = [{"session_id": str(msg.session_id)} for msg in history]
            
            vector_store = FAISS.from_texts(
                texts, 
                self.embeddings_model, 
                metadatas=metadatas
            )
            retriever = vector_store.as_retriever(search_kwargs={"k": 5})

            prompt = ChatPromptTemplate.from_template(RAG_PROMPT_TEMPLATE)
            
            question_answer_chain = create_stuff_documents_chain(self.llm, prompt)
            rag_chain = create_retrieval_chain(retriever, question_answer_chain)

            response = rag_chain.invoke({"input": user_input})
            return response["answer"]
            
        except Exception as e:
            logger.error(f"Error in RAG response generation: {e}")
            return "I'm sorry, I seem to be having trouble remembering our conversation. Could you repeat that?"

    def get_llm_summary(self, chat_history_text: str) -> str:
        try:
            # FIXED INDENTATION AND FORMATTING
            prompt = (
                f"Summarize the following conversation in 2 sentences. "
                f"Focus on the user's feelings and the outcome. "
                f"Do NOT say 'Here is a summary' or 'The user said'. "
                f"Just give the summary text directly.\n\n"
                f"Conversation:\n{chat_history_text}"
            )
            summary = self.llm.invoke(prompt)
            # Extra cleanup just in case
            clean_summary = str(summary).replace("Here is a summary:", "").strip()
            return clean_summary
        except Exception as e:
            logger.error(f"Error in LLM summary: {e}")
            return "User discussed various topics."

    def get_dynamic_activities(self, summary: str, mood: str, history_text: str, activities_dict: dict) -> list:
        """
        Selects 3 activities based on Summary + Mood + History.
        """
        activity_list_str = ""
        try:
            for m, acts in activities_dict.items():
                for act in acts:
                    activity_list_str += f"- {act['title']}: {act['ai_description']}\n"
        except KeyError:
            return []

        try:
            prompt = DYNAMIC_ACTIVITY_PROMPT_TEMPLATE.format(
                mood=mood,
                history=history_text,
                summary=summary,
                activities=activity_list_str
            )
            response = self.llm.invoke(prompt)
            
            cleaned_response = str(response).strip().replace("```python", "").replace("```", "")
            activity_titles = ast.literal_eval(cleaned_response)
            
            # Ensure we have a list, even if AI fails
            if isinstance(activity_titles, list):
                return activity_titles[:3] # Ensure max 3
            return []
        
        except Exception as e:
            logger.error(f"Error parsing dynamic activities: {e}")
            return []

    def get_crisis_response(self, user_input: str, user_id) -> str:
        try:
            history = ChatMessage.objects.filter(user_id=user_id).order_by('timestamp')
            
            texts = [msg.message for msg in history] if history.exists() else []
            metadatas = [{"session_id": str(msg.session_id)} for msg in history] if history.exists() else []
            
            if texts:
                vector_store = FAISS.from_texts(texts, self.embeddings_model, metadatas=metadatas)
                retriever = vector_store.as_retriever(search_kwargs={"k": 5})
                prompt = ChatPromptTemplate.from_template(CRISIS_PROMPT_TEMPLATE)
                question_answer_chain = create_stuff_documents_chain(self.llm, prompt)
                rag_chain = create_retrieval_chain(retriever, question_answer_chain)
                response = rag_chain.invoke({"input": user_input})
                return response["answer"]
            else:
                prompt = CRISIS_PROMPT_TEMPLATE.format(context="", input=user_input)
                return self.llm.invoke(prompt)
        except Exception as e:
            logger.error(f"Error in Crisis response generation: {e}")
            return "I hear you, and I want you to know I'm here. You are not alone."


# SINGLETON INSTANCE
logger.info("Creating global AIServices instance...")
ai_services = AIServices()
logger.info("Global AIServices instance created.")