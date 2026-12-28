import subprocess
import uuid
from pathlib import Path
import ollama

def enhnace_prompt(prompt):
    response = ollama.chat(
        model="qwen2.5",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that enhances prompts for image generation."},
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 0.0},
        stream=False
    )
    return response["message"]["content"].strip()

def create_image(prompt):
    folder = Path(__file__).parent / "generated"
    folder.mkdir(exist_ok=True)
    filename = f"{uuid.uuid4().hex}.png"

    subprocess.run([
        "mflux-generate-flux2",
        "--model", "flux2-klein-4b",
        "--prompt", prompt,
        "--steps", "4",
        "--width", "1024",
        "--height", "1024",
        "--output", str(folder / filename)
    ], check=True)

    return filename