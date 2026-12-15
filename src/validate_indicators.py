"""Validate the indicator dictionary and country-values template."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    indicators = read_csv(ROOT / "data" / "indicator_dictionary.csv")
    assert len(indicators) == 20, f"Expected 20 indicators, found {len(indicators)}"
    ids = [int(row["id"]) for row in indicators]
    assert ids == list(range(1, 21)), "Indicator IDs must run 1-20"
    families = Counter(row["family"] for row in indicators)
    assert all(count == 4 for count in families.values()), families
    for row in indicators:
        for field in ("family", "source", "indicator", "unit", "why_selected"):
            assert row[field].strip(), f"Empty {field} in indicator {row['id']}"
    template = read_csv(ROOT / "data" / "country_values_template.csv")
    assert template, "Country values template is empty"
    print("Indicator dictionary OK: 20 indicators, 5 families x 4")
    for family, count in sorted(families.items()):
        print(f"- {family}: {count}")
    print("Country values template OK (values to be filled from source downloads)")


if __name__ == "__main__":
    main()
