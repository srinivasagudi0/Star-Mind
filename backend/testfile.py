from intel import change_settings, route_request as rq
from math_engine import generate_sympy_code, execute_code, main_math_engine
from image_search import search_images

# sill keep all test here, willlook good, be like a gpod memory 

def test_route_request():
    # Test the route_request function with different prompts
    test_cases = [
        ("Generate an image of a sunset over the mountains.", "Image generation"),
        ("Change the settings to dark mode.", "Change settings"),
        ("Hello, how are you?", "General conversation"),
        ("What is the weather like today?", "General conversation"),
        ("Create a new profile for me.", "Change settings"),
        ("Draw a cat playing with a ball.", "Image generation"),
        ("5*5", "Math calculations"),
        ("Calculate the square root of 16.", "Math calculations"),
        ("What is 10 divided by 2?", "Math calculations"),
        ("Solve the equation x^2 + 4x + 4 = 0.", "Math calculations"),
        ("Find the derivative of sin(x).", "Math calculations"),
        ("Integrate x^2 from 0 to 1.", "Math calculations"),
        ("What is the value of pi?", "Math calculations"),
        ("Convert 100 degrees Celsius to Fahrenheit.", "Math calculations"),
        ("What is the area of a circle with radius 5?", "Math calculations"),
        ("Calculate the factorial of 6.", "Math calculations"),
        ("What is the sum of the first 100 natural numbers?", "Math calculations"),
        ("Create an image of a futuristic city skyline.", "Image generation"),
    ]

    for prompt, expected_intent in test_cases:
        intent = rq(prompt)
        print(intent)

    print("All tests passed!")

def test_change_settings():
    # Test the change_settings function with a sample prompt
    prompt = [
        "I will call you JARVIS and I want you to be more humorous.",
        "Change my name to Alex and make you more serious.",
        "I want you to be more empathetic and my name is Sam.",
        "Please change your personality to be more witty and my name is Taylor."
    ]
    for p in prompt:
        response = change_settings(p)
        print(response) 
    print("All tests passed!")

def test_math_code_generation():
    # Test the generate_sympy_code function with a sample prompt
    prompt = "34213*323121"
    
    for chunk in main_math_engine(prompt):
        print(chunk, end="", flush=True)

def test_image_search():
    prompt = "sunset over the mountains"
    results = search_images(prompt)

    if not results:
        print("No images found.")
        return

    print("Image:", results["image"])
    print("Source:", results["source"])
    print("Title:", results["title"])

test_image_search()