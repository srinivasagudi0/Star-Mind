import ollama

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

def detect_models():
    # Detect installed AI models
    try:
        models = ollama.list_models()
        if not models:
            print("No models detected.")
            return []
        return models
    except Exception as e:
        print(f"Model detection failed: {e}")
        return []

def intelligence(prompt):
    models = detect_models()
    if not models:
        yield "Error: No AI models detected. Please ensure Ollama is running and models are installed."
        return
    check = check_health()
    if not check:
        yield "Error: Ollama API is not reachable or the model is unavailable."
        return
    response = ollama.chat(
        model="qwen2.5",
        messages=[
            {"role": "system", "content": "You are STAR MIND."},
            {"role": "user", "content": prompt}
        ],
        stream=True
    )
    for chunk in response:
        yield chunk["message"]["content"]


if __name__ == "__main__":
    prompt = "What is the capital of France?"
    for chunk in intelligence(prompt):
        print(chunk, end="")

    print()