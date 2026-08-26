"""Validate source-backed e-waste observations before visualisation."""
import csv
import json
import sys
from pathlib import Path

def validate(input_path: Path, output_path: Path):
    rows = list(csv.DictReader(input_path.open()))
    if not rows: raise ValueError("Dataset contains no observations")
    required = {"year", "ewaste_mt", "source_url"}
    if set(rows[0]) != required: raise ValueError(f"Expected exactly: {sorted(required)}")
    years = set(); clean = []
    for row in rows:
        year = int(row['year']); value = float(row['ewaste_mt']); source = row['source_url'].strip()
        if year in years or value < 0 or not source.startswith('https://'): raise ValueError(f"Invalid row for {year}")
        years.add(year); clean.append({"year": year, "ewaste_mt": value, "source_url": source})
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(sorted(clean, key=lambda x:x['year']), indent=2) + "\n")

if __name__ == '__main__':
    validate(Path(sys.argv[1]), Path(sys.argv[2]))
