def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))          # explicit type casting
        except ValueError:
            print("Invalid input! Enter a whole number.")

def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))

while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome check")
    print("3. GCD / LCM")
    print("4. Numeric pyramid")
    print("5. Future option (coming soon)")
    print("6. Exit")
    choice = input("Enter choice: ").strip()

    if choice not in ("1", "2", "3", "4", "5", "6"):
        print("Invalid choice, try again.")
        continue                                # re-prompt
    if choice == "1":
        n = get_int("Enter a number: ")
        if n < 2:
            print("Enter a number >= 2")
        else:
            print("Prime factors:", prime_factors(n))
            print("Is prime:", is_prime(n))
    elif choice == "2":
        n = get_int("Enter a number: ")
        print("Armstrong:", is_armstrong(n))
        print("Palindrome:", is_palindrome(n))
    elif choice == "3":
        a = get_int("First number: ")
        b = get_int("Second number: ")
        if a == 0 or b == 0:
            print("Numbers must be non-zero.")
        else:
            g = gcd(a, b)
            print("GCD =", g, "| LCM =", abs(a * b) // g)
    elif choice == "4":
        pyramid(get_int("Number of rows: "))
    elif choice == "5":
        pass                                    # placeholder for future option
    elif choice == "6":
        print("Goodbye!")
        break