
# Employee holds identity, working hours, effort level, and pay result


class Employee:
    MINIMUM_HOURLY_RATE = 2.00  # absolute floor per hour

    # Effort multipliers: how much each level scales the hourly rate
    EFFORT_MULTIPLIERS = {
        "low":    0.8,
        "medium": 1.0,
        "high":   1.3,
        "expert": 1.6,
    }

    def __init__(
        self,
        emp_id: int,
        name: str,
        department: str,
        role: str,
        hourly_rate: float,
        hours_worked: float,
        effort: str = "medium",
    ):
        # Section 1 — Foundations: typed instance attributes
        self._emp_id = int(emp_id)
        self._name = str(name).strip().title()
        self._department = str(department).strip().title()
        self._role = str(role).strip().title()
        self._hourly_rate = self._check_rate(float(hourly_rate))
        self._hours_worked = self._check_hours(float(hours_worked))
        self._effort = self._check_effort(str(effort).strip().lower())

    # ── properties ────────────────────────────────────────────────────
    @property
    def emp_id(self):       return self._emp_id
    @property
    def name(self):         return self._name
    @property
    def department(self):   return self._department
    @property
    def role(self):         return self._role
    @property
    def hourly_rate(self):  return self._hourly_rate
    @property
    def hours_worked(self): return self._hours_worked
    @property
    def effort(self):       return self._effort

    # ── setters with validation ────────────────────────────────────────
    @hourly_rate.setter
    def hourly_rate(self, v): self._hourly_rate = self._check_rate(float(v))

    @hours_worked.setter
    def hours_worked(self, v): self._hours_worked = self._check_hours(float(v))

    @effort.setter
    def effort(self, v): self._effort = self._check_effort(str(v).strip().lower())

    @name.setter
    def name(self, v): self._name = str(v).strip().title()

    @department.setter
    def department(self, v): self._department = str(v).strip().title()

    @role.setter
    def role(self, v): self._role = str(v).strip().title()

    # ── Section 2 — Operators & conditions: validators ─────────────────
    def _check_rate(self, v: float) -> float:
        if v < self.MINIMUM_HOURLY_RATE:
            raise ValueError(
                f"Hourly rate ${v:.2f} is below minimum ${self.MINIMUM_HOURLY_RATE:.2f}."
            )
        return round(v, 2)

    def _check_hours(self, v: float) -> float:
        if v < 0:
            raise ValueError("Hours worked cannot be negative.")
        if v > 744:   # 31 days × 24 h — hard ceiling
            raise ValueError("Hours worked cannot exceed 744 (one month).")
        return round(v, 2)

    def _check_effort(self, v: str) -> str:
        if v not in self.EFFORT_MULTIPLIERS:
            allowed = ", ".join(self.EFFORT_MULTIPLIERS)
            raise ValueError(f"Effort must be one of: {allowed}. Got '{v}'.")
        return v

    # ── Section 4 — Functions: pay calculation ─────────────────────────
    def gross_pay(self) -> float:
        multiplier = self.EFFORT_MULTIPLIERS[self._effort]
        return round(self._hourly_rate * self._hours_worked * multiplier, 2)

    def effort_multiplier(self) -> float:
        return self.EFFORT_MULTIPLIERS[self._effort]

    # ── Section 6 — dunder methods ─────────────────────────────────────
    def __str__(self) -> str:
        return (
            f"[{self._emp_id}] {self._name} | {self._role} @ {self._department} | "
            f"{self._hours_worked}h × ${self._hourly_rate}/h ({self._effort}) "
            f"= ${self.gross_pay():,.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"Employee(emp_id={self._emp_id}, name={self._name!r}, "
            f"department={self._department!r}, role={self._role!r}, "
            f"hourly_rate={self._hourly_rate}, hours_worked={self._hours_worked}, "
            f"effort={self._effort!r})"
        )

    def __eq__(self, other):
        return isinstance(other, Employee) and self._emp_id == other._emp_id

    def __lt__(self, other):
        return isinstance(other, Employee) and self.gross_pay() < other.gross_pay()

    # ── Serialisation helpers (used by file_handling.py) ──────────────
    def to_record(self) -> str:
        # Flat pipe-delimited line — no JSON, no binary
        return (
            f"{self._emp_id}|{self._name}|{self._department}|{self._role}|"
            f"{self._hourly_rate}|{self._hours_worked}|{self._effort}"
        )

    @classmethod
    def from_record(cls, line: str) -> "Employee":
        parts = line.strip().split("|")
        if len(parts) != 7:
            raise ValueError(f"Corrupt record (expected 7 fields): {line!r}")
        emp_id, name, dept, role, rate, hours, effort = parts
        return cls(
            emp_id=int(emp_id),
            name=name,
            department=dept,
            role=role,
            hourly_rate=float(rate),
            hours_worked=float(hours),
            effort=effort,
        )
