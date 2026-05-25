# Employee Salary Manager

Calculate employee pay based on **hourly rate × hours worked × effort multiplier**,
save results to a plain `.txt` file, and display a clear pay slip per employee.

---

## Project Structure

```
esm/
│
├── main.py            # Entry point — menu loop (all 6 sections)
├── add.py             # Add employee
├── delete.py          # Remove employee
├── edit_employee.py   # Edit any field of an employee
├── view.py            # Display table, pay slip, summary
├── filter.py          # Filter/search the roster
├── calculations.py    # Salary math (gross pay, effort bonus, stats)
├── file_handling.py   # Plain-text .txt read/write (no JSON)
├── __init__.py
│
├── models/
│   ├── employee.py    # Employee class (Section 6 — OOP)
│   └── __init__.py
│
├── utils/
│   ├── validators.py  # Input validation helpers
│   └── __init__.py
│
└── data/
    └── employees.txt  # Auto-created on first save (pipe-delimited)
```

---

## Sections Covered

| Section | Where |
|---------|-------|
| 1 — Foundations | Input prompts, typed variables across all files |
| 2 — Operators & Conditions | Validators, guards, if/elif chains |
| 3 — Collections & Loops | List roster, list comprehensions, menu table |
| 4 — Functions | Every module is a focused set of functions |
| 5 — Files & Error Handling | `file_handling.py`, try/except everywhere |
| 6 — OOP | `Employee` class with properties, setters, dunders |

---

## Salary Formula

```
Gross Pay = hourly_rate × hours_worked × effort_multiplier
```

| Effort Level | Multiplier |
|---|---|
| low    | ×0.80 |
| medium | ×1.00 |
| high   | ×1.30 |
| expert | ×1.60 |

---

## Data File

Records are stored as plain pipe-delimited text — no JSON, no binary:

```
1|Alice Johnson|Engineering|Senior Engineer|45.0|160.0|high
2|Bob Smith|Marketing|Marketing Lead|30.0|140.0|medium
```

---

## How to Run

```bash
cd esm
python main.py
```

No third-party packages required.
