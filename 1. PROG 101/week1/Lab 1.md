---
assessment: Lab 1
course: PROG 101
component: Labs
possible: 20
score:
status: not-started
submitted:
source: "LAB 1 Memory and Representation.md"
---

# PROG 101 · Lab 1
## Answer Sheet

**Graded against:** `LAB 1 Memory and Representation.md`
**Points available:** 20

---

## Part 1 — sizeof and bytes (6 pts)

### 1A sizeof table

| Type | sizeof |
|---|---:|
| char | |
| short | |
| int | |
| long | |
| long long | |
| float | |
| double | |
| long double | |

### 1B bytes of `i = 0x12345678`

Bytes in order shown:

Lowest-address byte:

Byte order:

---

## Part 2 — Two's complement (8 pts)

| Command | Result |
|---|---|
| `p/t sc` | |
| `p/t uc` | |
| `p/x s` | |
| `p/x neg` and `p/x u` | |
| `p neg == (int)u` | |
| `p/d (signed char)200` | |
| `p/u (unsigned char)-1` | |

**2A.** Why same bits for `sc` and `uc`:



**2B.** What decides meaning of `0xfffffffe`:



**2C.** Which conversion is standard-defined / implementation-defined:



---

## Part 3 — Floating point in memory (6 pts)

### 3A bytes

| Value | Bytes / hex |
|---|---|
| `1.0f` | |
| `0.1f` | |
| `0.1` (double) | |

Repeating pattern / why not exact:

### 3B precision

Which closer to 0.1? Rough decimal digits accurate:


---
