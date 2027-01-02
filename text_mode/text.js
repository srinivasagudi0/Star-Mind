const API = "http://127.0.0.1:5001";

let currentConversation = null;
let sending = false;
let assistantName = "Assistant";

const chats = document.getElementById("chats")
const output = document.getElementById("output")
const input = document.getElementById("user-input")

async function loadAssistantName() {
    const response = await fetch(`${API}/meta`);

    if (!response.ok) {
        throw new Error("Could not load assistant settings");
    }

    const meta = await response.json();
    assistantName = meta.assistant_name || "Assistant";
}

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

    currentConversation = data.conversation_id;
    output.replaceChildren();

    await loadConversations();
}


async function openConversation(id) {
    if (sending) return;

    const response = await fetch(
        `${API}/conversations/${id}`
    );

    if (!response.ok) throw new Error("Could not load history");

    const history = await response.json();

    currentConversation = id;
    output.replaceChildren();

    for (const entry of history.messages) {
        displayMessage("User", entry.user_message);
        displayMessage(assistantName, entry.assistant_response);
    }
}

async function sendMessage() {
    const message = input.value.trim();

    if (!message || sending) return;

    try {
        if (currentConversation === null) {
            await newConversation();
        }

        sending = true;

        displayMessage("User", message);
        input.value = "";

        const response = await fetch(`${API}/chat`, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                conversation_id: currentConversation,
                message: message
            })
        });

        if (!response.ok) {
            const data = await response.json();
            throw new Error(data.error || "Chat request failed");
        }
        await loadAssistantName();
        const assistantMessage = displayMessage(assistantName, "");
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let answer = "";

        while (true) {
            const {value, done} = await reader.read();
            if (done) break;
            answer += decoder.decode(value, {stream: true});
            renderMessage(assistantMessage, assistantName, answer);
        }
        answer += decoder.decode();
        renderMessage(assistantMessage, assistantName, answer);
        renderMath(assistantMessage);

    } catch (error) {
        displayMessage("Error", error.message);
    } finally {
        sending = false;
    }
}

document.getElementById("new-chat")
    .addEventListener("click", newConversation);

document.getElementById("send-button")
    .addEventListener("click", sendMessage);

input.addEventListener("keydown", event => {
    if (event.key === "Enter") {
        sendMessage();
    }
});

function renderMessage(element, role, content) {
    if (role !== "User" && role !== "Error" && content.startsWith("INTERACTIVE:")) {
        try {
            const data = JSON.parse(content.slice("INTERACTIVE:".length));
            const interactiveContent = JSON.stringify(data);

            if (element._interactiveContent === interactiveContent) return;
            element._interactiveContent = interactiveContent;

            element.textContent = `${role}: `;
            element.appendChild(renderComponents(data));
            const explanation = document.createElement("div");

            explanation.innerHTML = formatResponse(data.explanation || "");
            explanation.style.marginTop = "12px";
            element.appendChild(explanation);
        } catch (error) {
            console.error(error)
            element.textContent = "Generating an interactive to help you...";
        }
        return;
    }
    if (role !== "User" && content.startsWith("WEB_IMAGE:")) {
        try {
            const data = JSON.parse(content.slice(10));

            element.textContent = `${role}: `;

            const image = document.createElement("img");
            image.src = data.image;
            image.alt = data.title;
            image.style.width = "450px";
            image.style.maxWidth = "100%";
            image.style.borderRadius = "12px";
            image.style.display = "block";

            const source = document.createElement("a");
            source.href = data.source;
            source.textContent = "View original source";
            source.target = "_blank";
            source.rel = "noopener noreferrer";

            element.appendChild(image);
            element.appendChild(source);

        } catch {
            element.textContent = "Retrieving image...";
        }

        return;
    }

    const match = content.match(
        /^!\[Generated Image\]\(http:\/\/127\.0\.0\.1:5001\/generated\/([a-f0-9]{32}\.png)\)$/
    );
    
    element.textContent = `${role}: `;
    if (role !== "User" && match) {
        const image = document.createElement("img");
        
        image.src = `${API}/generated/${match[1]}`;
        image.style.maxWidth = "100%";
        image.style.borderRadius = "12px";
        image.alt = "Generated image";
        element.appendChild(image);
    } else {
        if (role === "User" || role === "Error") {
            element.textContent = `${role}: ${content}`;
        } else {
            element.textContent = `${role}: `;
            const body = document.createElement("div");
            body.innerHTML = formatResponse(content);
            element.appendChild(body);
        }
    }
}

function displayMessage(role, content) {
    const message = document.createElement("div");
    message.className = role === "User" || role === "Error" ? role : "Assistant";
    renderMessage(message, role, content);
    output.appendChild(message);
    renderMath(message);
    return message;
}

async function loadConversations() {
    const response = await fetch(`${API}/conversations`);

    if (!response.ok) {
        throw new Error("Failed to load conversations");
    }

    const conversations = await response.json();

    chats.replaceChildren();

    for (const conversation of conversations) {
        const button = document.createElement("button");

        button.textContent =
            `${conversation.title} #${conversation.id}`;

        button.onclick = () =>
            openConversation(conversation.id);

        chats.appendChild(button);
    }
}

loadAssistantName()
    .then(loadConversations)
    .catch(error => {
        console.error(error);
        chats.replaceChildren();
        displayMessage("Error", `Could not connect to Star Mind (${error.message}). Start the backend on port 5001.`);
    });

function renderMath(element) {
    renderMathInElement(element, {
        delimiters: [
            {left: "$$", right: "$$", display: true},
            {left: "\\[", right: "\\]", display: true},
            {left: "\\(", right: "\\)", display: false},
            {left: "$", right: "$", display: false}
        ],
        throwOnError: false
    });
}

function formatResponse(content) {
    const equations = [];

    const protectedContent = content.replace(
        /\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$[^$\n]+?\$/g,
        equation => {
            equations.push(equation);
            return `STARMINDMATH${equations.length - 1}END`;
        }
    );

    let html = marked.parse(protectedContent);

    html = html.replace(
        /STARMINDMATH(\d+)END/g,
        (_, index) => {
            const span = document.createElement("span");
            span.textContent = equations[Number(index)];
            return span.innerHTML;
        }
    );

    return DOMPurify.sanitize(html);
}

function renderInteractive(html) {
    const iframe = document.createElement("iframe");
    iframe.setAttribute("sandbox", "allow-scripts")

    iframe.style.width = "100%";
    iframe.style.height = "500px";
    iframe.style.border = "none";
    iframe.style.borderRadius = "12px";

    const policy = `
    <meta http-equiv="Content-Security-Policy"
        content="
            default-src 'none';
            script-src 'unsafe-inline' https://cdn.jsdelivr.net;
            style-src 'unsafe-inline' https://cdn.jsdelivr.net;
            img-src data: blob:;
            font-src https://cdn.jsdelivr.net data:;
            connect-src 'none';
            form-action 'none';
            base-uri 'none';
            object-src 'none';
             frame-src 'none';
        ">
    `;
    iframe.srcdoc = policy + html;
    return iframe;
}
