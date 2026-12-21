# Meeting Room Gap Finder

Find when a meeting room is free by scanning its bookings for a single day. The report shows uninterrupted openings that meet a minimum duration.

## Skills demonstrated

Python CSV validation and interval scanning. After sorting by start time, the scan keeps track of the latest occupied time, handling overlapping and adjacent bookings in one pass.

## Setup and sample

Use Python 3.10 or later. From the repository directory, run the CLI and tests.

```sh
python3 gaps.py demo.csv --opens 09:00 --closes 17:00 --minimum 30
python3 -m unittest -v
```

The synthetic input is:

```csv
start,end
13:00,15:00
08:30,09:30
10:00,11:00
10:30,12:00
```

The command prints the following gaps.

```text
09:30-10:00 (30 min)
12:00-13:00 (60 min)
15:00-17:00 (120 min)
```

## Limitations

Each export covers one room on one day, in local time. Bookings and opening hours must use HH:MM and cannot span midnight. The report does not create reservations. An empty report means no gap meets the requested duration.

## Resume bullet

Built a Python CLI that finds meeting-room availability from CSV bookings. Tested unsorted and overlapping intervals, clipping to opening hours, and rejection of reversed bookings before output.
