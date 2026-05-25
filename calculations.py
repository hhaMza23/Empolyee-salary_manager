from models.employee import Employee


def calculate_gross_pay(employee: Employee) -> float:
    return employee.gross_pay()


def calculate_effort_bonus(employee: Employee) -> float:
    base = round(employee.hourly_rate * employee.hours_worked, 2)
    return round(employee.gross_pay() - base, 2)


def estimate_weekly_hours(employee: Employee) -> float:
    return round(employee.hours_worked / 4.33, 2)


def estimate_daily_hours(employee: Employee) -> float:
    return round(employee.hours_worked / 22, 2)


def total_payroll(employees: list[Employee]) -> float:
    return round(sum(e.gross_pay() for e in employees), 2)


def average_pay(employees: list[Employee]) -> float:
    if not employees:
        return 0.0
    return round(total_payroll(employees) / len(employees), 2)


def highest_earner(employees: list[Employee]) -> Employee | None:
    return max(employees, default=None)   


def lowest_earner(employees: list[Employee]) -> Employee | None:
    return min(employees, default=None)


def pay_summary(employees: list[Employee]) -> dict:
   
    if not employees:
        return {
            "count": 0,
            "total": 0.0,
            "average": 0.0,
            "highest": 0.0,
            "lowest": 0.0,
        }
    pays = [e.gross_pay() for e in employees]
    return {
        "count":   len(pays),
        "total":   round(sum(pays), 2),
        "average": round(sum(pays) / len(pays), 2),
        "highest": max(pays),
        "lowest":  min(pays),
    }
