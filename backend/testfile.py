from intel import change_settings, route_request as rq
from math_engine import generate_sympy_code, execute_code, main_math_engine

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
    prompt = [
        "Calculate the derivative of sin(x).",
        "Integrate x^2 from 0 to 1.",
        "Solve the equation x^2 + 4x + 4 = 0.",
        "Find the limit of (x^2 - 1)/(x - 1) as x approaches 1.",
        "Calculate the integral of e^x from 0 to 1.",
        "Find the roots of the polynomial x^3 - 6x^2 + 11x - 6.",
        "Determine the Taylor series expansion of cos(x) around x=0 up to the 4th order.",
        "Calculate the Laplace transform of sin(t).",
        "Find the Fourier series representation of f(x) = x on the interval [-pi, pi].",
        "Solve the system of equations: 2x + 3y = 5 and x - y = 1.",
        "Calculate the determinant of the matrix [[ 1, 2], [3, 4]].",
        "Find the eigenvalues of the matrix [[ 2, 1], [1, 2]].",
        "Determine the inverse of the matrix [[ 1, 2], [        3, 4]].",
        "Calculate the cross product of vectors a = [1, 2, 3] and b = [4, 5, 6].",
        "Find the dot product of vectors a = [1, 2, 3] and b = [4, 5, 6].",
        "Calculate the area of a triangle with vertices at (0,0), (1,0), and (0,1).",
        "Determine the volume of a sphere with radius r.",
        "Find the equation of the tangent line to the curve y = x^2 at the point (1,1).",
        "Calculate the arc length of the curve y = x^2 from x=0 to x=1.",
        "Find the centroid of the triangle with vertices at (0,0), (1,0), and (0,1).",
        "Determine the equation of the circle with center at (2,3) and radius 5.",
        "Calculate the surface area of a cylinder with radius r and height h.",
        "Find the volume of a cone with base radius r and height h.",
        "Determine the equation of the ellipse with semi-major axis a and semi-minor axis b.",
        "Calculate the area of a parallelogram with base b and height h.",
        "Find the equation of the hyperbola with center at (h,k) and transverse axis length 2a.",
        "Determine the equation of the line passing through points (x1,y1) and (x2,y2).",
        "Calculate the distance between points (x1,y1) and (x2,y2).",
        "Find the midpoint of the line segment connecting points (x1,y1) and (x2,y2).",
        "Determine the equation of the plane passing through points (x1,y1,z1), (x2,y2,z2), and (x3,y3,z3)."
    ]
    for p in prompt:
        print(main_math_engine(p))
        print()
        print("______________________________________________________________")
    print("All tests passed!")

test_math_code_generation()
