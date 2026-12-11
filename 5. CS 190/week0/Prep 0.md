---
assessment: Prep 0
course: CS 190
component: Seminar Preparation
possible: 10
score: 10
status: graded
submitted: 2026-12-11
source: "Prep Assignment.md"
---

# CS 190 · Prep 0
## Answer Sheet

**Graded against:** `Prep Assignment.md`
**Points available:** 10 (credit/no-credit on completion and evident effort)

> Fill in this sheet before the Week 0 seminar (Wed 9 Dec 2026, 12:00). Short bullets are fine.

---

## Part A — Reading Notes

### Dijkstra, "On the Cruelty of Really Teaching Computing Science"

| Prompt | Response |
|---|---|
| Central claim | Computing science is a branch of mathematics, not a craft or the study of computers; programs should be derived and justified formally, and teaching programming as mere tool-use hides the discipline's real difficulty. |
| Strongest supporting evidence/reasoning | The semantic gap between hardware and desired behavior is so large that only mathematical reasoning — specification, proof, and careful derivation — can manage the complexity reliably; informal craft methods produced the "software crisis." |
| Strongest counterargument | Decades of successful software have been built mainly through testing, iteration, code review, and engineering judgment rather than formal proof; demanding proof of every program looks impractical and ignores that most failures are requirements and coordination failures, not mathematical ones. |
| Your own position | I agree that the mathematical core is real and undervalued, especially for safety-critical code, but Dijkstra overstates it: engineering judgment, empirical testing, and human coordination are not "mere craft" but essential parts of the discipline. |

### ACM/IEEE Computing Curricula excerpt

| Prompt | Response |
|---|---|
| Central claim | Computer science is a distinct profession and academic discipline with a shared body of knowledge, core concepts, and subfields, defined by its professional societies rather than by any single method or tool. |
| Strongest supporting evidence/reasoning | The definition is a broad consensus built from curriculum reports, accreditation standards, and the field's own subdisciplines (theory, systems, software, applications), which gives it institutional authority and practical stability. |
| Strongest counterargument | Consensus documents are conservative and lag behind fast-moving areas such as machine learning and data science, and their broad, inclusive definition blurs the very boundaries the lecture wants to draw between CS, SE, and CE. |
| Your own position | I find it a useful map for curriculum and careers, but it describes the profession's territory rather than its essence; Dijkstra's narrower mathematical core explains better what unifies that territory. |

### Russell & Norvig, *AIMA* 4th ed., §1.1

| Prompt | Response |
|---|---|
| Central claim | AI is the study and construction of intelligent agents, and the field can be organized around four definitions — thinking humanly, acting humanly, thinking rationally, and acting rationally — with the authors choosing rational action as the unifying framework. |
| Strongest supporting evidence/reasoning | The rational-agent approach is general, mathematically tractable, and does not require mimicking human thought; it connects AI to economics, control theory, and decision theory and scales from simple to complex environments. |
| Strongest counterargument | Real agents have bounded rationality and limited information, and optimizing a specified objective can produce narrow or harmful behavior without anything like understanding; the framework also leaves out embodiment, emotion, and social intelligence. |
| Your own position | I think rational agency is the most useful engineering framework for AI, but it is only as good as the objective it is given — which makes choosing that objective an ethical decision, not a purely technical one. |

---

## Part B — One Discussion Question

**Question chosen:** Q7 — Can you think of a counterexample — a genuinely value-neutral technical artifact where the "neutrality is a myth" claim doesn't hold? Or do you find the claim fully persuasive?

**Answer (4–6 sentences):**

I would try a counterexample from pure mathematics: a sorting algorithm such as quicksort seems value-neutral, because it only puts items in order and does not care what those items mean. But even there, choices about stability, memory use, and comparison criteria encode priorities, and the algorithm becomes value-laden once it is embedded in a system that decides what to sort and why. A plain resistor is similarly neutral as a component, yet the decision to use it in a particular circuit, at a particular rating, is a design choice with consequences. So I find the "neutrality is a myth" claim persuasive for systems and deployments, while granting that abstract mathematical objects can be neutral in themselves. The useful distinction is between an artifact's internal abstraction and its role in the world.

---

## Part C — One Question for the Class

**Question:** If computer science is fundamentally mathematics, why do its most consequential decisions — what to optimize, whose data to collect, which failure modes to tolerate — look like engineering and policy choices rather than theorems, and who should be accountable for making them?

---

## Grading Summary

| Item | Pts | Score | Notes |
|---|---:|---:|---|
| Evident engagement with readings/lecture | 10 | 10 | All three readings covered with position and counterargument; discussion question answered, plus a genuine open question. |
| **Total** | **10** | **10** | |

**Graded by:** Claude (ta mode)
**Date:** 2026-12-11

