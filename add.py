
from models.employee import Employee
from utils.validators import (
    validate_id,
    validate_positive_float,
    validate_non_empty,
    validate_effort,
    validate_hours,
)


def _prompt(msg: str) -> str:
    return input(f"  {msg}: ").strip()


def add_employee(employees: list[Employee]) -> Employee | None:
    print("\n  #*# Add New Employee #*#")

    try:
        emp_id = validate_id(_prompt("Employee ID"), "ID")

    
        if any(e.emp_id == emp_id for e in employees):
            print(f"  ✖  ID {emp_id} already exists.")
            return None

        name       = validate_non_empty(_prompt("Full name"), "Name")
        department = validate_non_empty(_prompt("Department"), "Department")
        role       = validate_non_empty(_prompt("Role / Job title"), "Role")
        hourly_rate = validate_positive_float(_prompt("Hourly rate ($)"), "Hourly rate")
        hours       = validate_hours(_prompt("Hours worked this month"))

        print("  Effort levels: low | medium | high | expert")
        effort = validate_effort(_prompt("Effort level"))

        emp = Employee(
            emp_id=emp_id,
            name=name,
            department=department,
            role=role,
            hourly_rate=hourly_rate,
            hours_worked=hours,
            effort=effort,
        )
        employees.append(emp)
        print(f"\n  ✔  Added: {emp}")
        return emp

    except (ValueError, TypeError) as exc:
        print(f"\n  ✖  {exc}")
        return None
