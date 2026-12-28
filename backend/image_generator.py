import subprocess
import uuid
from pathlib import Path

def create_image(prompt):
    folder = Path(__file__).parent / "generated"
    folder.mkdir(exist_ok=True)
    filename = f"{uuid.uuid4().hex}.png"
    output = folder / filename

    subprocess.run([
        "mflux-generate-flux2",
        "--model", "flux2-klein-4b",
        "--prompt", prompt,
        "--steps", "4",
        "--width", "1024",
        "--height", "1024",
        "--output", str(output)
    ], check=True)

    return filename