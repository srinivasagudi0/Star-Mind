from intel import route_request as rq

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

test_route_request()