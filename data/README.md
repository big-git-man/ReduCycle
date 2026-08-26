# Data pipeline

The data pipeline deliberately separates published aggregate data from facility records.

## Global e-waste trend

`raw/` is not committed until the publisher's distribution terms have been reviewed. The initial dashboard references the Global E-waste Monitor 2024 (UNITAR/ITU) and its published global totals. `scripts/validate_ewaste.py` validates an explicitly supplied CSV before it can be transformed into a display-ready JSON file.

Required input columns: `year`, `ewaste_mt`, `source_url`. The script rejects duplicate years, negative values and non-HTTPS sources. It does not fabricate missing observations.

## Locations

Location records are only created through the API's admin route with an explicit source name and source URL. Accepted-item values are evidence fields, not inferred category labels.
