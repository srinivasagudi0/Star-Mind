import re
from word2number import w2n
from calculator import calculate


NUMBER = r"([a-z0-9.\-]+(?:\s+[a-z0-9.\-]+)*?)"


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

    number = w2n.word_to_num(value)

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