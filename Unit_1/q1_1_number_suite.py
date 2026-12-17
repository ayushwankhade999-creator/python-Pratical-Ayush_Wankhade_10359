# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=1):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors_and_check():
    n = read_int("Enter a number (>= 2): ", 2)
    temp, factors, d = n, [], 2
    while temp > 1:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    print(f"Prime factors of {n}: {factors}")
    print(f"{n} is {'a prime' if factors == [n] else 'not a prime'} number.")


def armstrong_palindrome():
    n = read_int("Enter a number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"{n} {'is' if total == n else 'is not'} an Armstrong number.")
    print(f"{n} {'is' if digits == digits[::-1] else 'is not'} a Palindrome.")


def gcd_lcm():
    a = read_int("Enter first number: ")
    b = read_int("Enter second number: ")
    x, y = a, b
    while y:
        x, y = y, x % y            # Euclid using the % operator
    print(f"GCD = {x}, LCM = {a * b // x}")


def pyramid():
    rows = read_int("Number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid")
        print("5. Reserved for future option")
        print("0. Exit")
        choice = input("Choice: ").strip()
        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("Invalid choice, try again.")
            continue                # re-prompt on invalid choice
        if choice == "0":
            print("Goodbye!")
            break                   # exit
        elif choice == "1":
            prime_factors_and_check()
        elif choice == "2":
            armstrong_palindrome()
        elif choice == "3":
            gcd_lcm()
        elif choice == "4":
            pyramid()
        else:
            pass                    # placeholder for a future option
            print("Coming soon...")


if __name__ == "__main__":
    main()
