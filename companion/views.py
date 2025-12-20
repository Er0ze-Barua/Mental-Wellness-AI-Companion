# companion/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
import uuid
import json
import random
import threading

# Forms
from .forms import UserRegisterForm

# Core App Imports
from .ai_services import ai_services 
from .models import ChatMessage, UserProfile, SessionSummary
from .activities import ACTIVITIES

# Helper: Build a fast lookup map for activities ---
try:
    ALL_ACTIVITIES_MAP = {
        act['title']: act
        for acts_list in ACTIVITIES.values()
        for act in acts_list
    }
except KeyError as e:
    raise RuntimeError(f"Failed to build activity map. Check 'activities.py'. Is 'title' a key in every activity? Error: {e}")


# AUTHENTICATION PART OF VIEWS FLE

def register_view(request):
    if request.method == 'POST':
        # grab the data manually from HTML inputs
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        pin = request.POST.get('security_pin')
        
        # calidation checks of the input information
        if User.objects.filter(username=username).exists():
            return render(request, 'companion/register.html', {'error': 'Username already exists.'})
        
        if not pin or len(pin) != 4 or not pin.isdigit():
            return render(request, 'companion/register.html', {'error': 'PIN must be exactly 4 digits.'})

        try:
            # creating user
            user = User.objects.create_user(username=username, email=email, password=password)
            
            # create profile with PIN
            UserProfile.objects.create(user=user, security_pin=pin)
            
            # login & redirect
            login(request, user)
            return redirect('intro')
            
        except Exception as e:
            return render(request, 'companion/register.html', {'error': f"Error creating account: {e}"})

    return render(request, 'companion/register.html')

