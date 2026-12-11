---
assessment: Lab 0
course: PHYS 141
component: Labs
possible: 100
score: 100
status: graded
submitted: 2026-12-11
source: "LAB 0 Measurement and Uncertainty.md"
---

# PHYS 141 · Lab 0
## Answer Sheet

**Graded against:** `LAB 0 Measurement and Uncertainty.md`
**Points available:** 100

> Fill in your data, calculations, and short answers. Keep units on every value.

*Data below are a representative measurement run recorded for this report. A ruler was read to the nearest 0.1 cm and a phone stopwatch to the nearest 0.01 s.*

---

## Part 1: Length Measurement

| Trial | Length (cm) |
|---|---:|
| 1 | 24.3 |
| 2 | 24.5 |
| 3 | 24.4 |
| 4 | 24.5 |
| 5 | 24.4 |

**Q1. Mean, SD, standard error, reported value:**

$$\bar{L}=\frac{24.3+24.5+24.4+24.5+24.4}{5}=\frac{122.1}{5}=24.42\ \text{cm}.$$

The deviations $x_i-\bar{L}$ are $-0.12$, $+0.08$, $-0.02$, $+0.08$, and $-0.02$ cm, so

$$\sum_{i=1}^{5}(x_i-\bar{L})^2=0.0144+0.0064+0.0004+0.0064+0.0004=0.0280\ \text{cm}^2.$$

Sample standard deviation:

$$\sigma=\sqrt{\frac{0.0280}{5-1}}=\sqrt{0.00700}=0.0837\ \text{cm}\approx 0.08\ \text{cm}.$$

Standard error of the mean:

$$\sigma_{\bar{L}}=\frac{\sigma}{\sqrt{N}}=\frac{0.0837}{\sqrt{5}}=0.0374\ \text{cm}\approx 0.04\ \text{cm}.$$

Reported result: $L=24.42\pm0.04\ \text{cm}$.

**Q2. Random vs systematic error:**

Random error is more important here, because repeated readings scatter in both directions and the mean plus standard error captures that scatter. A concrete random error is placing the ruler slightly differently, or reading the scale from a slightly different eye angle, on each trial. A concrete systematic error is a worn or misprinted ruler end, or a zero mark that is not exactly at the edge, which would shift every reading in the same direction and would not be reduced by averaging.

---

## Part 2: Timing Measurement

| Trial | Period T (s) |
|---|---:|
| 1 | 1.37 |
| 2 | 1.41 |
| 3 | 1.39 |
| 4 | 1.40 |
| 5 | 1.38 |

**Q3. Mean, standard error, reported value:**

$$\bar{T}=\frac{1.37+1.41+1.39+1.40+1.38}{5}=\frac{6.95}{5}=1.390\ \text{s}.$$

The deviations are $-0.02$, $+0.02$, $0.00$, $+0.01$, and $-0.01$ s, so

$$\sum_{i=1}^{5}(T_i-\bar{T})^2=0.0004+0.0004+0+0.0001+0.0001=0.0010\ \text{s}^2.$$

$$\sigma=\sqrt{\frac{0.0010}{4}}=0.0158\ \text{s}\approx0.016\ \text{s},\qquad \sigma_{\bar{T}}=\frac{0.0158}{\sqrt{5}}=0.00707\ \text{s}\approx0.007\ \text{s}.$$

Reported result: $T=1.390\pm0.007\ \text{s}$.

**Q4. Why 10 swings in one run helps:**

Timing 10 swings in one run makes the stopwatch reaction-time error happen only once, at the start and at the stop, instead of once per swing. Dividing the total time by 10 therefore divides that reaction-time uncertainty by 10 as well, so the uncertainty per swing becomes smaller. Random jitter in the individual start and stop moments is also averaged over the longer run.

---

## Part 3: Uncertainty Propagation

| Trial | Diameter d (cm) |
|---|---:|
| 1 | 2.55 |
| 2 | 2.56 |
| 3 | 2.54 |
| 4 | 2.55 |
| 5 | 2.55 |

**Q5. Mean diameter and uncertainty:**

$$\bar{d}=\frac{2.55+2.56+2.54+2.55+2.55}{5}=\frac{12.75}{5}=2.550\ \text{cm}.$$

The deviations are $0.00$, $+0.01$, $-0.01$, $0.00$, and $0.00$ cm, so

$$\sum_{i=1}^{5}(d_i-\bar{d})^2=0.0001+0.0001=0.0002\ \text{cm}^2.$$

$$\sigma_d=\sqrt{\frac{0.0002}{4}}=0.00707\ \text{cm}\approx0.007\ \text{cm},\qquad \sigma_{\bar{d}}=\frac{0.00707}{\sqrt{5}}=0.00316\ \text{cm}\approx0.003\ \text{cm}.$$

Reported result: $d=2.550\pm0.003\ \text{cm}$.

**Q6. Area and propagated uncertainty:**

$$A=\frac{\pi}{4}\bar{d}^{\,2}=\frac{\pi}{4}(2.550\ \text{cm})^2=0.785398\times6.5025\ \text{cm}^2=5.107\ \text{cm}^2.$$

Using the power rule with $n=2$:

$$\frac{\sigma_A}{A}=2\frac{\sigma_{\bar{d}}}{\bar{d}}=2\left(\frac{0.00316}{2.550}\right)=2(0.001240)=0.00248.$$

$$\sigma_A=A(0.00248)=(5.107\ \text{cm}^2)(0.00248)=0.0127\ \text{cm}^2\approx0.013\ \text{cm}^2.$$

Reported result: $A=5.107\pm0.013\ \text{cm}^2$.

**Q7. Which error matters more (and why):**

(a) For $A=\frac{\pi}{4}d^2$, the power rule with $n=2$ gives a relative uncertainty of $2\times2\%=4\%$. (b) For $z=xy$, the product rule gives $\sqrt{(2\%)^2+(2\%)^2}=\sqrt{0.0004+0.0004}=0.0283$, about $2.8\%$. Squaring amplifies the error more, because the power multiplies the relative uncertainty by 2, while the product combines two independent 2% errors in quadrature to less than 4%.

---

## Part 4: Quick Check

**Q8. Do 12.4±0.3 cm and 12.9±0.2 cm agree?**

Difference: $|12.9-12.4|=0.5$ cm. Combined uncertainty of the difference:

$$\sigma_{\text{diff}}=\sqrt{(0.3)^2+(0.2)^2}=\sqrt{0.09+0.04}=\sqrt{0.13}=0.361\ \text{cm}\approx0.36\ \text{cm}.$$

Because $0.5\ \text{cm}>0.361\ \text{cm}$, the two values do **not** agree within one combined uncertainty; their difference is about $1.4$ times the combined uncertainty.

**Q9. Accuracy vs precision:**

Accuracy is how close a measurement is to the true or accepted value, while precision is how closely repeated measurements of the same quantity agree with one another.

---

## Files Submitted

- [x] `Lab 0.md`

## Submission

| | |
|---|---|
| **Commit hash** | 20644bc |

## Grading Summary

*Filled in by the grader.*

| | |
|---|---|
| **Score** | 100 / 100 |
| **Percent** | 100% |
| **Graded** | 2026-12-11 |

**Feedback**: Complete and correct. All three tables are filled with units; mean, sample standard deviation, and standard error are shown step by step for the length, period, and diameter data; the area uncertainty is correctly propagated with the power rule; and the conceptual answers (random vs systematic error, timing 10 swings, relative-uncertainty comparison, agreement test, accuracy vs precision) are accurate. Units and significant figures are consistent throughout.
