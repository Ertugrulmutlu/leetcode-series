"""Check solution pairing and basic source format without executing submissions."""
import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    errors = []
    days = sorted((p for p in ROOT.iterdir() if p.is_dir() and re.fullmatch(r"Day \d+", p.name)), key=lambda p: int(p.name.split()[1]))
    if not days:
        errors.append("No day folders found")
    total = 0
    for day in days:
        py = {p.stem: p for p in day.glob("*.py")}
        cpp = {p.stem: p for p in day.glob("*.cpp")}
        if not py and not cpp:
            errors.append(f"{day.name}: no solution files")
        for stem in sorted(py.keys() ^ cpp.keys()):
            errors.append(f"{day.name}/{stem}: missing language counterpart")
        total += len(py.keys() & cpp.keys())
        for path in py.values():
            try:
                ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
            except (SyntaxError, UnicodeError) as exc:
                errors.append(f"{path.relative_to(ROOT)}: {exc}")
        for path in cpp.values():
            source = path.read_text(encoding="utf-8-sig")
            if re.search(r"^\s*def\s+\w+\s*\(", source, re.MULTILINE):
                errors.append(f"{path.relative_to(ROOT)}: looks like Python, not C++")
    print(f"Checked {len(days)} day folders and {total} paired solutions.")
    for error in errors:
        print(f"ERROR: {error}")
    if not errors:
        print("Repository structure and basic source checks passed.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
