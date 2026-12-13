"""Rebuild data/chicken-road-odds-tables.csv from data/payout-tables.json and
data/chicken-road-2-odds-tables.csv from data/chicken-road-2-payout-tables.json.

Standard library only:  python build.py            (writes the CSV)
                        python build.py --check    (compares with the CSV, writes nothing)

Odds model: a level hides k cars among 25 lanes (Easy 1, Medium 3, Hard 5, Hardcore 10).
The chance of getting past the first n lanes is C(25 - n, k) / C(25, k).
Chicken Road 2.0 family (inferred): Easy 1 hazard in 31 lanes, Medium 3 in 28, Hard 5 in 27, Hardcore 9 in 27.
"""
import csv
import io
import json
import sys
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLES = HERE / "data" / "payout-tables.json"
CSV_OUT = HERE / "data" / "chicken-road-odds-tables.csv"
TABLES2 = HERE / "data" / "chicken-road-2-payout-tables.json"
CSV2_OUT = HERE / "data" / "chicken-road-2-odds-tables.csv"
LEVELS = ["easy", "medium", "hard", "hardcore"]


def reach(lanes, cars, n):
    """Chance of getting past the first n lanes."""
    return comb(lanes - n, cars) / comb(lanes, cars)


def num(x):
    """Shortest float text, without a trailing .0 (matches the published file)."""
    s = repr(float(x))
    return s[:-2] if s.endswith(".0") else s


def build():
    t = json.loads(TABLES.read_text(encoding="utf-8"))
    lanes, cars = t["lanes"], t["hidden_cars"]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["level", "rtp_table", "step", "multiplier", "chance_to_reach_pct",
                "crash_chance_on_step_pct", "return_if_cash_out_here_pct"])
    for rtp, by_level in t["multipliers"].items():
        for level in LEVELS:
            k = cars[level]
            for n, m in enumerate(by_level[level], start=1):
                p = reach(lanes, k, n)
                crash = k / (lanes - n + 1)
                w.writerow([level, rtp, n, num(m), f"{p * 100:.8f}",
                            f"{crash * 100:.2f}", f"{m * p * 100:.1f}"])
    return buf.getvalue()


def mult(x):
    """Multiplier as written in the game client (two decimals, trailing zeros dropped)."""
    return f"{x:.2f}".rstrip("0").rstrip(".")


def build2():
    t = json.loads(TABLES2.read_text(encoding="utf-8"))
    lanes, haz = t["lanes"], t["hidden_hazards"]
    rows = ["level,rtp_table,step,multiplier,lanes,hazards,chance_to_reach_pct,"
            "loss_chance_on_step_pct,return_if_cash_out_here_pct"]
    for rtp, by_level in t["multipliers"].items():
        for level in LEVELS:
            L, k = lanes[level], haz[level]
            for n, m in enumerate(by_level[level], start=1):
                p = reach(L, k, n)
                rows.append(",".join([level, rtp, str(n), mult(m), str(L), str(k), f"{p * 100:.8f}",
                                      f"{k / (L - n + 1) * 100:.2f}", f"{m * p * 100:.1f}"]))
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    outputs = [(CSV_OUT, build()), (CSV2_OUT, build2())]
    if "--check" in sys.argv:
        ok = True
        for path, text in outputs:
            same = path.exists() and path.read_text(encoding="utf-8").replace("\r\n", "\n") == text
            ok = ok and same
            print(f"{path.name}: " + ("matches the model" if same else "differs from the model"))
        sys.exit(0 if ok else 1)
    for path, text in outputs:
        path.write_text(text, encoding="utf-8", newline="")
        print(f"wrote {path.name}: {text.count(chr(10)) - 1} rows")
