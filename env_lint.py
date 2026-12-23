"""Check keys in sample dotenv templates without displaying actual values."""
import argparse
import re
from pathlib import Path

ASSIGN = re.compile(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=(.*)")
KEY = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")


def lint(lines, required=()):
    """Return diagnostics containing keys and line numbers only."""
    required = set(required)
    if not all(isinstance(key, str) and KEY.fullmatch(key) for key in required):
        raise ValueError("required names must be dotenv identifiers")
    seen = set()
    issues = []
    for number, line in enumerate(lines, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = ASSIGN.fullmatch(line.rstrip("\r\n"))
        if not match:
            issues.append(f"line {number}: invalid assignment")
            continue
        key = match.group(1)
        if key in seen:
            issues.append(f"line {number}: duplicate key {key}")
        seen.add(key)
    for key in sorted(required - seen):
        issues.append(f"missing key {key}")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("template", type=Path)
    parser.add_argument("--require", action="append", default=[])
    args = parser.parse_args()
    # Explicitly restrict the CLI to conventional example filenames.
    if args.template.name not in (".env.example", "env.example", ".env.sample"):
        parser.error("only example/sampling dotenv filenames are allowed")
    if args.template.is_symlink():
        parser.error("template must not be a symbolic link")
    try:
        with args.template.open(encoding="utf-8") as stream:
            issues = lint(stream, args.require)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        parser.exit(2, f"input error: {exc}\n")
    print("\n".join(issues) if issues else "template keys valid")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
