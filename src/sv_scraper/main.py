"""Minimal entry point: placeholder for scrape → calculate → CSV pipeline."""

import csv
from pathlib import Path


def main() -> None:
    print("SV Scraper")
    # Placeholder: write a tiny example CSV so the pipeline is demonstrated
    out_dir = Path(__file__).resolve().parent.parent.parent
    out_path = out_dir / "output"
    out_path.mkdir(exist_ok=True)
    example_csv = out_path / "example.csv"
    with open(example_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["source", "value", "calculated"])
        writer.writerow(["placeholder", 1, 2])
    print(f"Wrote example CSV to {example_csv}")


if __name__ == "__main__":
    main()
