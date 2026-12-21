# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0      # global variable tracking total operations executed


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
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_message = f"{greeting}, {name}{punctuation}"   # local scope variable
    return local_message


def scope_demo():
    track()
    x = "local x"
    def inner():
        nonlocal x
        x = "modified by inner (nonlocal)"
    inner()
    print("  Local variable after inner():", x)
    print("  Global operations_count      :", operations_count)


# ---------- (c) Functional pipeline ----------
def pipeline(data):
    track()
    no_negatives = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, no_negatives))
    discounted = list(map(lambda x: round(x * 0.9, 2), no_negatives))
    squared = list(map(lambda x: x ** 2, evens))
    print("  Original list         :", data)
    print("  After removing negatives:", no_negatives)
    print("  Even numbers          :", evens)
    print("  10% discounted values :", discounted)
    print("  Squares of evens      :", squared)


def read_int_list(prompt):
    while True:
        try:
            return [int(x) for x in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("  Please enter only integers.")


def main():
    while True:
        print("\n===== Functional & Recursive Toolkit =====")
        print("1. Fibonacci   2. Factorial   3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Default/keyword arguments & scope demo")
        print("6. Lambda/filter/map pipeline")
        print("0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                n = int(input("n: "))
                print("  Fibonacci series:", [fibonacci(i) for i in range(n)])
            elif ch == "2":
                n = int(input("n: "))
                print(f"  {n}! =", factorial(n))
            elif ch == "3":
                print("  Sum =", list_sum(read_int_list("Enter numbers: ")))
            elif ch == "4":
                lst = sorted(read_int_list("Enter numbers: "))
                t = int(input("Target: "))
                idx = binary_search(lst, t)
                print(f"  Sorted list: {lst}")
                print(f"  Found at index {idx}" if idx != -1 else "  Not found")
            elif ch == "5":
                print(" ", greet("Ranjan"))
                print(" ", greet("Ranjan", "Welcome"))
                print(" ", greet(punctuation=".", name="Ranjan", greeting="Namaste"))
                scope_demo()
            elif ch == "6":
                pipeline(read_int_list("Enter numbers (can include negatives): "))
            elif ch == "0":
                print(f"Total recursive/function operations executed: {operations_count}")
                break
            else:
                print("  Invalid choice.")
        except ValueError:
            print("  Invalid numeric input.")
        except RecursionError:
            print("  Input too large for recursion.")


if __name__ == "__main__":
    main()
