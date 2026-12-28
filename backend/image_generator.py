"""Generate images using image model of ollama."""

import subprocess

def create_image(prompt):
    subprocess.run([
        "ollama",
        "run",
        "x/flux2-klein:4b",
        prompt
    ], check=True)