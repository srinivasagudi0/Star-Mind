"""Generate images using image model of ollama."""

import subprocess

def create_small_image(prompt):
    subprocess.run([
        "mflux-generate-flux2 \ ",
        "--model ar9av/FLUX.2-klein-4B-mflux-4bit \ ",
        "--base-model flux2-klein-4b \ ",
        f"--prompt \"{prompt}\" \ ",
        "--steps 4 \ ",
        "--width 1024 \ ",
        "--height 1024 \ ",
        "--seed 42 \ ",
        "--output 1.png"
    ])

def create_large_image(prompt):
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
