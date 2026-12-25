# Baseline Assessment — Amazon ML Summer School 2026 (Challenge #62)

**Domain:** Domain 1 – AI & Data Intelligence  
**Instructions:** Choose **one** option (A, B, C, or D) for each question. Do not look up answers—this is a baseline check to identify your genuine starting level. You can also run this interactively using:

```bash
python assessment/baseline_assessment.py
```

---

## Section A: Python Programming Basics (3 Marks)

**Q1.** Which function is used in Python to display text output on the screen?  
- A) `echo()`  
- B) `print()`  
- C) `display()`  
- D) `console.log()`  

**Q2.** What will the following code output?
```python
print(10 // 3)
```
- A) `3.33`  
- B) `3`  
- C) `1`  
- D) `4`  

**Q3.** In Python, how do you start a single-line comment?  
- A) `// comment`  
- B) `/* comment */`  
- C) `# comment`  
- D) `-- comment`  

---

## Section B: Variables and Data Types (3 Marks)

**Q4.** What is the output of `type(3.14)` in Python?  
- A) `<class 'int'>`  
- B) `<class 'float'>`  
- C) `<class 'str'>`  
- D) `<class 'double'>`  

**Q5.** What does the `input()` function return in Python 3, even if the user types `25`?  
- A) `int`  
- B) `float`  
- C) `str`  
- D) `bool`  

**Q6.** Which of the following is a valid Python variable name?  
- A) `2score`  
- B) `student-name`  
- C) `total_marks`  
- D) `class`  

---

## Section C: Conditions and Loops (3 Marks)

**Q7.** How many times will `"AI"` be printed by the following code?
```python
for i in range(1, 5):
    print("AI")
```
- A) 3  
- B) 4  
- C) 5  
- D) 6  

**Q8.** What will be printed?
```python
x = 12
if x % 2 == 0 and x > 10:
    print("A")
elif x > 10:
    print("B")
else:
    print("C")
```
- A) `A`  
- B) `B`  
- C) `C`  
- D) `A` and `B`  

**Q9.** What is the purpose of the `break` statement inside a loop?  
- A) Skip the current iteration and continue to the next  
- B) Exit the loop immediately  
- C) Pause the program for 1 second  
- D) Restart the loop from the beginning  

---

## Section D: Logical Thinking (3 Marks)

**Q10.** What comes next in the sequence: `2, 6, 12, 20, 30, ?`  
- A) 40  
- B) 42  
- C) 44  
- D) 46  

**Q11.** You have a list `nums = [4, 9, 2, 7, 5]`. To find the largest number using a loop without `max()`, what should `largest` be initialized to before iterating?  
- A) `0` always (works even for all-negative lists)  
- B) `nums[0]` (the first element of the list)  
- C) `len(nums)`  
- D) `nums[-1] + 1`  

**Q12.** What is the output of this code trace?
```python
total = 0
for i in range(1, 6):
    if i % 2 == 1:
        total += i
print(total)
```
- A) 6  
- B) 9  
- C) 15  
- D) 12  

---

## Section E: Basic Data Literacy & Understanding Datasets (3 Marks)

**Q13.** In a tabular dataset (like a CSV spreadsheet of student records), what does each **row** typically represent?  
- A) A single feature/attribute across all students  
- B) One individual observation/record (e.g., one student)  
- C) The file format version  
- D) The summary average of a column  

**Q14.** You inspect a dataset of 100 customer orders and find 8 blank entries in the `delivery_time` column. What is this issue called?  
- A) Overfitting  
- B) Missing values  
- C) Feature scaling  
- D) Class imbalance  

**Q15.** In a dataset predicting exam `pass_fail` (`Yes`/`No`) from `study_hours`, `attendance`, and `sleep_hours`, what is `pass_fail` called?  
- A) Input feature  
- B) Target / label variable  
- C) Hyperparameter  
- D) Duplicate row  

---

## Short Answer Sheet (Optional — Fill if answering manually)

```text
Q1: ___   Q2: ___   Q3: ___
Q4: ___   Q5: ___   Q6: ___
Q7: ___   Q8: ___   Q9: ___
Q10: ___  Q11: ___  Q12: ___
Q13: ___  Q14: ___  Q15: ___
```
