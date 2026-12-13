# temperature.py
# CS 101, Week 0, Lab 0
# Student Name: Adebayo Glover
# Date: 2026-12-15

print("=== Temperature Converter ===\n")

# --- Part 1: Boiling point of water (100°C) ---
celsius = 100.0
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
print("Boiling point of water:")
print(f"  {celsius}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K")

# --- Part 2: -40 degrees (the famous crossover point) ---
celsius = -40.0
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
print("\n-40 degrees:")
print(f"  {celsius}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K")

# --- Part 3: Normal human body temperature (98.6°F) ---
fahrenheit = 98.6
celsius = (fahrenheit - 32) * 5 / 9
kelvin = celsius + 273.15
print("\nHuman body temperature:")
print(f"  {fahrenheit}°F = {celsius:.2f}°C = {kelvin:.2f}K")

# --- CHALLENGE: Absolute zero (-273.15°C) ---
celsius = -273.15
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
print("\nAbsolute zero:")
print(f"  {celsius}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K")
