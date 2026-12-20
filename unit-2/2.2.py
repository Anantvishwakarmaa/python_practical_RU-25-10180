# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0


def track():
    global operations_count
    operations_count += 1


def fibonacci(n):
    track()
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def recursive_sum(lst):
    track()
    return 0 if not lst else lst[0] + recursive_sum(lst[1:])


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


def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_message = f"{greeting}, {name}{punctuation}"
    return local_message


def scope_demo():
    x = "local x"
    print("Inside function :", x)
    print("Global counter  :", operations_count)


def pipeline(data):
    track()
    no_negatives = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, no_negatives))
    discounted = list(map(lambda x: round(x * 0.9, 2), no_negatives))
    squared = list(map(lambda x: x ** 2, evens))
    return no_negatives, evens, discounted, squared


def read_list():
    return [float(x) if "." in x else int(x) for x in input("Enter numbers separated by spaces: ").split()]


def main():
    while True:
        print("\n===== Functional & Recursive Toolkit =====")
        print("1. Fibonacci series\n2. Factorial\n3. Recursive list sum\n4. Binary search")
        print("5. Default / keyword arguments & scope\n6. Lambda-Filter-Map pipeline\n0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                n = int(input("How many terms? "))
                print([fibonacci(i) for i in range(n)])
            elif ch == "2":
                n = int(input("Enter n: "))
                print(f"{n}! = {factorial(n)}")
            elif ch == "3":
                print("Sum =", recursive_sum(read_list()))
            elif ch == "4":
                lst = sorted(read_list())
                target = int(input("Search for: "))
                idx = binary_search(lst, target)
                print(f"Sorted list: {lst}")
                print(f"Found at index {idx}" if idx != -1 else "Not found")
            elif ch == "5":
                print(greet("Asha"))
                print(greet("Ravi", "Welcome"))
                print(greet(punctuation="?", name="Meena", greeting="Hi"))
                scope_demo()
            elif ch == "6":
                data = read_list()
                neg_removed, evens, disc, sq = pipeline(data)
                print("Negatives removed :", neg_removed)
                print("Even numbers      :", evens)
                print("10% discounted    :", disc)
                print("Squares of evens  :", sq)
            elif ch == "0":
                print(f"Total operations executed: {operations_count}")
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input!")


if __name__ == "__main__":
    main()