
const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");
const typing = document.getElementById("typing");
const sendBtn = document.getElementById("sendBtn");

function addMessage(message, sender) {
    const div = document.createElement("div");

    div.className = "message " + sender;

    // Use textContent to safely display messages
    div.textContent = message;

    chatBox.appendChild(div);

    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {

    const message = userInput.value.trim();

    if (!message || sendBtn.disabled) return;

    addMessage(message, "user");

    userInput.value = "";

    sendBtn.disabled = true;
    typing.style.display = "block";

    try {

        const response = await fetch("/chat", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        addMessage(data.reply, "bot");

    } catch (error) {

        addMessage("Error: " + error.message, "bot");

    } finally {

        typing.style.display = "none";
        sendBtn.disabled = false;
        userInput.focus();

    }
}

userInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

async function clearChat() {

    try {

        const response = await fetch("/clear", {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error("Unable to clear chat.");
        }

        chatBox.innerHTML = "";

        addMessage(
            "Hello! 👋 Your chat has been cleared. Ask me anything!",
            "bot"
        );

    } catch (error) {
        addMessage(error.message, "bot");
    }
}
