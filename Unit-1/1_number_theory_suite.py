# Name: <Dayanand kumar> | Erp: <10446> | Unit: 1 | Question: 1.1

import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n: int) -> list[int]:
    factors = []
    num = abs(n)
    d = 2
    while d * d <= num:
        while num % d == 0:
            factors.append(d)
            num //= d
        d += 1
    if num > 1:
        factors.append(num)
    return factors


def is_armstrong(n: int) -> bool:
    if n < 0:
        return False
    digits = str(n)
    power = len(digits)
    return sum(int(ch) ** power for ch in digits) == n


def is_palindrome(n: int) -> bool:
    s = str(abs(n))
    return s == s[::-1]


def gcd_lcm(a: int, b: int) -> tuple[int, int]:
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = 0 if gcd == 0 else (abs(a) * abs(b)) // gcd
    return gcd, lcm


def pyramid_pattern(rows: int) -> None:
    for r in range(1, rows + 1):
        spaces = " " * (rows - r)
        asc = "".join(str(i) for i in range(1, r + 1))
        desc = "".join(str(i) for i in range(r - 1, 0, -1))
        print(f"{spaces}{asc}{desc}")


def read_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Invalid integer. Please try again.")


def main() -> None:
    while True:
        print("\n--- Number Theory & Pattern Suite ---")
        print("1. Prime check & prime factors")
        print("2. Armstrong & palindrome check")
        print("3. GCD & LCM")
        print("4. Numeric pyramid pattern")
        print("5. Future option (placeholder)")
        print("0. Exit")

        choice = input("Enter choice: ").strip()
        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("Invalid choice.")
            continue

        if choice == "0":
            print("Exiting...")
            break
        elif choice == "1":
            n = read_int("Enter an integer: ")
            print(f"Is prime: {is_prime(n)} | Prime factors: {prime_factors(n)}")
        elif choice == "2":
            n = read_int("Enter an integer: ")
            print(f"Armstrong: {is_armstrong(n)} | Palindrome: {is_palindrome(n)}")
        elif choice == "3":
            a = read_int("Enter first integer: ")
            b = read_int("Enter second integer: ")
            g, l = gcd_lcm(a, b)
            print(f"GCD: {g} | LCM: {l}")
        elif choice == "4":
            rows = read_int("Enter number of rows (1-9): ")
            if 1 <= rows <= 9:
                pyramid_pattern(rows)
            else:
                print("Rows must be between 1 and 9.")
        elif choice == "5":
            pass
            print("Feature coming soon.")


if __name__ == "__main__":
    main()