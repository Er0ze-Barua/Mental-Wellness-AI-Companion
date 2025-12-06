# companion/admin.py

from django.contrib import admin
from .models import ChatMessage, UserProfile, SessionSummary

# 1. Register Chat Messages (You likely already have this)
@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('user', 'sender', 'message', 'timestamp', 'session_id')
    list_filter = ('sender', 'timestamp', 'user')
    search_fields = ('message', 'user__username')

# 2. Register Session Summaries (THIS IS WHAT YOU ASKED FOR)
@admin.register(SessionSummary)
class SessionSummaryAdmin(admin.ModelAdmin):
    # This controls what columns show up in the list
    list_display = ('user', 'detected_mood', 'is_crisis', 'timestamp')
    
    # This adds sidebar filters
    list_filter = ('is_crisis', 'detected_mood', 'timestamp')
    
    # This lets you search by username or summary text
    search_fields = ('user__username', 'conversation_summary')

# 3. Register User Profile (To see the PINs)
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'security_pin')
    search_fields = ('user__username',)