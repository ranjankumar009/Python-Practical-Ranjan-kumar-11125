# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def get_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    factors = []
    d = 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
        if d * d > n and n > 1:
            factors.append(n)
            break
    return factors


def prime_option():
    n = get_int("Enter a number (>= 2): ", 2)
    print(f"  {n} is {'a prime' if is_prime(n) else 'not a prime'} number.")
    print("  Prime factors:", " x ".join(str(f) for f in prime_factors(n)))


def armstrong_palindrome_option():
    n = get_int("Enter a non-negative number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  {n} is {'an Armstrong' if total == n else 'not an Armstrong'} number.")
    rev = 0
    temp = n
    while temp > 0:
        rev = rev * 10 + temp % 10
        temp //= 10
    print(f"  {n} is {'a Palindrome' if rev == n else 'not a Palindrome'}.")


def gcd_lcm_option():
    a = get_int("Enter first number (> 0): ", 1)
    b = get_int("Enter second number (> 0): ", 1)
    x, y = a, b
    while y:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def pyramid_option():
    rows = get_int("Enter number of rows: ", 1)
    for i in range(1, rows + 1):
        line = ""
        for _ in range(rows - i):
            line += "  "
        for j in range(1, i + 1):
            line += f"{j} "
        for j in range(i - 1, 0, -1):
            line += f"{j} "
        print(line)


def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime check & prime factors")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("  Invalid choice, please try again.")
            continue                      # re-prompt invalid choices
        if choice == "0":
            print("Goodbye!")
            break                         # exit the loop
        elif choice == "1":
            prime_option()
        elif choice == "2":
            armstrong_palindrome_option()
        elif choice == "3":
            gcd_lcm_option()
        elif choice == "4":
            pyramid_option()
        elif choice == "5":
            pass                          # placeholder for a future feature
            print("  Option 5 is coming soon.")


if __name__ == "__main__":
    main()
