function goToIdLogin() {
    window.location.href = "/id-login";
}

function goToGuestChat() {
    window.location.href = "/guest-chat";
}


async function sendMessageWithId() {
    const questionInput = document.getElementById("questionId");
    const questionValue = questionInput.value.trim();
    if (!questionValue) return;

    const chatBox = document.getElementById("chatBoxId");

    
    chatBox.innerHTML += `<div class="message user"><strong></strong> ${questionValue}</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;
    questionInput.value = "";

    try {
        const response = await fetch('/account/get_suggestion', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question: questionValue })
        });

        const data = await response.json();

        if (data.response) {
            chatBox.innerHTML += `<div class="message assistant"><strong></strong> ${data.response}</div>`;
        } else if (data.error) {
            chatBox.innerHTML += `<div class="message assistant"><strong>Error:</strong> ${data.error}</div>`;
        }

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        chatBox.innerHTML += `<div class="message assistant"><strong>Error:</strong> Could not connect to the server.</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}

async function sendMessageWithoutId() {
    const questionInput = document.getElementById("questionGuest");
    const questionValue = questionInput.value.trim();
    if (!questionValue) return;

    const chatBox = document.getElementById("chatBoxGuest");

    const userMsg = document.createElement("div");
    userMsg.classList.add("message", "user");
    userMsg.textContent = questionValue;
    chatBox.appendChild(userMsg);
    chatBox.scrollTop = chatBox.scrollHeight;

    questionInput.value = "";

    try {
        const response = await fetch('/guest/get_suggestion_for_guest_users', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question: questionValue })
        });

        const data = await response.json();

        const botMsg = document.createElement("div");
        botMsg.classList.add("message", "assistant");
        if (data.response) {
            botMsg.textContent = data.response;
        } else if (data.error) {
            botMsg.innerHTML = `<strong>Error:</strong> ${data.error}`;
        }
        chatBox.appendChild(botMsg);
        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        alert("Could not connect to the server or an error occurred.");
    }
}

document.addEventListener("DOMContentLoaded", function () {
    const questionIdInput = document.getElementById("questionId");
    const questionGuestInput = document.getElementById("questionGuest");

    if (questionIdInput) {
        questionIdInput.addEventListener("keydown", function (event) {
            if (event.key === "Enter") {
                sendMessageWithId();
            }
        });
    }

    if (questionGuestInput) {
        questionGuestInput.addEventListener("keydown", function (event) {
            if (event.key === "Enter") {
                sendMessageWithoutId();
            }
        });
    }
});

function addMessage(role, text) {
    const chatBox = document.getElementById("chatBoxGuest");
    const msg = document.createElement("div");
    msg.className = `message ${role}`;
    msg.textContent = text;

    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}

document.addEventListener("DOMContentLoaded", function() {
    const userIcon = document.getElementById("userIcon");
    const userDropdown = document.getElementById("userDropdown");

    userIcon.addEventListener("click", function(e) {
        e.stopPropagation();
        userDropdown.style.display = userDropdown.style.display === "block" ? "none" : "block";
    });

    document.addEventListener("click", function() {
        userDropdown.style.display = "none";
    });
});
