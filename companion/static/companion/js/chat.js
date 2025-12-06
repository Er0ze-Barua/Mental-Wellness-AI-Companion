// companion/static/companion/js/chat.js

document.addEventListener('DOMContentLoaded', function() {
    
    const form = document.querySelector('.chat-form');
    const chatHistory = document.querySelector('.chat-history');
    const inputField = form.querySelector('input[name="user_text"]');
    
    // Auto-scroll to bottom on load
    if (chatHistory) {
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault(); // STOP page reload
            
            const text = inputField.value.trim();
            if (!text) return;

            // 1. Add User Bubble
            appendMessage('user', text);
            inputField.value = ''; 

            // 2. Add "Thinking..."
            const loadingId = appendLoading();
            chatHistory.scrollTop = chatHistory.scrollHeight;

            // 3. Prepare Data
            const formData = new FormData();
            formData.append('user_text', text);
            
            // Get CSRF Token
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

            // 4. Send to Backend
            fetch(window.location.href, {
                method: 'POST',
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                    'X-CSRFToken': csrfToken, // <--- IMPORTANT FIX
                },
                body: formData
            })
            .then(response => {
                if (!response.ok) {
                    throw new Error('Network response was not ok');
                }
                return response.json();
            })
            .then(data => {
                removeLoading(loadingId);

                if (data.redirect) {
                    // Redirect (e.g. Crisis)
                    window.location.href = data.redirect;
                } else if (data.message) {
                    // Show AI Message
                    appendMessage('ai', data.message);
                    chatHistory.scrollTop = chatHistory.scrollHeight;
                }
            })
            .catch(error => {
                console.error('Error:', error);
                removeLoading(loadingId);
                appendMessage('ai', "I'm having trouble connecting right now.");
            });
        });
    }

    function appendMessage(sender, text) {
        const bubble = document.createElement('div');
        bubble.classList.add('chat-message', sender);
        const p = document.createElement('p');
        p.innerText = text; 
        bubble.appendChild(p);
        chatHistory.appendChild(bubble);
    }

    function appendLoading() {
        const id = 'loading-' + Date.now();
        const bubble = document.createElement('div');
        bubble.classList.add('chat-message', 'ai');
        bubble.id = id;
        bubble.innerHTML = '<p><em>Thinking...</em></p>';
        chatHistory.appendChild(bubble);
        return id;
    }

    function removeLoading(id) {
        const el = document.getElementById(id);
        if (el) el.remove();
    }
});