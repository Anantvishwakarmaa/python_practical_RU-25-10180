# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

def prime_factors_and_check():
    n = int(input("Enter an integer (>= 2): "))
    if n < 2:
        print("Please enter a number >= 2.")
        return
    is_prime = True
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1
    print(f"{n} is {'a prime' if is_prime else 'not a prime'} number.")

    factors, temp, d = [], n, 2
    while temp > 1:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    print("Prime factors:", factors)


def armstrong_and_palindrome():
    n = int(input("Enter a non-negative integer: "))
    if n < 0:
        print("Number must be non-negative.")
        return
    digits = str(n)
    power = len(digits)
    total = sum(int(ch) ** power for ch in digits)
    print(f"{n} is {'an' if total == n else 'not an'} Armstrong number.")
    print(f"{n} is {'a' if digits == digits[::-1] else 'not a'} Palindrome.")


def gcd_lcm():
    a = int(input("Enter first positive integer: "))
    b = int(input("Enter second positive integer: "))
    if a <= 0 or b <= 0:
        print("Both numbers must be positive.")
        return
    x, y = a, b
    while y:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")


def pyramid():
    rows = int(input("Enter number of rows: "))
    if rows <= 0:
        print("Rows must be positive.")
        return
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def future_option():
    pass


def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid")
        print("5. (Coming soon)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("Invalid choice! Try again.")
            continue

        if choice == "0":
            print("Goodbye!")
            break

        try:
            if choice == "1":
                prime_factors_and_check()
            elif choice == "2":
                armstrong_and_palindrome()
            elif choice == "3":
                gcd_lcm()
            elif choice == "4":
                pyramid()
            else:
                future_option()
                print("This option is not available yet.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


if __name__ == "__main__":
    main()