def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        
        # manual authentication
        user = authenticate(request, username=u, password=p)
        
        if user is not None:
            login(request, user)
            return redirect('intro')
        else:
            return render(request, 'companion/login.html', {'error': 'Invalid username or password.'})

    return render(request, 'companion/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def reset_password_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        pin = request.POST.get('security_pin')
        new_password = request.POST.get('new_password')
        
        try:
            user = User.objects.get(username=username)
            # check PIN for security
            if hasattr(user, 'userprofile') and user.userprofile.security_pin == pin:
                user.set_password(new_password)
                user.save()
                return redirect('login')
            else:
                return render(request, 'companion/reset_password.html', {'error': 'Invalid Security PIN.'})
        except User.DoesNotExist:
             return render(request, 'companion/reset_password.html', {'error': 'User not found.'})
            
    return render(request, 'companion/reset_password.html')


# CORE PART OF VIEWS FILE 

@login_required(login_url='login')
def intro_view(request):
    if request.method == 'GET':
        keys_to_clear = ['mood_confirm_attempts', 'mood_results', 'user_text', 'chat_summary', 'final_mood']
        for key in keys_to_clear:
            if key in request.session:
                del request.session[key]
        
        request.session['mood_confirm_attempts'] = 0
        return render(request, 'companion/intro.html')

    if request.method == 'POST':
        user_text = request.POST.get('user_text', '').strip()
        if not user_text:
            return redirect('intro')

        # CRISIS DETECTION
        if ai_services.is_crisis(user_text):
            session_id = request.session.get('chat_session_id')
            # forcing new crisis session ID for isolation
            crisis_session_id = str(uuid.uuid4())
            request.session['chat_session_id'] = crisis_session_id 
            
            ChatMessage.objects.create(
                user=request.user, sender='user', message=user_text, session_id=crisis_session_id
            )
            
            ai_response = ai_services.get_crisis_response(user_text, request.user.id)
            
            ChatMessage.objects.create(
                user=request.user, sender='ai', message=ai_response, session_id=crisis_session_id
            )
            
            # save history
            SessionSummary.objects.create(
                user=request.user,
                detected_mood="CRISIS",
                conversation_summary=f"Crisis trigger detected: '{user_text}'",
                is_crisis=True
            )
            
            return redirect('crisis_chat')
        
        # normal flow of the program
        # Force fresh session ID for normal chat
        normal_session_id = str(uuid.uuid4())
        request.session['normal_session_id'] = normal_session_id

        # save intro message
        ChatMessage.objects.create(
            user=request.user, sender='user', message=user_text, session_id=normal_session_id
        )

        mood_results = ai_services.classify_mood(user_text)
        
        request.session['user_text'] = user_text
        request.session['mood_results'] = mood_results
        request.session['mood_confirm_attempts'] = 0
        request.session.modified = True 
        
        return redirect('mood_confirm')

    return render(request, 'companion/intro.html')


@login_required(login_url='login')
def crisis_chat_view(request):
    session_id = request.session.get('chat_session_id')
    if not session_id:
        session_id = str(uuid.uuid4())
        request.session['chat_session_id'] = session_id

    if request.method == "POST":
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        user_text = request.POST.get("user_text", "").strip()
        
        if user_text:
            ChatMessage.objects.create(
                user=request.user, sender='user', message=user_text, session_id=session_id
            )

            ai_response = ai_services.get_crisis_response(user_text, request.user.id)

            ChatMessage.objects.create(
                user=request.user, sender='ai', message=ai_response, session_id=session_id
            )
            
            if is_ajax:
                return JsonResponse({'status': 'success', 'message': ai_response, 'sender': 'ai'})
                
        return redirect('crisis_chat')

    current_chat_history = ChatMessage.objects.filter(
        user=request.user, session_id=session_id
    ).order_by('timestamp')

    context = {"chat_history": current_chat_history}
    return render(request, "companion/crisis_chat.html", context)


@login_required(login_url='login')
def mood_confirm_view(request):
    mood_results = request.session.get('mood_results')
    attempts = request.session.get('mood_confirm_attempts', 0)

    if not mood_results:
        return redirect('intro')

    try:
        current_guess = mood_results[attempts]['label']
    except IndexError:
        return _redirect_to_default_chat(request)

    # pre-heat Gemma logic
    def wake_up_gemma():
        try:
            ai_services.llm.invoke("system wake up")
        except:
            pass
    threading.Thread(target=wake_up_gemma).start()

    if request.method == 'POST':
        user_choice = request.POST.get('confirmation')

        if user_choice == 'yes':
            request.session['final_mood'] = current_guess
            request.session['mood_confirm_attempts'] = 0
            return redirect('activity_select')
        else:
            attempts += 1
            request.session['mood_confirm_attempts'] = attempts
            if attempts >= 2:
                return _redirect_to_default_chat(request)
            else:
                return redirect('mood_confirm')

    context = {
        'current_guess': current_guess,
        'user_text': request.session.get('user_text', ''),
        'is_first_guess': (attempts == 0)
    }
    return render(request, 'companion/mood_confirm.html', context)


@login_required(login_url='login')
def activity_select_view(request):
    selected_activity_titles = []
    page_title = ""
    
    summary = request.session.pop('chat_summary', None)
    current_mood = request.session.get('final_mood', 'Happy/Neutral')

    if summary:
        page_title = f"Based on our chat ({current_mood}), try these:"
        past_sessions = SessionSummary.objects.filter(user=request.user).order_by('-timestamp')[:3]
        history_text = ""
        for s in past_sessions:
            history_text += f"- On {s.timestamp.date()}, felt {s.detected_mood}: {s.conversation_summary}\n"

        try:
            selected_activity_titles = ai_services.get_dynamic_activities(
                summary, current_mood, history_text, ACTIVITIES
            )
            if not selected_activity_titles:
                selected_activity_titles = _get_random_activity_titles(3)
        except Exception as e:
            selected_activity_titles = _get_random_activity_titles(3)
    
    else:
        page_title = f"Here are some activities for: {current_mood}"
        static_list = ACTIVITIES.get(current_mood, [])
        selected_activity_titles = [act['title'] for act in static_list[:3]]
        if len(selected_activity_titles) < 3:
            selected_activity_titles += _get_random_activity_titles(3 - len(selected_activity_titles))

    final_activity_list = [
        ALL_ACTIVITIES_MAP[title] 
        for title in selected_activity_titles 
        if title in ALL_ACTIVITIES_MAP
    ]
    
    context = {
        'page_title': page_title,
        'activity_list': final_activity_list,
        'summary': summary
    }
    return render(request, 'companion/activity_select.html', context)


@login_required(login_url='login')
def activity_detail_view(request, title):
    activity = ALL_ACTIVITIES_MAP.get(title)
    if not activity:
        return redirect('activity_select')
    context = {'activity': activity}
    return render(request, 'companion/activity_detail.html', context)


@login_required(login_url='login')
def default_chat_view(request):
    # only look for NORMAL session ID
    session_id = request.session.get('normal_session_id')
    if not session_id:
        session_id = str(uuid.uuid4())
        request.session['normal_session_id'] = session_id
    
    if request.method == "POST":
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        user_text = request.POST.get("user_text", "").strip()
        
        if user_text:
            if ai_services.is_crisis(user_text):
                # FORCE NEW SESSION
                crisis_session_id = str(uuid.uuid4())
                request.session['chat_session_id'] = crisis_session_id # Use crisis ID for crisis view
                
                ChatMessage.objects.create(
                    user=request.user, sender='user', message=user_text, session_id=crisis_session_id
                )
                ai_response = ai_services.get_crisis_response(user_text, request.user.id)
                ChatMessage.objects.create(
                    user=request.user, sender='ai', message=ai_response, session_id=crisis_session_id
                )
                
                # Save Crisis Summary
                SessionSummary.objects.create(
                    user=request.user,
                    detected_mood="CRISIS",
                    conversation_summary=f"Crisis trigger detected: '{user_text}'",
                    is_crisis=True
                )
                
                if is_ajax:
                    return JsonResponse({'redirect': reverse('crisis_chat')})
                return redirect('crisis_chat')

            # normal chat
            ChatMessage.objects.create(user=request.user, sender='user', message=user_text, session_id=session_id)
            ai_response = ai_services.get_rag_response(user_text, request.user.id)
            ChatMessage.objects.create(user=request.user, sender='ai', message=ai_response, session_id=session_id)
            
            if is_ajax:
                return JsonResponse({'status': 'success', 'message': ai_response, 'sender': 'ai'})
        
        return redirect(reverse('default_chat'))

    current_chat_history = ChatMessage.objects.filter(user=request.user, session_id=session_id).order_by('timestamp')
    
    if not current_chat_history.exists():
         if not ChatMessage.objects.filter(session_id=session_id).exists():
             ChatMessage.objects.create(
                user=request.user, sender='ai', message="I'm here to listen. What's on your mind?", session_id=session_id
            )
         current_chat_history = ChatMessage.objects.filter(user=request.user, session_id=session_id).order_by('timestamp')

    return render(request, "companion/default_chat.html", {"chat_history": current_chat_history})


@login_required(login_url='login')
def process_chat_summary(request):
    session_id = request.session.get('normal_session_id')
    if not session_id:
        return redirect('default_chat')

    chat_messages = ChatMessage.objects.filter(user=request.user, session_id=session_id).order_by('timestamp')
    if chat_messages.exists():
        history_text = "\n".join([f"{msg.sender.capitalize()}: {msg.message}" for msg in chat_messages])
        summary = ai_services.get_llm_summary(history_text)
        current_mood = request.session.get('final_mood', 'Unknown')

        SessionSummary.objects.create(
            user=request.user,
            detected_mood=current_mood,
            conversation_summary=summary
        )
        request.session['chat_summary'] = summary

    request.session['normal_session_id'] = None
    return redirect('activity_select')


@login_required(login_url='login')
def dashboard_view(request):
    history = SessionSummary.objects.filter(user=request.user).order_by('-timestamp')
    return render(request, 'companion/dashboard.html', {'history': history})


@login_required(login_url='login')
def activity_placeholder_view(request):
    return render(request, 'companion/activity_placeholder.html', {})


#  Helper Functions

def _redirect_to_default_chat(request):
    request.session['mood_confirm_attempts'] = 0
    request.session['mood_results'] = None
    request.session['user_text'] = None
    request.session['normal_session_id'] = str(uuid.uuid4())
    return redirect('default_chat')

def _get_random_activity_titles(count: int) -> list:
    if not ALL_ACTIVITIES_MAP: return []
    all_titles = list(ALL_ACTIVITIES_MAP.keys())
    return random.sample(all_titles, min(count, len(all_titles)))