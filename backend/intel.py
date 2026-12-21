import ollama

def intelligence(prompt):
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