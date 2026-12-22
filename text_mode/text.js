const API = "http://localhost:5000";

let currentConversation = null;
let sending = false;

const chats = document.getElementById("chats")
const output = document.getElementById("output")
const input = document.getElementById("user-input")

async function newConversation() {
    if (sending) return;

    const response = await fetch(`${API}/conversations/new`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            title: "New Conversation"
        })
    });

    if (!response.ok) throw new Error("Could not create chat");

    const data = await response.json();

    currentConversation = data.id;
    output.replaceChildren();

    await loadConversations();
}