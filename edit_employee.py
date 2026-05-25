# Section 4 — Functions | Section 6 — OOP (setters)
# Allows editing any field of an existing employee.

from models.employee import Employee
from utils.validators import (
    validate_positive_float,
    validate_non_empty,
    validate_effort,
    validate_hours,
    validate_id,
)


def _prompt(msg: str) -> str:
    return input(f"  {msg}: ").strip()


def _find(employees: list[Employee], emp_id: int) -> Employee | None:
    for emp in employees:
        if emp.emp_id == emp_id:
            return emp
    return None


def edit_employee(employees: list[Employee]) -> bool:
    print("\n  #*# Edit Employee #*#")

    if not employees:
        print("  ###  No employees on record!!.")
        return False

    try:
        emp_id = validate_id(_prompt("Employee ID to edit"), "ID")
        emp = _find(employees, emp_id)

        
        if emp is None:
            print(f"  ✖  No employee with ID {emp_id}.")
            return False

        print(f"\n  Editing: {emp}")
        print("  (Press Enter to keep current value)\n")

       
        fields = [
            ("Name",         emp.name),
            ("Department",   emp.department),
            ("Role",         emp.role),
            ("Hourly rate",  emp.hourly_rate),
            ("Hours worked", emp.hours_worked),
            ("Effort level", emp.effort),
        ]


        for label, current in fields:
            raw = _prompt(f"{label} [{current}]")
            if not raw:
                continue   # keep current value

            # Section 2 — Conditions: route to the right validator & setter
            if label == "Name":
                emp.name = validate_non_empty(raw, "Name")
            elif label == "Department":
                emp.department = validate_non_empty(raw, "Department")
            elif label == "Role":
                emp.role = validate_non_empty(raw, "Role")
            elif label == "Hourly rate":
                emp.hourly_rate = validate_positive_float(raw, "Hourly rate")
            elif label == "Hours worked":
                emp.hours_worked = validate_hours(raw)
            elif label == "Effort level":
                emp.effort = validate_effort(raw)

        print(f"\n  ✔  Updated: {emp}")
        return True

    except (ValueError, TypeError) as exc:
        print(f"\n  ✖  {exc}")
        return False
