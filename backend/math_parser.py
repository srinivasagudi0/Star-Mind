import re
from calculator import calculate


NUMBER = r"([a-z0-9.\-]+(?:\s+[a-z0-9.\-]+)*?)"

NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
    "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
    "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
    "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30,
    "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
    "eighty": 80, "ninety": 90
}


def word_to_number(value):
    tokens = value.replace("-", " ").split()

    if "point" in tokens:
        point = tokens.index("point")
        whole = word_to_number(" ".join(tokens[:point]))
        decimals = "".join(str(NUMBER_WORDS[token]) for token in tokens[point + 1:])
        return float(f"{whole}.{decimals}")

    total = 0
    current = 0
    scales = {"hundred": 100, "thousand": 1000, "million": 1000000,
              "billion": 1000000000}

    for token in tokens:
        if token == "and":
            continue
        if token in NUMBER_WORDS:
            current += NUMBER_WORDS[token]
        elif token in scales:
            scale = scales[token]
            if current == 0:
                current = 1
            current *= scale
            if scale >= 1000:
                total += current
                current = 0
        else:
            raise ValueError("Unsupported number.")

    return total + current


def parse_number(value):
    value = value.strip()

    if re.fullmatch(r"-?\d+(?:\.\d+)?", value):
        return value

    if not re.fullmatch(
        r"(?:minus |negative )?"
        r"(?:zero|one|two|three|four|five|six|seven|eight|nine|"
        r"ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|"
        r"seventeen|eighteen|nineteen|twenty|thirty|forty|"
        r"fifty|sixty|seventy|eighty|ninety|hundred|thousand|"
        r"million|billion|and|point)"
        r"(?:[ -](?:zero|one|two|three|four|five|six|seven|"
        r"eight|nine|ten|eleven|twelve|thirteen|fourteen|"
        r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|"
        r"thirty|forty|fifty|sixty|seventy|eighty|ninety|"
        r"hundred|thousand|million|billion|and|point))*",
        value
    ):
        raise ValueError("Unsupported number.")

    negative = value.startswith(("minus ", "negative "))

    if negative:
        value = value.split(" ", 1)[1]

    number = word_to_number(value)

    return str(-number if negative else number)


def parse_math(question):

    question = question.lower().strip().rstrip("?!")

    if len(question) > 300:
        return None

    question = re.sub(
        r"^(what is|what's|calculate|compute|"
        r"how much is|evaluate)\s+",
        "",
        question
    )

    patterns = [
        (rf"{NUMBER} plus {NUMBER}", "+", False),
        (rf"{NUMBER} minus {NUMBER}", "-", False),
        (rf"{NUMBER} times {NUMBER}", "*", False),
        (rf"{NUMBER} multiplied by {NUMBER}", "*", False),
        (rf"{NUMBER} divided by {NUMBER}", "/", False),
        (rf"{NUMBER} raised to the power of {NUMBER}", "**", False),
        (rf"add {NUMBER} and {NUMBER}", "+", False),
        (rf"subtract {NUMBER} from {NUMBER}", "-", True),
        (rf"multiply {NUMBER} by {NUMBER}", "*", False),
        (rf"divide {NUMBER} by {NUMBER}", "/", False),
    ]

    for pattern, operator, reverse in patterns:

        match = re.fullmatch(pattern, question)

        if match:
            try:
                left = parse_number(match.group(1))
                right = parse_number(match.group(2))

                if reverse:
                    left, right = right, left

                return f"({left}){operator}({right})"

            except ValueError:
                return None

    return None


def calculate_natural_language(question):

    expression = parse_math(question)

    if expression is None:
        return None

    return calculate(expression)


if __name__ == "__main__":

    while True:
        question = input("Enter question: ")
        if question.lower() == "exit":
            break
        try:
            result = calculate_natural_language(question)
            if result is None:
                print("Requires AI processing.")
            else:
                print("Answer:", result)
        except Exception as e:
            print("Error:", e)
