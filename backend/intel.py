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
        return True
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def detect_models(model):
    # Detect installed AI models, and see if preferred model is there.
    try:
        models = ollama.list_models()
        if not models:
            print("No models detected.")
            return False
        if model in models:
            return True
        else:
            print(f"Preferred model '{model}' not found. Available models: {models}")
            return False
    except Exception as e:
        print(f"Model detection failed: {e}")
        return False

def intelligence(prompt, conversation_id):
    if not check_health(preferences['model']):
        yield "Error: Ollama API is not reachable or the model is not available."
        return
    preferences = get_preferences()
    history = get_conversation(conversation_id)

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


if __name__ == "__main__":
    prompt = "What is the capital of France?"
    for chunk in intelligence(prompt):
        print(chunk, end="")

    print()