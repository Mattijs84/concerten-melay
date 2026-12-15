#!/usr/bin/env python3
"""Validate the concert-data block embedded in site/index.html.

Usage: python3 scripts/check_concerts.py [path/to/index.html]
Exits 1 and lists every problem when the data would break or mislead the page.
"""
import datetime
import json
import re
import sys

FIELDS = {"date", "time", "city", "venue", "performer", "program", "kinds",
          "travel", "price", "url", "source", "confirmed"}
KINDS = {"klassiek", "volks", "koor", "religieus"}
TIME = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


def iso(value):
    try:
        datetime.date.fromisoformat(value)
        return True
    except (TypeError, ValueError):
        return False


def check(html):
    pattern = re.compile(r'<script id="concert-data" type="application/json">(.*?)</script>', re.S)
    found = pattern.findall(html)
    if len(found) != 1:
        return [f"expected 1 concert-data block, found {len(found)}"]
    try:
        data = json.loads(found[0])
    except json.JSONDecodeError as e:
        return [f"not valid JSON: {e}"]

    problems = []
    missing_keys = {"updated", "window", "concerts", "watch", "agendas"} - set(data)
    if missing_keys:
        problems.append(f"missing top-level keys: {sorted(missing_keys)}")
    if not iso(data.get("updated")):
        return problems + ["updated is not an ISO date"]
    updated = data["updated"]
    window = data.get("window") or {}
    if not (iso(window.get("from")) and iso(window.get("to"))):
        problems.append("window.from and window.to must be ISO dates")

    concerts = data.get("concerts", [])
    for i, c in enumerate(concerts):
        where = f"concert {i} ({c.get('date')}, {c.get('performer')})"
        missing = FIELDS - set(c)
        if missing:
            problems.append(f"{where}: missing {sorted(missing)}")
        if not iso(c.get("date")):
            problems.append(f"{where}: date is not an ISO date")
            continue
        if "endDate" in c and not (iso(c["endDate"]) and c["endDate"] >= c["date"]):
            problems.append(f"{where}: endDate must be an ISO date on or after date")
        if (c.get("endDate") or c["date"]) < updated:
            problems.append(f"{where}: concert is in the past (before updated {updated})")
        if c.get("time") is not None and not TIME.match(str(c["time"])):
            problems.append(f"{where}: time must be null or HH:MM")
        kinds = c.get("kinds")
        if not (isinstance(kinds, list) and kinds and set(kinds) <= KINDS and len(set(kinds)) == len(kinds)):
            problems.append(f"{where}: kinds must be a non-empty list from {sorted(KINDS)}")
        if not (isinstance(c.get("travel"), str) and "Melay" in c["travel"]):
            problems.append(f"{where}: travel must be text such as '± 45 min rijden van Melay (schatting)'")
        for key in ("city", "venue", "performer", "program", "source"):
            if not (isinstance(c.get(key), str) and c[key].strip()):
                problems.append(f"{where}: {key} must be non-empty text")
        if "amateur" in c and not isinstance(c["amateur"], bool):
            problems.append(f"{where}: amateur must be true or false")
        if not str(c.get("url", "")).startswith("https://"):
            problems.append(f"{where}: url must start with https://")
        if not isinstance(c.get("confirmed"), bool):
            problems.append(f"{where}: confirmed must be true or false")

    for i, w in enumerate(data.get("watch", [])):
        if not ({"when", "title", "note", "url"} <= set(w) and str(w.get("url", "")).startswith("https://")):
            problems.append(f"watch {i}: needs when, title, note and an https url")
    for i, a in enumerate(data.get("agendas", [])):
        if not ({"name", "url"} <= set(a) and str(a.get("url", "")).startswith("https://")):
            problems.append(f"agendas {i}: needs name and an https url")

    keys = [(c.get("date") or "", c.get("time") or "") for c in concerts]
    if keys != sorted(keys):
        problems.append("concerts are not sorted by date and time")
    return problems


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "site/index.html"
    with open(path, encoding="utf-8") as f:
        problems = check(f.read())
    for p in problems:
        print(f"FAIL: {p}")
    if problems:
        sys.exit(1)
    print(f"OK: {path}")


if __name__ == "__main__":
    main()
