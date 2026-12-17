# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b
def power(a, b): return math.pow(a, b)


def sqrt(a, _=None):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a, _=None): return math.log(a)          # ValueError if a <= 0
def sin(a, _=None): return math.sin(math.radians(a))
def cos(a, _=None): return math.cos(math.radians(a))
def tan(a, _=None): return math.tan(math.radians(a))


BINARY = {"1": ("Add", add), "2": ("Subtract", sub), "3": ("Multiply", mul),
          "4": ("Divide", div), "5": ("Power", power)}
UNARY = {"6": ("Square root", sqrt), "7": ("Logarithm (ln)", log),
         "8": ("sin (deg)", sin), "9": ("cos (deg)", cos), "10": ("tan (deg)", tan)}

history = []
attempts = 0


def main():
    global attempts
    while True:
        print("\n=== SCIENTIFIC CALCULATOR ===")
        for k, (name, _) in {**BINARY, **UNARY}.items():
            print(f"{k:>2}. {name}")
        print(" h. History\n q. Quit")
        choice = input("Choice: ").strip().lower()
        if choice == "q":
            break
        if choice == "h":
            for i, h in enumerate(history, 1):
                print(f"{i}. {h['op']}({h['inputs']}) = {h['result']}")
            if not history:
                print("No history yet.")
            continue
        if choice not in BINARY and choice not in UNARY:
            print("Invalid choice.")
            continue

        attempts += 1
        status = "FAILED"
        try:
            if choice in BINARY:
                name, fn = BINARY[choice]
                a = float(input("First number: "))
                b = float(input("Second number: "))
                result, inputs = fn(a, b), (a, b)
            else:
                name, fn = UNARY[choice]
                a = float(input("Number: "))
                result, inputs = fn(a), (a,)
        except ValueError as e:
            print("Value error: invalid number or math domain ->", e)
        except ZeroDivisionError:
            print("Error: division by zero is not allowed.")
        except OverflowError:
            print("Error: result too large to compute.")
        except NegativeSqrtError as e:
            print("Custom error:", e)
        else:
            print(f"Result = {result}")
            history.append({"op": name, "inputs": inputs, "result": result})
            status = "SUCCESS"
        finally:
            print(f"[AUDIT] attempt #{attempts} -> {status} | valid calculations stored: {len(history)}")


if __name__ == "__main__":
    main()
