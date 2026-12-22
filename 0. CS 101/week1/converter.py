#!/usr/bin/env python3
"""
converter.py - CS 101, Week 1, Lab 1
Reads one number and prints it converted several ways.
"""

KM_PER_MILE = 1.609344
KG_PER_POUND = 0.453592

raw = input("Enter a value: ")

try:
    value = float(raw)
except ValueError:
    print(f"{raw!r} is not a number.")
else:
    miles = value / KM_PER_MILE
    km = value * KM_PER_MILE
    pounds = value / KG_PER_POUND
    fahrenheit = value * 9 / 5 + 32
    kelvin = value + 273.15
    print(f"{value:.6g} km = {miles:.6g} mi")
    print(f"{value:.6g} mi = {km:.6g} km")
    print(f"{value:.6g} kg = {pounds:.6g} lb")
    print(f"{value:.6g} C = {fahrenheit:.6g} F")
    print(f"{value:.6g} C = {kelvin:.6g} K")
