"""Calculate cost per accepted deliverable from a local CSV. Python 3.9+."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

COLUMNS = ["task", "attempt", "status", "extra_usage", "review_minutes"]


def number(raw):
    """Use plain nonnegative decimals. Missing costs must never silently become zero."""
    try:
        value = Decimal(raw)
    except (InvalidOperation, TypeError):
        raise ValueError("expected a numeric value") from None
    if not value.is_finite() or value < 0:
        raise ValueError("expected a finite, nonnegative value")
    return value


def calculate(stream, fixed, hourly):
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != COLUMNS:
        raise ValueError("expected header " + ",".join(COLUMNS))
    seen = set()
    latest = {}
    usage = minutes = Decimal(0)
    for row in reader:
        try:
            if None in row or None in row.values():
                raise ValueError("wrong number of fields")
            task = row["task"].strip()
            attempt = int(row["attempt"])
            if not task or attempt < 1:
                raise ValueError("need a task ID and a positive attempt number")
            if (task, attempt) in seen:
                raise ValueError("duplicate task and attempt")
            status = row["status"].strip()
            if status not in ("accepted", "rejected", "pending"):
                raise ValueError("unknown status")
            usage += number(row["extra_usage"])
            minutes += number(row["review_minutes"])
            seen.add((task, attempt))
            if task not in latest or attempt > latest[task][0]:
                latest[task] = (attempt, status)
        except ValueError as error:
            raise ValueError(f"row {reader.line_num}: {error}") from error
    if not seen:
        raise ValueError("no attempts")
    accepted = sum(status == "accepted" for _, status in latest.values())
    review = minutes * number(hourly) / 60
    total = usage + number(fixed) + review
    return {"tasks": len(latest), "attempts": len(seen), "accepted": accepted,
            "extra_usage": usage, "fixed": number(fixed), "review": review,
            "total": total, "per_accepted": total / accepted if accepted else None}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("csv_file", type=Path)
    cli.add_argument("--fixed", required=True, help="allocated fixed fees for the period")
    cli.add_argument("--hourly", required=True, help="review and rework hourly rate")
    args = cli.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            result = calculate(stream, args.fixed, args.hourly)
        for key, value in result.items():
            if isinstance(value, Decimal):
                value = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            print(f"{key}: {value if value is not None else 'N/A'}")
    except (OSError, ValueError, csv.Error, InvalidOperation) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
