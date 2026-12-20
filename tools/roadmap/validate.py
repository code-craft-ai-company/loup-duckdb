#!/usr/bin/env python3
"""
Structural checks of the roadmap (tools/roadmap/epics/*.py). Exit 1 on any error.

    python3 tools/roadmap/validate.py

Errors: duplicate keys, item numbers that are not 1..N in an epic (retired keys of roadmap_data.RETIRED count; any order: keys are permanent once on
the board, so a later item takes the next free number), malformed items, bad tags or priorities, dates outside the goal or out of
order, references to item or segment keys that do not exist. Warnings: an upstream file that items of two
different epics both name as theirs (allowed only when a file is deliberately split by content; listed in
SHARED below).
"""
import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import roadmap_data as data  # noqa: E402
import coverage  # noqa: E402

# Files that two epics deliberately share, each porting a different part of the file.
SHARED = {
    "extension/core_functions/scalar/string/printf.cpp",  # E18 binding, E32 format engines
    "src/storage/data_table.cpp",  # E13 storage paths, E16 constraint verification
}


def main():
    errors, warnings = [], []
    goal_end = dt.date.fromisoformat(data.GOAL["due"])
    item_keys, seg_keys = set(), set()
    for n, epic in enumerate(data.EPICS):
        ek = epic["key"]
        if ek != "E{:02d}".format(n):
            errors.append("epic {} is at position {}".format(ek, n))
        s, e = dt.date.fromisoformat(epic["start"]), dt.date.fromisoformat(epic["end"])
        if not s <= e <= goal_end:
            errors.append("{} dates {}..{} out of order or past the goal".format(ek, s, e))
        numbers = []
        for si, seg in enumerate(epic["segments"]):
            if seg["key"] != "{}.s{}".format(ek, si + 1):
                errors.append("segment {} should be {}.s{}".format(seg["key"], ek, si + 1))
            seg_keys.add(seg["key"])
            if ("start" in seg) != ("end" in seg):
                errors.append("segment {} gives only one of start and end".format(seg["key"]))
            elif "start" in seg:
                ss, se = dt.date.fromisoformat(seg["start"]), dt.date.fromisoformat(seg["end"])
                if not s <= ss <= se <= e:
                    errors.append("segment {} dates {}..{} out of order or outside {}".format(seg["key"], ss, se, ek))
                if si and "end" in epic["segments"][si - 1] and ss <= dt.date.fromisoformat(epic["segments"][si - 1]["end"]):
                    errors.append("segment {} starts before the previous one ends".format(seg["key"]))
            if not seg["items"]:
                errors.append("segment {} is empty".format(seg["key"]))
            for item in seg["items"]:
                if len(item) != 5:
                    errors.append("{}: item is not a 5-tuple".format(item[0] if item else seg["key"]))
                    continue
                key, title, tag, prio, desc = item
                # Keys are permanent once on the board, so a later item takes the next free number in its epic
                # wherever it sits: the numbers must be E<nn>.1..N, each once, in any order.
                if not re.fullmatch(re.escape(ek) + r"\.[1-9]\d*", key):
                    errors.append("{}: not a key of {}".format(key, ek))
                else:
                    numbers.append(int(key.split(".")[1]))
                if key in item_keys:
                    errors.append("duplicate key " + key)
                item_keys.add(key)
                if tag not in ("feature", "task"):
                    errors.append("{}: tag {}".format(key, tag))
                if prio not in ("p1", "p2", "p3", "p4"):
                    errors.append("{}: priority {}".format(key, prio))
                if not title.strip() or not desc.strip():
                    errors.append("{}: empty title or description".format(key))
        for key in data.RETIRED:
            if key.split(".")[0] == ek:
                if key in item_keys:
                    errors.append("{} is retired but still on the roadmap".format(key))
                numbers.append(int(key.split(".")[1]))
        if sorted(numbers) != list(range(1, len(numbers) + 1)):
            errors.append("{}: item numbers (retired ones included) are not 1..{}, each once".format(ek, len(numbers)))
    for epic in data.EPICS:
        for seg in epic["segments"]:
            for key, title, tag, prio, desc in seg["items"]:
                for m in re.finditer(r"\bE\d\d\.(?:s\d+|\d+)\b", desc):
                    ref = m.group(0)
                    if ref in data.RETIRED:
                        errors.append("{}: reference to retired {}".format(key, ref))
                    elif ref not in item_keys and ref not in seg_keys:
                        errors.append("{}: reference to missing {}".format(key, ref))
    owners = defaultdict(set)
    for epic in data.EPICS:
        for seg in epic["segments"]:
            for key, title, tag, prio, desc in seg["items"]:
                for field, pat in coverage.patterns_of(desc):
                    if field == "Upstream" and not pat.endswith("/") and not any(c in pat for c in "*?["):
                        owners[pat].add(epic["key"])
    for path, eps in sorted(owners.items()):
        if len(eps) > 1 and path not in SHARED:
            warnings.append("{} is named by {}".format(path, ", ".join(sorted(eps))))
    n_items = len(item_keys)
    print("{} epics, {} segments, {} items".format(len(data.EPICS), len(seg_keys), n_items))
    for w in warnings:
        print("warning: " + w)
    for e in errors:
        print("error: " + e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
