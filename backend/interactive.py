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
- External libraries are allowed through jsDelivr.
- Use established libraries when they improve functionality.
- Use version-pinned CDN URLs.
- Never access the parent application or private data.
- Never use eval() or new Function().
- All experiences must work completely offline.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]