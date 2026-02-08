document.addEventListener('DOMContentLoaded', () => {
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const chatHistory = document.getElementById('chat-history');

    // Auto-resize textarea
    userInput.addEventListener('input', function () {
        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';
        if (this.value.trim() === '') {
            this.style.height = '24px'; // Reset
        }
    });

    // Handle Send
    async function sendMessage() {
        const text = userInput.value.trim();
        if (!text) return;

        // 1. Add User Message
        appendMessage('user', text);
        userInput.value = '';
        userInput.style.height = '24px';

        // 2. Prepare UI for response
        const responseId = 'msg-' + Date.now();
        appendMessage('system', '<span class="loading-cursor">█</span>', responseId);

        let fullResponse = "";
        const responseElement = document.getElementById(responseId).querySelector('.content');

        // 3. Stream Request
        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: text })
            });

            const reader = response.body.getReader();
            const decoder = new TextDecoder();

            while (true) {
                const { value, done } = await reader.read();
                if (done) break;

                const chunk = decoder.decode(value);
                fullResponse += chunk;

                // Render Markdown
                responseElement.innerHTML = marked.parse(fullResponse);

                // ADDED: Enhance Code Blocks with Copy Buttons
                addCopyButtons(responseElement);

                // Keep scrolling to bottom
                chatHistory.scrollTop = chatHistory.scrollHeight;
            }

        } catch (error) {
            responseElement.innerHTML = `<span style="color: #ff7b72">Error: ${error.message}</span>`;
        }
    }

    function appendMessage(role, html, id = null) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${role}`;
        if (id) msgDiv.id = id;

        // SVG Icons
        const userIcon = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>`;
        const botIcon = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2 2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z"/><path d="M5 8v6a5 5 0 0 0 5 5h4a5 5 0 0 0 5-5V8"/><line x1="12" y1="2" x2="12" y2="4"/><line x1="6" y1="8" x2="6" y2="4"/><line x1="18" y1="8" x2="18" y2="4"/></svg>`;

        const avatarIcon = role === 'user' ? userIcon : botIcon;

        msgDiv.innerHTML = `
            <div class="avatar">${avatarIcon}</div>
            <div class="content">${html}</div>
        `;

        chatHistory.appendChild(msgDiv);
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    // Interactive Feature: Add Copy Buttons to Code Blocks
    function addCopyButtons(element) {
        const preTags = element.querySelectorAll('pre');
        preTags.forEach(pre => {
            if (pre.querySelector('.copy-btn')) return; // Already exists

            const button = document.createElement('button');
            button.className = 'copy-btn';
            button.innerText = 'Copy';

            // Fix: Add click handler properly
            button.addEventListener('click', () => {
                const code = pre.querySelector('code') ? pre.querySelector('code').innerText : pre.innerText;
                navigator.clipboard.writeText(code);
                button.innerText = 'Copied!';
                setTimeout(() => { button.innerText = 'Copy'; }, 2000);
            });

            // Only append if it's a code block
            if (pre.querySelector('code')) {
                pre.style.position = 'relative'; // Ensure positioning context
                pre.appendChild(button);
            }
        });
    }

    sendBtn.addEventListener('click', sendMessage);

    userInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
});
