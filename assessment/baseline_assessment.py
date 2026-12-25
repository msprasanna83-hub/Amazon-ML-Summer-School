"""
Interactive Baseline Assessment — Domain 1: AI & Data Intelligence
Challenge #62: ML Summer School 2026 (Amazon)

Evaluates Python programming, variables & data types, conditionals & loops,
logical thinking, and basic data literacy. Saves genuine results to results/.
No answers are pre-filled or fabricated.
"""

from datetime import datetime
import json
from pathlib import Path

QUESTIONS = [
    # Section A: Python Programming Basics
    {
        "id": "Q1",
        "section": "Python Programming Basics",
        "question": "Which function is used in Python to display text output on the screen?",
        "options": {"A": "echo()", "B": "print()", "C": "display()", "D": "console.log()"},
        "answer": "B",
        "explanation": "print() is Python's built-in function for standard output.",
    },
    {
        "id": "Q2",
        "section": "Python Programming Basics",
        "question": "What will `print(10 // 3)` output in Python?",
        "options": {"A": "3.33", "B": "3", "C": "1", "D": "4"},
        "answer": "B",
        "explanation": "The // operator performs floor (integer) division.",
    },
    {
        "id": "Q3",
        "section": "Python Programming Basics",
        "question": "How do you start a single-line comment in Python?",
        "options": {"A": "// comment", "B": "/* comment */", "C": "# comment", "D": "-- comment"},
        "answer": "C",
        "explanation": "Python uses the # symbol for single-line comments.",
    },
    # Section B: Variables and Data Types
    {
        "id": "Q4",
        "section": "Variables and Data Types",
        "question": "What is the output of `type(3.14)` in Python?",
        "options": {"A": "<class 'int'>", "B": "<class 'float'>", "C": "<class 'str'>", "D": "<class 'double'>"},
        "answer": "B",
        "explanation": "Decimal numbers are stored as float objects in Python.",
    },
    {
        "id": "Q5",
        "section": "Variables and Data Types",
        "question": "What data type does `input()` return in Python 3, even if the user types `25`?",
        "options": {"A": "int", "B": "float", "C": "str", "D": "bool"},
        "answer": "C",
        "explanation": "input() always returns a string (str); cast with int() or float() for math.",
    },
    {
        "id": "Q6",
        "section": "Variables and Data Types",
        "question": "Which of the following is a valid Python variable name?",
        "options": {"A": "2score", "B": "student-name", "C": "total_marks", "D": "class"},
        "answer": "C",
        "explanation": "Variable names cannot start with digits, contain hyphens, or be reserved keywords.",
    },
    # Section C: Conditions and Loops
    {
        "id": "Q7",
        "section": "Conditions and Loops",
        "question": "How many times does `for i in range(1, 5): print('AI')` print 'AI'?",
        "options": {"A": "3", "B": "4", "C": "5", "D": "6"},
        "answer": "B",
        "explanation": "range(1, 5) yields 1, 2, 3, 4 (stop value 5 is excluded).",
    },
    {
        "id": "Q8",
        "section": "Conditions and Loops",
        "question": "For x = 12, what does `if x%2==0 and x>10: print('A') elif x>10: print('B') else: print('C')` print?",
        "options": {"A": "A", "B": "B", "C": "C", "D": "A and B"},
        "answer": "A",
        "explanation": "Both x % 2 == 0 and x > 10 are True, so only the first branch executes.",
    },
    {
        "id": "Q9",
        "section": "Conditions and Loops",
        "question": "What is the purpose of the `break` statement inside a loop?",
        "options": {
            "A": "Skip the current iteration",
            "B": "Exit the loop immediately",
            "C": "Pause the program",
            "D": "Restart the loop",
        },
        "answer": "B",
        "explanation": "break immediately terminates the enclosing loop.",
    },
    # Section D: Logical Thinking
    {
        "id": "Q10",
        "section": "Logical Thinking",
        "question": "What comes next in the sequence: 2, 6, 12, 20, 30, ?",
        "options": {"A": "40", "B": "42", "C": "44", "D": "46"},
        "answer": "B",
        "explanation": "Differences increase by 2 (+4, +6, +8, +10, +12 -> 42); also n*(n+1) for n=6.",
    },
    {
        "id": "Q11",
        "section": "Logical Thinking",
        "question": "To find the maximum value in a non-empty list using a loop, what should `largest` be initialized to?",
        "options": {"A": "0 always", "B": "nums[0]", "C": "len(nums)", "D": "nums[-1] + 1"},
        "answer": "B",
        "explanation": "Initializing to nums[0] works correctly even when all numbers are negative.",
    },
    {
        "id": "Q12",
        "section": "Logical Thinking",
        "question": "What is `total` after: `total=0; for i in range(1,6): if i%2==1: total+=i`?",
        "options": {"A": "6", "B": "9", "C": "15", "D": "12"},
        "answer": "B",
        "explanation": "Odd numbers in 1..5 are 1, 3, 5; their sum is 9.",
    },
    # Section E: Basic Data Literacy & Datasets
    {
        "id": "Q13",
        "section": "Basic Data Literacy & Datasets",
        "question": "In a CSV dataset of student records, what does each row typically represent?",
        "options": {
            "A": "One feature across all students",
            "B": "One individual record/observation",
            "C": "The file version",
            "D": "Column averages",
        },
        "answer": "B",
        "explanation": "In tidy tabular data, rows are observations/records and columns are features.",
    },
    {
        "id": "Q14",
        "section": "Basic Data Literacy & Datasets",
        "question": "Finding 8 blank cells in a `delivery_time` column of 100 rows is an example of:",
        "options": {"A": "Overfitting", "B": "Missing values", "C": "Feature scaling", "D": "Class imbalance"},
        "answer": "B",
        "explanation": "Blank or null entries in a column are missing values.",
    },
    {
        "id": "Q15",
        "section": "Basic Data Literacy & Datasets",
        "question": "When predicting exam `pass_fail` from study hours and attendance, `pass_fail` is the:",
        "options": {"A": "Input feature", "B": "Target / label variable", "C": "Hyperparameter", "D": "Duplicate row"},
        "answer": "B",
        "explanation": "The value a model tries to predict is the target (or label) variable.",
    },
]


