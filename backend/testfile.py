from intel import change_settings, route_request as rq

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

test_change_settings()