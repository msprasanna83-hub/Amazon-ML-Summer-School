"""
Week 1 Python Practice & Verification Exercises
Domain 1: AI & Data Intelligence | Challenge #62: ML Summer School 2026 (Amazon)

Covers Optional Daily Guidance (Days 3–4):
- Variables, data types, and formatted input/output
- Five conditional and loop exercises with automated self-checks
"""


def demo_variables_and_types() -> None:
    print("=== Variables & Data Types Demo ===")
    challenge_id: int = 62
    target_accuracy: float = 0.85
    challenge_name: str = "ML Summer School 2026"
    week1_active: bool = True

    for label, value in [
        ("challenge_id", challenge_id),
        ("target_accuracy", target_accuracy),
        ("challenge_name", challenge_name),
        ("week1_active", week1_active),
    ]:
        print(f"  {label:16s} = {value!r:26s} | type = {type(value).__name__}")


def ex1_even_or_odd(n: int) -> str:
    """Exercise 1: Classify an integer as Even or Odd."""
    return "Even" if n % 2 == 0 else "Odd"


def ex2_grade_classifier(marks: int) -> str:
    """Exercise 2: Map 0–100 marks to a letter grade."""
    if marks < 0 or marks > 100:
        return "Invalid"
    if marks >= 90:
        return "A"
    if marks >= 75:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 50:
        return "D"
    return "F"


def ex3_sum_even_numbers(limit: int) -> int:
    """Exercise 3: Sum all even integers from 1 to limit (inclusive)."""
    total = 0
    for i in range(1, limit + 1):
        if i % 2 == 0:
            total += i
    return total


def ex4_count_vowels(text: str) -> int:
    """Exercise 4: Count vowels in a string using a loop."""
    vowels = set("aeiouAEIOU")
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


def ex5_find_min_max_mean(values: list[float]) -> tuple[float, float, float]:
    """Exercise 5: Basic dataset summary (min, max, mean) using a loop."""
    if not values:
        raise ValueError("Input list must not be empty")
    minimum = values[0]
    maximum = values[0]
    total = 0.0
    for v in values:
        if v < minimum:
            minimum = v
        if v > maximum:
            maximum = v
        total += v
    return minimum, maximum, round(total / len(values), 2)


def run_checks() -> None:
    demo_variables_and_types()
    print("\n=== Five Conditional & Loop Exercises (Self-Checks) ===")

    checks = [
        ("Ex1 Even/Odd (14)", ex1_even_or_odd(14), "Even"),
        ("Ex1 Even/Odd (7)", ex1_even_or_odd(7), "Odd"),
        ("Ex2 Grade (92)", ex2_grade_classifier(92), "A"),
        ("Ex2 Grade (68)", ex2_grade_classifier(68), "C"),
        ("Ex2 Grade (41)", ex2_grade_classifier(41), "F"),
        ("Ex3 Sum of Evens 1..10", ex3_sum_even_numbers(10), 30),
        ("Ex4 Vowel Count ('Amazon ML')", ex4_count_vowels("Amazon ML"), 3),
        ("Ex5 Summary [12, 5, 19, 8]", ex5_find_min_max_mean([12, 5, 19, 8]), (5, 19, 11.0)),
    ]

    passed = 0
    for name, actual, expected in checks:
        ok = actual == expected
        if ok:
            passed += 1
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] {name:30s} -> output={actual!r} (expected={expected!r})")

    print(f"\nSummary: {passed}/{len(checks)} exercise checks passed.")


if __name__ == "__main__":
    run_checks()
