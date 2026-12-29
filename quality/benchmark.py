"""Compare inclusive SLA counts across Python and SQLite on a pinned public fixture."""
import csv
import hashlib
import io
import sqlite3
import statistics
import time
from urllib.request import urlopen

REV = "c1bc6ed42c21df6df8f7954c6ad597842bd03c0e"
URL = f"https://raw.githubusercontent.com/Vivekp088/power-bi-service-desk/{REV}/site/files/tickets.csv"


def score(rows, factor):
    closed = [(h, t) for h, t in rows if h is not None]
    return len(closed), sum(h * 100 <= factor * t for h, t in closed)


def main(raw):
    records = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    if len(records) != 600 or len({r["TicketID"] for r in records}) != 600:
        raise ValueError("Expected 600 distinct tickets")
    rows = []
    for r in records:
        if r["Status"] not in ("Open", "Resolved") or (r["Status"] == "Open") != (r["Hours"] == ""):
            raise ValueError("Invalid ticket state")
        rows.append((int(r["Hours"]) if r["Hours"] else None, int(r["TargetHours"])))
    db = sqlite3.connect(":memory:")
    db.execute("create table tickets (hours integer, target integer)")
    db.executemany("insert into tickets values (?, ?)", rows)
    print("## Service desk · 600 synthetic tickets")
    print("Source", REV, "· SHA-256", hashlib.sha256(raw).hexdigest())
    print("SQLite", sqlite3.sqlite_version)
    print("\n| Target scale | Within target / resolved | Compliance | Python median µs | SQLite median µs |")
    print("|---|---|---|---|---|")
    for factor in (80, 100, 120):
        py, sql = [], []
        for _ in range(31):
            a = time.perf_counter_ns()
            n, count = score(rows, factor)
            b = time.perf_counter_ns()
            check = db.execute("select count(hours),sum(hours*100<=?*target) from tickets", (factor,)).fetchone()
            c = time.perf_counter_ns()
            if check != (n, count) or (factor == 100 and (n, count) != (545, 421)):
                raise ValueError("Benchmark divergence")
            py.append((b-a)/1000)
            sql.append((c-b)/1000)
        print(f"| {factor}% | {count}/{n} | {count/n:.1%} | {statistics.median(py):.1f} | {statistics.median(sql):.1f} |")
    print("\n31 in-memory trials per scale. Open tickets excluded. Timings depend on runner load.")
    db.close()


if __name__ == "__main__":
    with urlopen(URL, timeout=20) as response:
        main(response.read(100000))
