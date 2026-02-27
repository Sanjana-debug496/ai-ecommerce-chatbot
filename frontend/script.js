// API Configuration
const API_BASE_URL = 'http://localhost:8000'; // Change this to your backend URL if different

// Get DOM elements
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
const chatMessages = document.getElementById('chatMessages');

// Send message on button click
sendBtn.addEventListener('click', sendMessage);

// Send message on Enter key
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

async function sendMessage() {
    const message = userInput.value.trim();

    // Validate input
    if (!message) {
        alert('Please type a message!');
        return;
    }

    // Add user message to chat
    addMessageToChat(message, 'user');

    // Clear input
    userInput.value = '';
    userInput.focus();

    // Disable send button
    sendBtn.disabled = true;

    try {
        // Send request to backend
        const response = await fetch(`${API_BASE_URL}/chat/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message
            })
        });

        // Parse response
        const data = await response.json();

        // Add bot response to chat
        if (response.ok) {
            addMessageToChat(data.reply, 'bot');
        } else {
            addMessageToChat('Sorry, I encountered an error. Please try again later.', 'bot');
        }

    } catch (error) {
        console.error('Error:', error);
        addMessageToChat('Sorry, I could not connect to the server. Please check your connection and try again.', 'bot');
    } finally {
        // Enable send button
        sendBtn.disabled = false;
        userInput.focus();
    }
}

function addMessageToChat(message, sender) {
    // Create message element
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;

    const messageParagraph = document.createElement('p');
    const formattedMessage = message
        .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>'); 
    // messageParagraph.textContent = message;
    // .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    //     .replace(/\n/g, '<br>'); 
    messageParagraph.innerHTML = formattedMessage;


    messageDiv.appendChild(messageParagraph);

    // Add to chat
    chatMessages.appendChild(messageDiv);

    // Auto scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}
