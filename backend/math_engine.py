"""Math solving in three layers: calculator, natural language, then AI."""

import ast
import re
import subprocess
import uuid

import ollama

from calculator import calculate
from math_parser import calculate_natural_language


DIRECT_EXPRESSION = re.compile(r"^[0-9\s+*/().,^%×÷−-]+$")


def format_result(result):
    """Return a short, readable answer for direct calculations."""
    if isinstance(result, float) and result.is_integer():
        return str(int(result))
    return str(result)


def solve_directly(question):
    """Try the calculator and natural-language parser in that order."""
    question = question.strip().rstrip("?!")

    if DIRECT_EXPRESSION.fullmatch(question):
        try:
            return format_result(calculate(question))
        except (ArithmeticError, SyntaxError, ValueError):
            return None

    try:
        result = calculate_natural_language(question)
        if result is not None:
            return format_result(result)
    except (ArithmeticError, SyntaxError, ValueError):
        return None

    return None


def is_math_request(question):
    """Identify math locally when possible, avoiding the routing model."""
    if DIRECT_EXPRESSION.fullmatch(question.strip().rstrip("?!")):
        return True

    if solve_directly(question) is not None:
        return True

    math_words = (
        "solve", "equation", "derivative", "differentiate", "integral",
        "integrate", "factor", "matrix", "probability", "statistics",
        "algebra", "calculus", "geometry", "trigonometry", "calculate",
        "compute", "evaluate", "quadratic", "limit", "proof"
    )
    question = question.lower()
    return any(word in question for word in math_words)


def generate_sympy_code(question):
    rules = """
You are STAR MIND's mathematical code generation engine.

Convert the user's mathematical problem into executable Python code using
SymPy. Return only Python code, without Markdown or explanations.

Rules:
1. Always import sympy as sp.
2. Define all required symbols.
3. Prefer exact symbolic calculations.
4. Always print the final result.
5. Never use input(), eval(), exec(), subprocess, files, networks or system commands.
6. Use only SymPy and safe mathematical operations.
7. If the problem cannot be solved, print a clear error.
"""

    response = ollama.chat(
        model="qwen2.5",
        messages=[
            {"role": "system", "content": rules},
            {"role": "user", "content": question}
        ],
        options={"temperature": 0},
        stream=False
    )

    return response["message"]["content"].strip()


def clean_generated_code(code):
    code = code.strip()
    blocks = re.findall(
        r"```(?:python)?[ \t]*\n(.*?)```",
        code,
        flags=re.DOTALL | re.IGNORECASE
    )

    if len(blocks) == 1:
        return blocks[0].strip()
    if len(blocks) > 1:
        raise ValueError("Multiple code blocks generated.")
    return code


def execute_code(code):
    container_name = f"starmind-math-{uuid.uuid4().hex}"

    try:
        code = clean_generated_code(code)
        ast.parse(code)

        result = subprocess.run(
            [
                "docker", "run", "--rm",
                "--name", container_name,
                "--network", "none",
                "--memory", "256m",
                "--cpus", "1",
                "--pids-limit", "32",
                "--read-only",
                "--cap-drop", "ALL",
                "--security-opt", "no-new-privileges",
                "-i", "starmind-math", "python", "-B", "-"
            ],
            input=code,
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode != 0:
            error = result.stderr.strip() or "The calculation failed."
            return f"Execution error: {error}"

        output = result.stdout.strip()
        return output or "No output generated."

    except SyntaxError as error:
        return f"Invalid Python code: {error}"
    except subprocess.TimeoutExpired:
        try:
            subprocess.run(
                ["docker", "rm", "-f", container_name],
                capture_output=True,
                timeout=5
            )
        except Exception:
            pass
        return "Calculation timed out."
    except FileNotFoundError:
        return "Docker is not installed or available."
    except Exception as error:
        return f"Execution error: {error}"


def explain_answer(question, answer):
    """Stream an explanation only for the complex AI path."""
    response = ollama.chat(
        model="gpt-oss:20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are STAR MIND's mathematical reasoning engine. "
                    "Explain results clearly and concisely. "
                    "Use LaTeX only for mathematical expressions. "
                    "Use $...$ for inline equations and $$...$$ "
                    "for standalone equations. "
                    "Use normal text for explanations. "
                    "Do not put equations inside code blocks."
                )
            },
            {"role": "user", "content": f"Question: {question}\nAnswer: {answer}"}
        ],
        options={"temperature": 0.1},
        stream=True
    )

    for chunk in response:
        content = chunk.get("message", {}).get("content", "")
        if content:
            yield content


def main_math_engine(question):
    if len(question) > 1000:
        yield "Question is too long. Please provide a shorter question."
        return

    try:
        direct_answer = solve_directly(question)
        if direct_answer is not None:
            yield direct_answer
            return

        if DIRECT_EXPRESSION.fullmatch(question.strip().rstrip("?!")):
            yield "Invalid mathematical expression."
            return

        code = generate_sympy_code(question)
        execution_result = execute_code(code)
        yield from explain_answer(question, execution_result)

    except Exception as error:
        yield f"Error in processing the question: {error}"
