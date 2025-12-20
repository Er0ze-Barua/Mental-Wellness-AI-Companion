# 🌿 AI-Powered Mental Wellness Companion
**A Privacy-First, Multi-Model Intelligent System for Emotional Support & Crisis Detection.**

## 📖 The Problem & Our Mission
Existing AI mental health solutions often rely on cloud processing, raising significant privacy concerns. This project introduces a **100% Offline AI Architecture**, ensuring no conversation ever leaves the user's device, providing a truly private "Safe Space" for support.

---

## 💻 Developed for Accessibility (Low-Resource Optimization)
To ensure this tool can reach users regardless of their hardware, we specifically optimized the system for mid-range consumer devices:
* **Target Hardware:** Tested and optimized for systems with **8GB - 16GB RAM**.
* **Optimization:** Replaced the heavy Mistral 7B (>16GB RAM required) with **Gemma-2b** via Ollama.
* **Efficiency:** Used **Quantized 4-bit weights** to ensure smooth conversational inference without a dedicated high-end GPU.
* **Architecture:** Decentralized "Specialist Team" design prevents memory bottlenecks by loading models only when required.

---

## 📊 Datasets Used
The intelligence of the system is built upon large-scale, domain-specific open datasets to ensure linguistic accuracy in mental health contexts:
* **Crisis Detection:** Trained on **232,000 lines** of data from the **Reddit SuicideWatch Dataset**.
* **Emotion Analysis:** Trained on **211,000 lines** from the **GoEmotions Dataset** (Google Research).
* **Why this matters:** Using these specific datasets allowed us to achieve a **0.9823 Critical Recall** in crisis interception, far outperforming generic, non-specialized models.

---

## 🧠 The "Specialist Team" Architecture
We orchestrate four distinct models to handle different layers of the user experience:
1.  **Gemma:2b (Ollama):** The core conversational "brain" for empathetic dialogue.
2.  **MentalBERT:** The Safety Gatekeeper, optimized for suicide risk interception.
3.  **DistilBERT:** Real-time emotion classifier driving the adaptive UI.
4.  **all-MiniLM-L6-v2:** Generates semantic embeddings for session-persistent memory.

---

## 🛡️ Safety & Ethics: Session Isolation
The system utilizes a **Finite State Machine (FSM)** to guide users. If **MentalBERT** detects high-risk ideation, the FSM triggers a **Session Isolation Protocol**, shifting the UI to a de-escalation theme with immediate professional helpline resources.

## 📈 Evaluation Results
* **Crisis Recall:** **0.9823** (Exceeding the 95% safety target).
* **Crisis F1-Score:** **0.9846**.
* **Emotion F1-Score:** **0.6724**.

---

## 🛠️ Local Setup
1. **Ollama:** Install [Ollama](https://ollama.ai/) and run `ollama pull gemma:2b`.
2. **Environment:** Clone this repo and install dependencies.
3. **Database:** Run `python manage.py migrate` to set up your private local SQLite store.
4. **Launch:** Run `python manage.py runserver`.
