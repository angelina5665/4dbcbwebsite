"""Reproduce MY4D's historical coverage summary from the public year files."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1] / "assets/history"


def report():
    dates = defaultdict(Counter)
    for path in sorted((ROOT / "by-year").glob("*.json")):
        for _, date, provider, _, tier in json.loads(path.read_text()):
            if not date.startswith(path.stem + "-"):
                raise ValueError(date)
            dates[provider, date][tier] += 1
    years = defaultdict(list)
    full = Counter(first=1, second=1, third=1, special=10, consolation=10)
    for (provider, date), counts in dates.items():
        if counts not in (full, full - Counter(consolation=10)):
            raise ValueError((provider, date))
        years[provider, date[:4]].append((date, counts["consolation"]))
    rows = ["provider,year,first_date,last_date,dates_recorded,dates_with_all_23,dates_without_consolations"]
    for (provider, year), records in sorted(years.items()):
        dates_in_year = sorted(d for d, _ in records)
        count = len(records)
        complete = sum(n == 10 for _, n in records)
        rows.append(f"{provider},{year},{dates_in_year[0]},{dates_in_year[-1]},{count},{complete},{count-complete}")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    target = ROOT / "annual-coverage.csv"
    data = report()
    if "--check" in sys.argv:
        if data != target.read_text():
            raise SystemExit("Archive coverage has changed. Review the report before release.")
    else:
        target.write_bytes(data.encode("ascii"))
