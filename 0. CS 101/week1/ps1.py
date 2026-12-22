#!/usr/bin/env python3
"""ps1.py - CS 101, Week 1, Problem Set 1."""

# --- B1 ---
s = input("Enter a string: ")
print(f"Input:      {s!r}")
print(f"Length:     {len(s)}")
print(f"Type:       {type(s)}")
try:
    print(f"As int:     {int(s)}")
except ValueError:
    print("As int:     not a valid integer")
try:
    print(f"As float:   {float(s)}")
except ValueError:
    print("As float:   not a valid float")
print(f"Truthy:     {bool(s)}")
print(f"First char: {s[0]!r}" if s else "First char: (none - empty string)")
print(f"Last char:  {s[-1]!r}" if s else "Last char:  (none - empty string)")

# --- B2 ---
print(f"{'2 ** 32':<30} {2 ** 32}")
print(f"{'365 * 24 * 60 * 60':<30} {365 * 24 * 60 * 60}")
leap_expr = "(2023 % 4 == 0 and 2023 % 100 != 0) or 2023 % 400 == 0"
leap_2023 = (2023 % 4 == 0 and 2023 % 100 != 0) or 2023 % 400 == 0
print(f"{leap_expr:<30} {leap_2023}")
print(f"{'len(str(2 ** 100))':<30} {len(str(2 ** 100))}")
palindrome_expr = '"racecar" == "racecar"[::-1]'
print(f"{palindrome_expr:<30} {'racecar' == 'racecar'[::-1]}")

# --- B3 ---
n = int(input("Enter a positive integer: "))
print(f"Number:      {n}")
print(f"Binary:      {n:b}")
print(f"Hexadecimal: {n:x}")
print(f"Bits needed: {len(f'{n:b}')}")
print(f"Parity:      {'even' if n & 1 == 0 else 'odd'}")
# A power of two has exactly one 1-bit; n - 1 turns that bit off and every bit below it on,
# so n & (n - 1) is 0. Guard n > 0 because 0 & -1 is also 0.
print(f"Power of 2:  {'yes' if n > 0 and n & (n - 1) == 0 else 'no'}")
print(f"Times 8:     {n << 3}")   # shifting left by 3 multiplies by 2**3 = 8
print(f"Halved:      {n >> 1}")   # shifting right by 1 is floor division by 2

# --- B4 ---
raw_p = input("Principal: ")
raw_r = input("Annual rate (%): ")
raw_y = input("Years: ")
try:
    principal = float(raw_p)
    annual_rate = float(raw_r)
    years = int(raw_y)
except ValueError:
    print("Please enter numbers only.")
else:
    r = annual_rate / 12 / 100
    n = years * 12
    monthly_payment = principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)
    total_paid = monthly_payment * n
    total_interest = total_paid - principal
    print(f"Monthly payment: ${monthly_payment:,.2f}")
    print(f"Total paid:      ${total_paid:,.2f}")
    print(f"Total interest:  ${total_interest:,.2f}")
    print(f"Interest / principal: {total_interest / principal:.2%}")
