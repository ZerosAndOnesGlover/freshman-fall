import math

pi = math.pi
large = 1234567.891234
small = 0.00001234
score = 0.87666666

print(f"{pi:.2f}")
print(f"{pi:.4f}")
print(f"{pi:.6f}")
print(f"{pi:.8f}")
print(f"{large:,.2f}")
print(f"{small:.3e}")
print(f"{score:.1%}")
print(f"{255:d} / {255:x} / {255:b}")
word = "Python"
print(f"{word:>12}")
print(f"{word:<12}")
print(f"{word:^12}")
