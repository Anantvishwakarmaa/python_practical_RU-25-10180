# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b
    if op == "pow":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number.")
        return math.sqrt(a)
    if op == "log":
        return math.log(a) if b is None else math.log(a, b)
    if op in ("sin", "cos", "tan"):
        return round(getattr(math, op)(math.radians(a)), 10)
    raise ValueError("Unknown operation.")


MENU = """
===== Scientific Calculator =====
add, sub, mul, div, pow  -> two numbers
sqrt, log, sin, cos, tan -> one number (angles in degrees)
history -> show history | quit -> exit
"""
BINARY = {"add", "sub", "mul", "div", "pow"}
UNARY = {"sqrt", "log", "sin", "cos", "tan"}


def main():
    print(MENU)
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        if op == "history":
            if not history:
                print("No history yet.")
            for i, h in enumerate(history, 1):
                print(f"{i}. {h['expr']} = {h['result']}")
            continue
        if op not in BINARY | UNARY:
            print("Unknown operation.")
            continue
        try:
            a = float(input("First number : "))
            b = float(input("Second number: ")) if op in BINARY else None
            result = calculate(op, a, b)
        except ValueError as e:
            print("ValueError:", e if str(e) else "invalid input")
        except ZeroDivisionError:
            print("ZeroDivisionError: cannot divide by zero.")
        except OverflowError:
            print("OverflowError: result too large.")
        except NegativeSqrtError as e:
            print("NegativeSqrtError:", e)
        else:
            expr = f"{op}({a}{', ' + str(b) if b is not None else ''})"
            history.append({"expr": expr, "result": result})
            print("Result:", result)
        finally:
            print(f"[Audit] Operations attempted: {op!r} | Valid calculations so far: {len(history)}")


if __name__ == "__main__":
    main()