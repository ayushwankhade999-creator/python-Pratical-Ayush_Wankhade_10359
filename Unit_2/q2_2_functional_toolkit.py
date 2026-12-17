# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0  # global variable tracking total operations executed


def track():
    global operations_count
    operations_count += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    """Recursive binary search; lst must be sorted. Default argument: high."""
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def final_price(price, discount=10, tax=18):
    """Default arguments."""
    track()
    local_total = price - price * discount / 100   # local scope variable
    return round(local_total * (1 + tax / 100), 2)


def demo_arguments():
    print("Positional      :", final_price(1000))
    print("Keyword args    :", final_price(price=1000, tax=5, discount=20))
    print("Mixed           :", final_price(500, tax=0))
    print("Global ops count:", operations_count)


# ---------- (c) Lambda / filter / map pipeline ----------
def pipeline(data, discount_pct):
    track()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    print("Cleaned (no negatives):", cleaned)
    print("Even numbers          :", evens)
    print(f"After {discount_pct}% discount   :", discounted)
    print("Squared values        :", squared)


def read_numbers():
    while True:
        try:
            return [float(x) if "." in x else int(x) for x in input("Enter numbers (comma separated): ").split(",")]
        except ValueError:
            print("Please enter valid numbers only.")


def main():
    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Recursion (fibonacci, factorial, list sum, binary search)")
        print("2. Default/keyword arguments & scope")
        print("3. Lambda / filter / map pipeline")
        print("0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            n = int(input("Enter n (0-25): "))
            print("Fibonacci series:", [fibonacci(i) for i in range(n + 1)])
            print(f"Factorial of {n}:", factorial(n))
            nums = sorted(read_numbers())
            print("Sorted list:", nums, "| Sum:", list_sum(nums))
            t = int(input("Search value: "))
            idx = binary_search(nums, t)
            print(f"Found at index {idx}" if idx != -1 else "Not found")
            print("Total operations so far:", operations_count)
        elif ch == "2":
            demo_arguments()
        elif ch == "3":
            pipeline(read_numbers(), float(input("Discount %: ")))
        elif ch == "0":
            print("Total operations executed:", operations_count)
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