def interpret_level(score: int, total: int) -> str:
    pct = (score / total) * 100 if total else 0
    if pct >= 85:
        return "Strong baseline readiness"
    if pct >= 60:
        return "Moderate baseline readiness"
    if pct >= 33:
        return "Developing baseline"
    return "Beginner baseline"


def run_assessment() -> None:
    print("=" * 68)
    print("  DOMAIN 1 BASELINE ASSESSMENT — Amazon ML Summer School 2026 (#62)")
    print("  15 Questions | 1 Mark Each | Answers: A / B / C / D")
    print("=" * 68)

    student_name = input("\nEnter your name (for result record): ").strip() or "Unknown"
    responses = []
    section_scores: dict[str, list[int]] = {}

    for q in QUESTIONS:
        print(f"\n[{q['id']}] ({q['section']})\n{q['question']}")
        for key, text in q["options"].items():
            print(f"  {key}) {text}")
        while True:
            ans = input("Your answer (A/B/C/D): ").strip().upper()
            if ans in {"A", "B", "C", "D"}:
                break
            print("Please enter A, B, C, or D.")
        correct = ans == q["answer"]
        sec = section_scores.setdefault(q["section"], [0, 0])
        sec[1] += 1
        if correct:
            sec[0] += 1
        responses.append({
            "id": q["id"],
            "section": q["section"],
            "user_answer": ans,
            "correct_answer": q["answer"],
            "is_correct": correct,
            "explanation": q["explanation"],
        })

    total_score = sum(v[0] for v in section_scores.values())
    total_max = sum(v[1] for v in section_scores.values())
    pct = round((total_score / total_max) * 100, 1)
    level = interpret_level(total_score, total_max)

    strengths = [s for s, (sc, mx) in section_scores.items() if sc / mx >= 0.67]
    improvements = [s for s, (sc, mx) in section_scores.items() if sc / mx < 0.67]

    results_dir = Path(__file__).resolve().parent.parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "challenge": "#62 – ML Summer School 2026 (Amazon)",
        "domain": "Domain 1 – AI & Data Intelligence",
        "student_name": student_name,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "total_score": total_score,
        "max_score": total_max,
        "percentage": pct,
        "readiness_level": level,
        "section_scores": {s: {"score": sc, "max": mx} for s, (sc, mx) in section_scores.items()},
        "strengths": strengths,
        "areas_for_improvement": improvements,
        "responses": responses,
    }
    json_path = results_dir / "baseline_result.json"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("\n" + "=" * 68)
    print(f"  RESULT: {total_score}/{total_max} ({pct}%) — {level}")
    print("=" * 68)
    for s, (sc, mx) in section_scores.items():
        print(f"  - {s}: {sc}/{mx}")
    print(f"\nSaved genuine result to: {json_path}")


if __name__ == "__main__":
    run_assessment()
