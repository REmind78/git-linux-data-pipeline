"""
Log processing script.
Reads data/events.csv, validates rows, and writes a daily summary
to output/daily_summary.csv.
"""

import csv
import os
import sys

INPUT_PATH = "data/events.csv"
OUTPUT_PATH = "output/daily_summary.csv"


def read_and_validate(input_path):
    """
    Read the CSV file and return a list of valid rows.
    A row is valid if:
      - service is not empty
      - duration_ms is a non-negative integer
      - event_time, level, status_code are present
    """
    if not os.path.exists(input_path):
        print(f"[ERROR] Input file not found: {input_path}")
        sys.exit(1)

    valid_rows = []
    skipped = 0

    with open(input_path, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        expected = {"event_time", "service", "level", "duration_ms", "status_code"}
        if not expected.issubset(reader.fieldnames or set()):
            print("[ERROR] Missing required columns in CSV header.")
            sys.exit(1)

        for i, row in enumerate(reader, start=2):  # start=2 because line 1 is header
            # Validate service
            service = (row.get("service") or "").strip()
            if not service:
                skipped += 1
                continue

            # Validate duration_ms
            duration_raw = (row.get("duration_ms") or "").strip()
            try:
                duration = int(duration_raw)
                if duration < 0:
                    raise ValueError
            except ValueError:
                skipped += 1
                continue

            # Validate other fields exist
            if not row.get("event_time") or not row.get("level") or not row.get("status_code"):
                skipped += 1
                continue

            valid_rows.append({
                "event_time": row["event_time"],
                "service": service,
                "level": row["level"].strip(),
                "duration_ms": duration,
                "status_code": row["status_code"].strip(),
            })

    print(f"[INFO] Valid rows: {len(valid_rows)}, Skipped rows: {skipped}")
    return valid_rows


def build_summary(rows):
    """
    Build summary per service:
      - total_events
      - error_events (level == ERROR)
      - avg_duration_ms
    Returns a list of dicts sorted by service name.
    """
    stats = {}

    for row in rows:
        svc = row["service"]
        if svc not in stats:
            stats[svc] = {"total_events": 0, "error_events": 0, "total_duration": 0}
        stats[svc]["total_events"] += 1
        if row["level"] == "ERROR":
            stats[svc]["error_events"] += 1
        stats[svc]["total_duration"] += row["duration_ms"]

    summary = []
    for svc, s in stats.items():
        avg = s["total_duration"] / s["total_events"] if s["total_events"] else 0
        summary.append({
            "service": svc,
            "total_events": s["total_events"],
            "error_events": s["error_events"],
            "avg_duration_ms": round(avg, 2),
        })

    summary.sort(key=lambda x: x["service"])
    return summary


def write_summary(summary, output_path):
    """Write the summary list to a CSV file."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["service", "total_events", "error_events", "avg_duration_ms"]
        )
        writer.writeheader()
        for row in summary:
            writer.writerow(row)

    print(f"[INFO] Summary written to: {output_path}")


def main():
    rows = read_and_validate(INPUT_PATH)
    if not rows:
        print("[WARN] No valid rows found. Writing empty summary.")
    summary = build_summary(rows)
    write_summary(summary, OUTPUT_PATH)


if __name__ == "__main__":
    main()

# End of file
# TODO: add unit tests later
# Review diff

# PR test change
