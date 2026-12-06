# MATH 151 · Discrete Mathematics for Computer Science

**Course:** MATH 151 — Discrete Mathematics for Computer Science **Programme:** B.Sc. Computer Science and Engineering, Year 1 (Freshman) **Semester:** Fall 2026: Monday 7 December to Friday 5 March 2027 (finals 8–12 March) **Source materials:** `3. MATH 151 - Discrete Mathematics for Computer Science`

MATH 151 covers the discrete mathematics that underpins computer science: logic and proof, sets, functions and relations, counting, recurrences, graphs, trees and number theory. It is assessed by problem sets, weekly quizzes and completion-checked labs.

---

## Topics

| Week | Topic |
|---|---|
| 0 | Propositional logic |
| 1 | Predicates and quantifiers |
| 2 | Proof techniques — `week2/PS 2.md`, `week2/Lab 2.md` (Quiz 2 is in `week2/` in course materials but its answer sheet is in `week1/Quiz 2.md`) |
| 3 | Induction — `week3/Quiz 3.md`, `week3/PS 3.md`, `week3/Lab 3.md` |
| 4 | Sets — `week4/Quiz 4.md`, `week4/PS 4.md`, `week4/Lab 4.md` |
| 5 | Functions |
| 6 | Relations |
| 7 | Counting |
| 8 | Advanced counting |
| 9 | Recurrences |
| 10 | Graphs |
| 11 | Trees |
| 12 | Number theory |

Each course folder has `week0/` … `week12/`, one per teaching week, and each `weekN/` also has a `practice/` folder for classwork, test code and experiments that is never submitted.

---

## Assessment

| Component | Weight | Points each | Naming |
|---|---|---|---|
| Problem Sets | 40% | 100 | `weekN/PS N.md` |
| Quizzes | 15% | 20 | `weekN/Quiz N.md` |
| Labs | 15% | completion | `weekN/Lab N.md` |
| Midterm 1 | 10% | 100 | `week6/Midterm 1.md` |
| Final Exam | 20% | 100 | `week12/Final Exam.md` |

MATH 151 has thirteen problem sets (PS 0–12, lowest one dropped), twelve weekly quizzes (Quiz 1–12, lowest one dropped) and thirteen labs (Lab 0–12, graded on completion). A quiz is filed in the week it is administered, so Quiz *N* (which covers Week *N−1*) lives in `weekN/`. Each lab meets the Wednesday after its material but is filed with that material, so Lab *N* lives in `weekN/`. Problem sets, labs, quizzes and exams are all answer sheets in the same layout.

Midterm 1 is sat on Friday 22 January 2027, 18:00–19:15 in VNC 200, and covers Weeks 0–5. Its sheet follows the six problems of the review and practice paper in `MATH151 Week6/assignments/`. The Final Exam is on Monday 8 March 2027, 08:00–10:00 in VNC 200, and covers Weeks 0–12. No Final paper exists in the course materials yet, so its sheet has a single answer block.

---

## How each assessment is submitted

1. The answer is written under each heading of the answer sheet.
2. The sheet's frontmatter is set to `status: submitted`.
3. The work is committed and pushed.
4. After grading, the sheet's `score:` is filled in and its status set to `graded`.

---

## What is ignored

- `.gitignore` at the repo root applies to every course: OS files, editor files, Python bytecode and Obsidian workspace state.
- The final rule, `practice/`, ignores every week's practice folder, so classwork, test code and experiments stay local. Anything meant for grading goes in `weekN/` itself.

---
