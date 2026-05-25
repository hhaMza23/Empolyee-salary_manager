

from models.employee import Employee


def validate_id(raw: str, label: str = "ID") -> int:
    try:
        v = int(raw)
    except (ValueError, TypeError):
        raise ValueError(f"{label} must be a whole number. Got: '{raw}'")
    if v <= 0:
        raise ValueError(f"{label} must be positive. Got: {v}")
    return v


def validate_positive_float(raw: str, label: str = "Value") -> float:
    try:
        v = float(raw)
    except (ValueError, TypeError):
        raise ValueError(f"{label} must be a number. Got: '{raw}'")
    if v <= 0:
        raise ValueError(f"{label} must be greater than zero. Got: {v}")
    return round(v, 2)


def validate_non_empty(raw: str, label: str = "Field") -> str:
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError(f"{label} cannot be empty.")
    return raw.strip()


def validate_effort(raw: str) -> str:
    v = raw.strip().lower()
    allowed = list(Employee.EFFORT_MULTIPLIERS.keys())
    if v not in allowed:
        raise ValueError(f"Effort must be one of: {', '.join(allowed)}. Got: '{raw}'")
    return v


def validate_hours(raw: str) -> float:
    try:
        v = float(raw)
    except (ValueError, TypeError):
        raise ValueError(f"Hours must be a number. Got: '{raw}'")
    if v < 0 or v > 744:
        raise ValueError(f"Hours must be between 0 and 744. Got: {v}")
    return round(v, 2)
