// RAG Frontend JavaScript
class RAGInterface {
    constructor() {
        this.chatContainer = document.getElementById('chatContainer');
        this.questionInput = document.getElementById('questionInput');
        this.askButton = document.getElementById('askButton');
        this.statusIndicator = document.getElementById('statusIndicator');
        
        this.initializeInterface();
    }

    initializeInterface() {
        // Set welcome time
        document.getElementById('welcomeTime').textContent = this.getCurrentTime();
        
        // Add event listeners
        this.questionInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.askQuestion();
            }
        });

        // Auto-focus on input
        this.questionInput.focus();
    }

    getCurrentTime() {
        return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    }

    setQuestion(question) {
        this.questionInput.value = question;
        this.questionInput.focus();
    }

    addMessage(content, isUser = false) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
        
        messageDiv.innerHTML = `
            <div class="message-content">${content}</div>
            <div class="message-time">${this.getCurrentTime()}</div>
        `;
        
        this.chatContainer.appendChild(messageDiv);
        this.scrollToBottom();
    }

    addLoadingMessage() {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message bot-message';
        messageDiv.id = 'loadingMessage';
        
        messageDiv.innerHTML = `
            <div class="message-content">
                <span class="loading-dots">Thinking</span>
            </div>
            <div class="message-time">${this.getCurrentTime()}</div>
        `;
        
        this.chatContainer.appendChild(messageDiv);
        this.scrollToBottom();
        return messageDiv;
    }

    removeLoadingMessage() {
        const loadingMessage = document.getElementById('loadingMessage');
        if (loadingMessage) {
            loadingMessage.remove();
        }
    }

    scrollToBottom() {
        this.chatContainer.scrollTop = this.chatContainer.scrollHeight;
    }

    setStatus(text, type = 'ready') {
        this.statusIndicator.textContent = text;
        this.statusIndicator.className = `status-indicator ${type}`;
    }

    showError(message) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.textContent = `❌ ${message}`;
        this.chatContainer.appendChild(errorDiv);
        this.scrollToBottom();
    }

    async askQuestion() {
        const question = this.questionInput.value.trim();
        
        if (!question) {
            this.showError('Please enter a question');
            return;
        }

        // Disable input and button
        this.questionInput.disabled = true;
        this.askButton.disabled = true;
        this.setStatus('Processing...', 'loading');

        // Add user message
        this.addMessage(question, true);
        
        // Add loading message
        const loadingMessage = this.addLoadingMessage();

        // Clear input
        this.questionInput.value = '';

        try {
            // Send request to backend
            const response = await fetch('/ask', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ question: question })
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            
            // Remove loading message
            this.removeLoadingMessage();
            
            if (data.success) {
                // Add bot response
                this.addMessage(data.answer);
                this.setStatus('System Ready', 'ready');
            } else {
                this.showError(data.error || 'Failed to get response');
                this.setStatus('Error occurred', 'error');
            }

        } catch (error) {
            console.error('Error:', error);
            this.removeLoadingMessage();
            this.showError('Connection error. Please try again.');
            this.setStatus('Connection Error', 'error');
        } finally {
            // Re-enable input and button
            this.questionInput.disabled = false;
            this.askButton.disabled = false;
            this.questionInput.focus();
        }
    }
}

// Global functions for HTML onclick events
let ragInterface;

function setQuestion(question) {
    ragInterface.setQuestion(question);
}

function askQuestion() {
    ragInterface.askQuestion();
}

// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
    ragInterface = new RAGInterface();
});
