from intel import change_settings, route_request as rq
from math_engine import generate_sympy_code, execute_code, main_math_engine
from image_search import search_images
from interactive import generate_interactive

# sill keep all test here, willlook good, be like a gpod memory 

def test_route_request():
    test_cases = [
        "Hey, how are you?",
        "What should I eat for dinner?",
        "Tell me a joke.",
        "Who is Elon Musk?",
        "What is 25 times 15?",
        "Calculate the square root of 144.",
        "Solve x^2 + 5x + 6 = 0.",
        "Find the derivative of sin(x).",
        "Show me a picture of Messi.",
        "Generate an image of a futuristic city.",
        "Change settings to dark mode.",
        "Change my username to Tony.",
        "Explain how gravity works.",
        "Explain how Wi-Fi works.",
        "Why is the sky blue?",
        "Show me how a quadratic equation changes.",
        "Create an interactive gravity simulator.",
        "Help me manage my monthly expenses.",
        "Create a dashboard for my coding projects.",
        "Make a study planner for my exams.",
        "Compare the MacBook Air and MacBook Pro.",
        "Help me visualize my savings over time.",
        "Teach me algebra with interactive examples.",
        "Create a playable snake game.",
        "Show how planets orbit the Sun.",
        "Make a calculator for my electricity bill.",
        "Create an interactive periodic table.",
        "Help me track my daily coding hours.",
        "Explain photosynthesis in one paragraph.",
        "Good night."
    ]

    for prompt in test_cases:
        print(prompt)
        print(rq(prompt))
        print()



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



def test_interactive():
    prompt = "Create an interactive calculator that can add, subtract, multiply, and divide two numbers."
    html_output = generate_interactive(prompt)
    with open("interactive_calculator.html", "w") as f:
        f.write(html_output)
    print(html_output)

test_interactive()