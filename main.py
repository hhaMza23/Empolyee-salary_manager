
import sys


from models.employee import Employee


from add          import add_employee
from delete       import delete_employee
from edit_employee import edit_employee
from view         import view_all, view_pay_slip, view_summary
from filter       import run_filter_menu
from calculations import pay_summary


import file_handling


# ── Section 4: helper ─────────────────────────────────────────────────

def _prompt(msg: str) -> str:
    return input(f"  {msg}: ").strip()


def _ask_pay_slip(employees: list[Employee]) -> None:
    try:
        emp_id = int(_prompt("Employee ID"))
        view_pay_slip(employees, emp_id)
    except ValueError:
        print("  ✖  Please enter a valid numeric ID.")


# ── Section 3 — Collections: menu table ──────────────────────────────

MENU: list[tuple[str, str]] = [
    ("1",  "Add employee"),
    ("2",  "Delete employee"),
    ("3",  "Edit employee"),
    ("4",  "View all employees"),
    ("5",  "View pay slip (amount paid)"),
    ("6",  "Payroll summary"),
    ("7",  "Search"),
    ("8",  "Save data"),
    ("0",  "Exit"),
]


def _show_menu() -> None:
    print("\n" + "═" * 44)
    print("     EMPLOYEE SALARY MANAGER")
    print("═" * 44)
    # Section 3 — Loops: print each menu item
    for key, label in MENU:
        print(f"  [{key:>2}]  {label}")
    print("═" * 44)


# ── Section 4: main loop ──────────────────────────────────────────────

def main() -> None:
    print("\n  Starting Employee Salary Manager…")

 
    try:
        employees: list[Employee] = file_handling.load_all()
    except (OSError, ValueError) as exc:
        print(f"  ✖  Could not load data: {exc}\n  Starting with empty roster.")
        employees = []

    # Section 2 — Conditions: info message when roster is empty
    if not employees:
        print("  ℹ  No employees loaded. Use option [1] to add some.")

    # Section 3 — Loops: keep running until user exits
    while True:
        _show_menu()
        choice = _prompt("Your choice")

     
        if choice == "1":
            add_employee(employees)

        elif choice == "2":
            if delete_employee(employees):
                pass   
        elif choice == "3":
            edit_employee(employees)

        elif choice == "4":
            view_all(employees)

        elif choice == "5":
            _ask_pay_slip(employees)

        elif choice == "6":
            view_summary(employees)

        elif choice == "7":
            run_filter_menu(employees)

        elif choice == "8":
            
            try:
                file_handling.save_all(employees)
            except (PermissionError, OSError) as exc:
                print(f"    Save failed: {exc}")

        elif choice == "0":
            
            answer = _prompt("Save before exiting? (y/n)").lower()
            if answer == "y":
                try:
                    file_handling.save_all(employees)
                except (PermissionError, OSError) as exc:
                    print(f"    Save failed: {exc}")
            print("\n  Goodbye!\n")
            sys.exit(0)

        else:
            print("   Invalid option. Please choose from the menu.")



if __name__ == "__main__":
    main()
