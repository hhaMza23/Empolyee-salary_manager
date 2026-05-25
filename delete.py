
from models.employee import Employee
from utils.validators import validate_id


def _prompt(msg: str) -> str:
    return input(f"  {msg}: ").strip()


def delete_employee(employees: list[Employee]) -> bool:
    print("\n  #*# Delete Employee #*#")

    if not employees:
        print(" ### No employees on record!!!")
        return False

    try:
        emp_id = validate_id(_prompt("Employee ID to delete"), "ID")

        target = None
        for emp in employees:
            if emp.emp_id == emp_id:
                target = emp
                break
        if target is None:
            print(f"  ✖  No employee with ID {emp_id}.")
            return False

        print(f"\n  Found: {target}")
        confirm = _prompt("Confirm delete? (y/n)").lower()
        if confirm == "y":
            employees.remove(target)
            print(f"  ✔  Employee '{target.name}' removed.")
            return True
        else:
            print("  ─  Delete cancelled.")
            return False

    except ValueError as exc:
        print(f"\n  ✖  {exc}")
        return False
