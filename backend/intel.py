import ollama
from database import get_conversation, get_preferences

def check_health():
    # Check if the Ollama API is reachable and the model is available
    try:
        response = ollama.chat(
            model="qwen2.5",
            messages=[
                {"role": "system", "content": "You are STAR MIND."},
                {"role": "user", "content": "Health check"}
            ],
            stream=False
        )
        print(f"Health check response: {response}")
        return True
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def route_request(prompt):
    # right now, the assistnt canonly answer 
    """
    Route the request to the appropriate AI model based on the prompt.
    OPTIONS:
    - Image generation
    - Change settings
    - General conversation
    """

    models = detect_models("qwen2.5")
    if not models:
        print("Preferred model 'qwen2.5' not found. Please install it.")
        return "Model not found"
    response = ollama.chat(
        model="qwen2.5",
        messages=[
            {"role": "system", "content": "Route the request to the appropriate INTENT based on the prompt. Available intents: Image generation, Change settings, General conversation. Respond with the intent name only. No explantions."},
            {"role": "user", "content": prompt}
        ]
    )
    return response["message"]["content"].strip()


def detect_models(model):
    # Detect installed AI models, and see if preferred model is there.
    try:
        models = ollama.list().models
        if not models:
            print("No models detected.")
            return False
        if any(m.model == model or m.model == model + ":latest"
               for m in models):
            return True
        else:
            print(f"Preferred model '{model}' not found. Available models: {models}")
            return False
    except Exception as e:
        print(f"Model detection failed: {e}")
        return False

def intelligence(prompt, conversation_id):
    intent = route_request(prompt)

    if intent == "Image generation":
        return 
    elif intent == "Change settings":
        return

    else: # General conversation
        preferences = get_preferences()
        history = get_conversation(conversation_id)["messages"]

        messages = [
            {
                "role": "system",
                "content": (
                    f"You are {preferences['assistant_name']}. "
                    f"Your personality is "
                    f"{preferences['assistant_personality']}. "
                    f"The user's name is {preferences['username']}."
                )
            }
        ]

        for entry in history:
            messages.append({
                "role": "user",
                "content": entry["user_message"]
            })

            messages.append({
                "role": "assistant",
                "content": entry["assistant_response"]
            })

        messages.append({
            "role": "user",
            "content": prompt
        })

        response = ollama.chat(
            model=preferences["model"],
            messages=messages,
            stream=True
        )

        for chunk in response:
            yield chunk["message"]["content"]

