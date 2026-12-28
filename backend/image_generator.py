"""Generate images using image model of ollama."""

import subprocess

def create_image(prompt):
    # not the best but will give users to work with gemini images and more
    subprocess.run([
        "mflux-generate-flux2 \ ",
        "--model flux2-klein-4b \ ",
        f"--prompt \"{prompt}\" \ ",
        "--steps 4 \ ",
        "--width 1024 \ ",
        "--height 1024 \ ",
        "--seed 42 \ ",
        "--output 2.png"
    ])
