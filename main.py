#!/usr/bin/env python3
"""The Monday Morning Commit Message — one-line entry for make.fun."""

LINE = "fix: revert Friday's 5pm deploy — it only worked because no one had restarted the server since March, and on Monday someone did."
MAX = 200


def gate():
    """Entry gate: 1..200 chars, non-blank, UTF-8."""
    if not (1 <= len(LINE) <= MAX):
        raise SystemExit(f"gate failed: length {len(LINE)} outside 1..{MAX}")
    if not LINE.strip():
        raise SystemExit("gate failed: line is blank")
    LINE.encode("utf-8")


def emit():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    gate()
    emit()


if __name__ == "__main__":
    main()
