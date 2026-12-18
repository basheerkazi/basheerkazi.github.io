#!/usr/bin/env python3
"""Turns one AHILLA app section on or off in ahilla/moon.json.

Used by the "AHILLA: switch a section" workflow (the admin panel).
    python3 tools/ahilla_switch.py meeras on
"""
import datetime as dt
import json
import sys

# Sections the app understands. The first group is on unless set false;
# the second group (v0.22) is off unless set true.
KEYS = ["duas", "tasbih", "names99", "zakat", "qibla", "dateConverter",
        "holidays", "familyWall", "feedback", "quran",
        "meeras", "islamicInfo", "hijama", "islamicEvents", "privateDates",
        "healthReminder", "dayInfo", "familyToday", "amaal", "knowledgeBase"]

def main():
    key, state = sys.argv[1], sys.argv[2].lower()
    assert key in KEYS, f"Unknown section {key}. Known: {KEYS}"
    assert state in ("on", "off"), "State must be on or off"
    path = "ahilla/moon.json"
    with open(path, encoding="utf-8") as f:
        feed = json.load(f)
    feats = feed.setdefault("features", {})
    old = feats.get(key)
    new = state == "on"
    if old == new:
        print(f"{key} is already {state}. Nothing to change.")
        return
    feats[key] = new
    feed["updated"] = (dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30)))
                       .replace(microsecond=0).isoformat())
    with open(path, "w", encoding="utf-8") as f:
        json.dump(feed, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{key}: {old} -> {feats[key]}")
    print("All switches now:")
    for k in KEYS:
        print(f"  {k:15} {'ON ' if feats.get(k, k in KEYS[:10]) else 'off'}")

if __name__ == "__main__":
    main()
