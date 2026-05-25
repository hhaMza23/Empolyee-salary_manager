from models.employee import Employee
from calculations import calculate_gross_pay


def filter_by_department(employees: list[Employee], dept: str) -> list[Employee]:
    keyword = dept.strip().lower()
  
    return [e for e in employees if keyword in e.department.lower()]


def filter_by_effort(employees: list[Employee], effort: str) -> list[Employee]:
    level = effort.strip().lower()
    return [e for e in employees if e.effort == level]


def search_by_name(employees: list[Employee], keyword: str) -> list[Employee]:
    kw = keyword.strip().lower()
    return [e for e in employees if kw in e.name.lower()]


def filter_by_min_pay(employees: list[Employee], minimum: float) -> list[Employee]:
    # Section 2 — Operators: numeric comparison
    return [e for e in employees if calculate_gross_pay(e) >= minimum]


def sort_by_pay(employees: list[Employee], descending: bool = True) -> list[Employee]:
    return sorted(employees, key=lambda e: e.gross_pay(), reverse=descending)


def sort_by_hours(employees: list[Employee], descending: bool = True) -> list[Employee]:
    return sorted(employees, key=lambda e: e.hours_worked, reverse=descending)


# Interactive filter menu used from main.py
def run_filter_menu(employees: list[Employee]) -> list[Employee]:
    from view import view_all

    print("\n  ── Filter / Search __##__")
    print("  [1] By department name")
    print("  [2] By effort level")
    print("  [3] By employee name")
    print("  [4] By minimum gross pay")
    print("  [5] Sort by pay (high → low)")
    print("  [6] Sort by hours (high → low)")

    choice = input("  Choice: ").strip()

    if choice == "1":
        dept = input("  Department keyword: ").strip()
        result = filter_by_department(employees, dept)
    elif choice == "2":
        print("  Levels: low | medium | high | expert")
        effort = input("  Effort level: ").strip()
        result = filter_by_effort(employees, effort)
    elif choice == "3":
        kw = input("  Name keyword: ").strip()
        result = search_by_name(employees, kw)
    elif choice == "4":
        try:
            minimum = float(input("  Minimum pay ($): ").strip())
            result = filter_by_min_pay(employees, minimum)
        except ValueError:
            print("  ✖  Invalid number.")
            return employees
    elif choice == "5":
        result = sort_by_pay(employees)
    elif choice == "6":
        result = sort_by_hours(employees)
    else:
        print("  ✖  Invalid choice.")
        return employees

    print(f"\n  ── Results: {len(result)} found ───#>")
    view_all(result)
    return result
