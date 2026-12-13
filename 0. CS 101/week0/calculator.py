# calculator.py
# CS 101, Week 0, Lab 0
# Student Name: Adebayo Glover
# Date: 2026-12-15

print("=== Simple Calculator ===")
print("Enter two numbers and I'll compute several things.\n")

a_str = input("Enter first number: ")
b_str = input("Enter second number: ")

a = float(a_str)
b = float(b_str)

print(f"\nResults for {a} and {b}:")
print(f"  Sum:          {a} + {b} = {a + b}")
print(f"  Difference:   {a} - {b} = {a - b}")
print(f"  Product:      {a} × {b} = {a * b}")
print(f"  Power:        {a} ** {b} = {a ** b}")
print(f"  Quotient:     {a} / {b} = {a / b:.6f}")
print(f"  Floor div:    {a} // {b} = {a // b}")
print(f"  Remainder:    {a} % {b} = {a % b}")
