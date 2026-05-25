from pathlib import Path
from models.employee import Employee

DATA_FILE = Path(__file__).parent / "data" / "employees.txt"


def _ensure_data_dir() -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)




def save_all(employees: list[Employee]) -> None:
    _ensure_data_dir()
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            # Section 3 — Loops: write one line per employee
            for emp in employees:
                f.write(emp.to_record() + "\n")
        print(f"  ✔  Saved {len(employees)} record(s) to '{DATA_FILE}'.")
    except PermissionError as exc:
        raise PermissionError(f"Cannot write to '{DATA_FILE}': {exc}") from exc
    except OSError as exc:
        raise OSError(f"File system error while saving: {exc}") from exc




def load_all() -> list[Employee]:
    _ensure_data_dir()
    if not DATA_FILE.exists():
        print(f"  ###  No data file at '{DATA_FILE}'. Starting fresh.")
        return []
    employees: list[Employee] = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, start=1):
                line = line.strip()
            
                if not line:
                    continue
                try:
                    employees.append(Employee.from_record(line))
                except ValueError as exc:
                    print(f"  ### Skipping line {line_no} — {exc}")
        print(f"  ✔  Loaded {len(employees)} record(s) from '{DATA_FILE}'.")
        return employees
    except OSError as exc:
        raise OSError(f"Cannot read '{DATA_FILE}': {exc}") from exc


# ── Helpers ───────────────────────────────────────────────────────────

def file_exists() -> bool:
    return DATA_FILE.exists()


def delete_data_file() -> None:
    if DATA_FILE.exists():
        DATA_FILE.unlink()
        print(f"  ✔  Data file deleted.")
    else:
        print("  ###  No data file to delete.")


def data_file_path() -> Path:
    return DATA_FILE
