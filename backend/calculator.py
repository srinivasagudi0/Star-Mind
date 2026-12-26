import ast
import operator
import math


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg
}


def check_number(value):

    if type(value) is int:
        if value.bit_length() > 4096:
            raise ValueError("Number is too large.")

    elif type(value) is float:
        if not math.isfinite(value):
            raise ValueError("Invalid numerical result.")

    else:
        raise ValueError("Unsupported number type.")

    return value


def evaluate_node(node):

    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numbers are allowed.")

        return check_number(node.value)

    elif isinstance(node, ast.BinOp):

        left = evaluate_node(node.left)
        right = evaluate_node(node.right)

        operation = type(node.op)

        if operation not in OPERATORS:
            raise ValueError("Unsupported operator.")

        if operation == ast.Pow:
            if abs(right) > 1000:
                raise ValueError("Exponent is too large.")

            if type(left) is int and type(right) is int:
                if right > 0 and left.bit_length() * right > 4096:
                    raise ValueError("Result may be too large.")

        result = OPERATORS[operation](left, right)

        return check_number(result)

    elif isinstance(node, ast.UnaryOp):

        operation = type(node.op)

        if operation not in OPERATORS:
            raise ValueError("Unsupported operator.")

        result = OPERATORS[operation](
            evaluate_node(node.operand)
        )

        return check_number(result)

    raise ValueError("Unsupported expression.")


def calculate(expression):

    expression = expression.strip()

    expression = expression.replace("×", "*")
    expression = expression.replace("÷", "/")
    expression = expression.replace("−", "-")
    expression = expression.replace("^", "**")

    if len(expression) > 500:
        raise ValueError("Expression is too long.")

    tree = ast.parse(expression, mode="eval")

    if sum(1 for _ in ast.walk(tree)) > 100:
        raise ValueError("Expression is too complex.")

    return evaluate_node(tree.body)


if __name__ == "__main__":

    while True:
        expression = input("Enter calculation: ")
        if expression.lower() == "exit":
            break
        try:
            result = calculate(expression)
            print("Result:", result)
        except Exception as e:
            print("Error:", e)