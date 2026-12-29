import json
import ollama

def generate_interactive(prompt):
    response = ollama.chat(
        model="gpt-oss:20b",
        format="json",
        messages=[
            {
                "role": "system",
                "content": """
You are StarMind's Interactive Engine.

Generate interactive experiences using built-in components.

Return JSON:
{
    "components": [],
    "code": "",
    "explanation": ""
}

Available components and their properties:

title: text
text: text
card: children
row: children
grid: children
metric: id, label, value
button: id, label
slider: id, label, min, max, step, value
number: id, label, value
input: id, label, value
checkbox: id, label, value
select: id, label, options, value
progress: id, value, max
canvas: id, width, height
panel: id

Every component requires a type property.
Interactive components require unique IDs.

JavaScript API:
SM.get(id)
SM.set(id, value)
SM.on(id, callback)
SM.canvas(id)
SM.element(id)

Rules:
- Never return an empty component list.
- Do not generate HTML or CSS.
- Use JavaScript for functionality.
- Make every control functional.
- Initialize all visualizations immediately.
- Use Canvas for simulations and graphics.
- Explain the subject in Markdown.
- Never use external libraries or network requests.
- Never use eval() or new Function().
- Return only valid JSON.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = json.loads(response["message"]["content"])

    if not result.get("components"):
        raise ValueError("AI generated no components")

    return result