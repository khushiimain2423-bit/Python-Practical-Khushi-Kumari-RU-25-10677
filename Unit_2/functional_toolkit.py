operations_count = 0                            # global variable

def track():
    global operations_count
    operations_count += 1

# ---- (a) Recursion ----
def fibonacci(n):
    return n if n <= 1 else fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])

def binary_search(lst, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)

# ---- (b) Arguments & scope ----
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_message = f"{greeting}, {name}{punctuation}"   # local scope
    return local_message

def read_numbers():
    return [int(x) for x in input("Enter numbers separated by space: ").split()]

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive sum  4. Binary search")
    print("5. Default/keyword args demo  6. Lambda pipeline  7. Show op count  8. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        track(); n = int(input("n: "))
        print([fibonacci(i) for i in range(n)])
    elif ch == "2":
        track(); print("Factorial =", factorial(int(input("n: "))))
    elif ch == "3":
        track(); print("Sum =", list_sum(read_numbers()))
    elif ch == "4":
        track(); lst = sorted(read_numbers())
        t = int(input("Target: "))
        idx = binary_search(lst, t, 0, len(lst) - 1)
        print("Sorted list:", lst)
        print("Found at index", idx if idx != -1 else "-- not found")
    elif ch == "5":
        print(greet("Asha"))                                    # defaults
        print(greet("Ravi", "Welcome"))
        print(greet(punctuation="?", name="Sam", greeting="Hey"))  # keyword args
    elif ch == "6":
        track(); data = read_numbers()
        no_neg = list(filter(lambda x: x >= 0, data))
        evens = list(filter(lambda x: x % 2 == 0, no_neg))
        squared = list(map(lambda x: x ** 2, evens))
        discounted = list(map(lambda x: round(x * 0.9, 2), no_neg))
        print("Negatives removed :", no_neg)
        print("Evens extracted   :", evens)
        print("Squared evens     :", squared)
        print("10% discounted    :", discounted)
    elif ch == "7":
        print("Total operations executed:", operations_count)
    elif ch == "8":
        break
    else:
        print("Invalid choice.")