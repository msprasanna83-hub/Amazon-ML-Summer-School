# Baseline Assessment Results — Challenge #62: ML Summer School 2026 (Amazon)

**Domain:** Domain 1 – AI & Data Intelligence  
**Challenge:** #62 – ML Summer School 2026 (Amazon)  
**Student Name:** Prasanna M S (`7376252AL187`)  
**Week:** Week 1 (Days 1–5)  
**Assessment Status:** `COMPLETED` *(Genuine student responses evaluated by `assessment/baseline_assessment.py`)*  
**Assessment Date:** `2026-12-25` (`2026-12-25T21:19:59`)  
**Raw Result File:** `results/baseline_result.json`

---

## 1. Evaluation Methodology

The baseline assessment evaluates **15 beginner-friendly questions (1 mark each, total = 15 marks)** across five core areas required for Week 1. Each question was answered directly by the student and graded objectively by `assessment/baseline_assessment.py` against the answer key.

### Score Interpretation Rubric
- **13–15 (85%–100%):** Strong baseline readiness — ready to advance to Pandas/NumPy data cleaning in Week 2.
- **9–12 (60%–84%):** Moderate baseline readiness — solid basics with targeted topics to revise.
- **5–8 (33%–59%):** Developing baseline — revise Python fundamentals, loops, and dataset concepts.
- **0–4 (0%–32%):** Beginner baseline — start with structured daily Python and logic practice.

---

## 2. Recorded Baseline Scores

| Section | Topic | Score | Max | Percentage | Status |
|---|---|---:|---:|---:|---|
| A | Python Programming Basics | 3 | 3 | 100.0% | Completed |
| B | Variables and Data Types | 3 | 3 | 100.0% | Completed |
| C | Conditions and Loops | 2 | 3 | 66.7% | Completed |
| D | Logical Thinking | 3 | 3 | 100.0% | Completed |
| E | Basic Data Literacy & Datasets | 3 | 3 | 100.0% | Completed |
| **Total** | | **14** | **15** | **93.3%** | **Strong baseline readiness** |

---

## 3. Question-Level Response Review

| Q | Section | Your Answer | Correct Answer | Result | Review Note |
|---|---|---:|---:|---|---|
| Q1 | Python Programming Basics | B | B | Correct | `print()` displays output in Python. |
| Q2 | Python Programming Basics | B | B | Correct | `10 // 3` performs floor division → `3`. |
| Q3 | Python Programming Basics | C | C | Correct | `#` starts a single-line comment. |
| Q4 | Variables and Data Types | B | B | Correct | `3.14` is a `float`. |
| Q5 | Variables and Data Types | C | C | Correct | `input()` always returns `str`. |
| Q6 | Variables and Data Types | C | C | Correct | `total_marks` is a valid identifier. |
| Q7 | Conditions and Loops | C | B | **Missed** | `range(1, 5)` yields `1, 2, 3, 4` (4 times) — the stop value `5` is excluded. |
| Q8 | Conditions and Loops | A | A | Correct | Both conditions are True, so branch `A` runs. |
| Q9 | Conditions and Loops | B | B | Correct | `break` exits the loop immediately. |
| Q10 | Logical Thinking | B | B | Correct | Differences `+4, +6, +8, +10, +12` → `42`. |
| Q11 | Logical Thinking | B | B | Correct | Initializing to `nums[0]` handles all-negative lists too. |
| Q12 | Logical Thinking | B | B | Correct | Odd numbers in `1..5` are `1, 3, 5` → sum is `9`. |
| Q13 | Basic Data Literacy & Datasets | B | B | Correct | Each row is one individual observation/record. |
| Q14 | Basic Data Literacy & Datasets | B | B | Correct | Blank entries in a column are missing values. |
| Q15 | Basic Data Literacy & Datasets | B | B | Correct | The column being predicted is the target/label variable. |

---

## 4. Strengths

- **Python Programming Basics (3/3 — 100%):** Clear grasp of output, floor division, and comments.
- **Variables and Data Types (3/3 — 100%):** Strong understanding of types, `input()` return type, and naming rules.
- **Logical Thinking (3/3 — 100%):** Accurate pattern recognition and loop-trace reasoning.
- **Basic Data Literacy & Datasets (3/3 — 100%):** Correctly identified rows, missing values, and target/label variables.

## 5. Areas for Improvement

- **Conditions and Loops — `range()` stop boundary (Q7):** Remember that Python's `range(start, stop)` **excludes** the `stop` value, so `range(1, 5)` loops over `1, 2, 3, 4` (4 iterations, not 5). Practice quick loop-count traces before moving to Week 2 dataset iteration.

## 6. Week 1 Practice Exercise Verification

`assessment/python_exercises.py` (Days 3–4 optional guidance) executed cleanly with **8/8 automated self-checks passed** (variables/data types demo + 5 conditional/loop exercises). Genuine output screenshots are saved in `screenshots/`.

## 7. Next Week's Focus (Week 2 — Preview Only)

Week 2 mandatory task (handbook p. 63): **Submit a cleaned dataset with a short README** (lists, dictionaries, tuples, functions, reading CSVs, and handling missing/duplicate/inconsistent values).
