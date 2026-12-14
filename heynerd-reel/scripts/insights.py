"""Compare manually supplied Instagram Insights. No network access."""
import csv
import json
import sys
from decimal import Decimal, InvalidOperation

def measure(row):
    def number(key):
        x = (row[key] or "").strip()
        if not x:
            return None
        n = Decimal(x)
        if not n.is_finite() or n < 0 or (key in ("reach","shares","saves") and n != int(n)):
            raise ValueError(key)
        return n
    def rate(numerator, denominator):
        a,b = number(numerator),number(denominator)
        return None if a is None or not b else str(round(100*a/b,2))
    age = number("age_hours")
    return dict(reel=row["reel"],age_hours="unknown" if age is None else str(age),
                shares_per_100_reached=rate("shares","reach"),saves_per_100_reached=rate("saves","reach"),
                watch_vs_length_pct=rate("avg_watch_s","length_s"))

if __name__=="__main__":
    if len(sys.argv)!=2:
        sys.exit("Usage: python insights.py report.csv")
    try:
        with open(sys.argv[1], encoding="utf-8-sig",newline="") as f:
            rows = [measure(r) for r in csv.DictReader(f)]
        if not rows:
            sys.exit("Add at least one data row.")
        ages = {Decimal(r["age_hours"]) if r["age_hours"] != "unknown" else None for r in rows}
        print(json.dumps(dict(rows=rows,check_age=len(ages)>1 or None in ages),indent=2))
    except (OSError,KeyError,ValueError,InvalidOperation,csv.Error) as exc:
        sys.exit("Check CSV columns and non-negative values: "+str(exc))
