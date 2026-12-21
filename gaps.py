"""Find bookable gaps in a room's daily calendar export."""

import argparse
import csv
from pathlib import Path


def minutes(value: str) -> int:
    parts = value.split(":")
    if len(parts) != 2 or any(len(part) != 2 or not part.isascii() or not part.isdecimal() for part in parts):
        raise ValueError(f"expected HH:MM, got {value!r}")
    hour, minute = map(int, parts)
    if hour >= 24 or minute >= 60:
        raise ValueError(f"invalid time: {value}")
    return hour * 60 + minute


def read_bookings(path: Path) -> list[tuple[int, int]]:
    with path.open(encoding="utf-8", newline="") as source:
        rows = csv.reader(source, strict=True)
        if next(rows, None) != ["start", "end"]:
            raise ValueError("expected header start,end")
        bookings = []
        for row_number, row in enumerate(rows, 2):
            try:
                start, end = map(minutes, row)
                if start >= end:
                    raise ValueError("booking must end after it starts")
            except ValueError as error:
                raise ValueError(f"row {row_number}: {error}") from error
            bookings.append((start, end))
    return bookings


def gaps(bookings, opens, closes, minimum):
    cursor = opens
    for start, end in sorted(bookings):
        if start >= closes:
            break
        if start - cursor >= minimum:
            yield cursor, start
        cursor = max(cursor, min(end, closes))
    if closes - cursor >= minimum:
        yield cursor, closes


def clock(value):
    hour, minute = divmod(value, 60)
    return f"{hour:02d}:{minute:02d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--opens", default="09:00")
    parser.add_argument("--closes", default="17:00")
    parser.add_argument("--minimum", type=int, default=30, help="minimum gap in minutes")
    args = parser.parse_args()
    try:
        opens, closes = minutes(args.opens), minutes(args.closes)
        if opens >= closes or args.minimum < 1:
            raise ValueError("closing must follow opening and minimum must be positive")
        bookings = read_bookings(args.csv)
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    for start, end in gaps(bookings, opens, closes, args.minimum):
        print(f"{clock(start)}-{clock(end)} ({end - start} min)")


if __name__ == "__main__":
    main()
