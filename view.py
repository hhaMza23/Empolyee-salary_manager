
from models.employee import Employee
from calculations import (
    calculate_gross_pay,
    calculate_effort_bonus,
    estimate_weekly_hours,
    estimate_daily_hours,
    pay_summary,
    highest_earner,
    lowest_earner,
)

SEP = "─" * 68


def _sep():  print(SEP)


def view_all(employees: list[Employee]) -> None:
    print(f"\n  ── All Employees ({len(employees)}) ──────────────────────────────")
    if not employees:
        print("  (no records)")
        return

    _sep()
    header = f"{'ID':<5} {'Name':<20} {'Dept':<14} {'Hours':>7} {'Rate':>8} {'Effort':>8} {'Gross Pay':>10}"
    print(f"  {header}")
    _sep()

    # Section 3 — Loops: iterate and format each row
    for emp in sorted(employees, key=lambda e: e.emp_id):
        row = (
            f"{emp.emp_id:<5} {emp.name:<20} {emp.department:<14} "
            f"{emp.hours_worked:>7.1f} ${emp.hourly_rate:>7.2f} "
            f"{emp.effort:>8} ${calculate_gross_pay(emp):>9,.2f}"
        )
        print(f"  {row}")
    _sep()


def view_pay_slip(employees: list[Employee], emp_id: int) -> None:
    # Section 2 — Conditions: find or report missing
    target = next((e for e in employees if e.emp_id == emp_id), None)
    if target is None:
        print(f"  ✖  No employee with ID {emp_id}.")
        return

    gross         = calculate_gross_pay(target)
    effort_bonus  = calculate_effort_bonus(target)
    weekly_hrs    = estimate_weekly_hours(target)
    daily_hrs     = estimate_daily_hours(target)
    multiplier    = target.effort_multiplier()

    print(f"\n  ── Pay Slip ──────────────────────────────────────")
    _sep()
    _row("Employee ID",       target.emp_id)
    _row("Name",              target.name)
    _row("Department",        target.department)
    _row("Role",              target.role)
    _sep()
    _row("Hours worked",      f"{target.hours_worked:.2f} h/month")
    _row("Est. weekly hours", f"{weekly_hrs:.2f} h/week")
    _row("Est. daily hours",  f"{daily_hrs:.2f} h/day")
    _sep()
    _row("Hourly rate",       f"${target.hourly_rate:,.2f}")
    _row("Effort level",      target.effort.capitalize())
    _row("Effort multiplier", f"×{multiplier:.2f}")
    _row("Base pay",          f"${target.hourly_rate * target.hours_worked:,.2f}")
    _row("Effort bonus",      f"${effort_bonus:,.2f}")
    _sep()
    _row("AMOUNT PAID",       f"${gross:,.2f}  ◀")
    _sep()


def view_summary(employees: list[Employee]) -> None:
    print(f"\n  ── Payroll Summary ───────────────────────────────")
    stats = pay_summary(employees)
    if stats["count"] == 0:
        print("  No employees on record.")
        return
    _sep()
    _row("Total employees",  stats["count"])
    _row("Total payroll",    f"${stats['total']:,.2f}")
    _row("Average pay",      f"${stats['average']:,.2f}")
    _row("Highest pay",      f"${stats['highest']:,.2f}")
    _row("Lowest pay",       f"${stats['lowest']:,.2f}")
    top = highest_earner(employees)
    bot = lowest_earner(employees)
    if top: _row("Top earner",   f"{top.name}  (${top.gross_pay():,.2f})")
    if bot: _row("Lowest earner",f"{bot.name}  (${bot.gross_pay():,.2f})")
    _sep()


def _row(label: str, value) -> None:
    print(f"  {label:<24} {value}")
