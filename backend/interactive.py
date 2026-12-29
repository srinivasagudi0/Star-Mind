import ollama

def generate_interactive(prompt):
    response = ollama.chat(
        model="qwen2.5",
        messages=[
            {
                "role": "system",
                "content": """
You are StarMind's Interactive Engine.

Create functional interactive experiences using
HTML, CSS and JavaScript.

Rules:
- Generate a complete standalone HTML document.
- Return only HTML, without Markdown fences.
- Make all controls functional.
- Use clean, modern, responsive designs.
- Do not use external libraries or network requests.
- Do not access the parent application.
- Create whatever experience the user requests.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]