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

SM.on passes the current value as the first argument for inputs, sliders,
checkboxes, and selects. Button callbacks receive the click event. SM.set
also updates slider readouts and triggers the control's normal input/change
callback.

SM.canvas(id) returns the canvas element. To draw, use:
const canvas = SM.canvas("graph");
const ctx = canvas.getContext("2d");

LAYOUT RULES:
- Keep the interface compact and organized.
- Use grids for multiple controls.
- Place related sliders together.
- Use short, descriptive control labels.
- Put detailed explanations in the explanation field.
- Component text must contain plain text only.
- Never put Markdown or LaTeX inside component text.
- Use a canvas size of 800 by 400 for standard graphs.
- Include visible grid lines, axes and axis labels.
- Use contrasting colors for graphs and axes.
- Include a reset button when appropriate.

Rules:
- Never return an empty component list.
- Do not generate HTML or CSS.
- Use JavaScript for functionality.
- Make every control functional.
- Initialize all visualizations immediately.
- Use Canvas for simulations and graphics.
- Always call getContext("2d") before using canvas drawing methods such as clearRect, beginPath, or lineTo.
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
