#!/usr/bin/env python3
"""
Build the loup-duckdb roadmap on the Link-AI board of project `loup-duckdb` from
roadmap_data.py, and render it to specs/roadmap.md.

    python3 tools/roadmap/build_roadmap.py --markdown     # write specs/roadmap.md only
    python3 tools/roadmap/build_roadmap.py --board        # create goal, epics, segments, work items
    python3 tools/roadmap/build_roadmap.py --board --propose "why"   # then propose the draft
    python3 tools/roadmap/build_roadmap.py --link         # after a person accepts: items into segments
    python3 tools/roadmap/build_roadmap.py --sync E00.14 E18.24   # push changed items: title, tag, priority, text
    python3 tools/roadmap/build_roadmap.py --segments     # rename/redate segments that changed (into the draft)
    python3 tools/roadmap/build_roadmap.py --retire       # resolve RETIRED items on the board (wont_fix + note)
    python3 tools/roadmap/build_roadmap.py --restore      # reopen RESTORED items that an earlier --retire resolved
    python3 tools/roadmap/build_roadmap.py --propose "why"  # propose the draft roadmap (a person accepts it)

Resumable: every created object's Link-AI id is recorded under its key in roadmap_ids.json, and a
re-run skips keys already recorded. Runs linkai_bot.py as the current bot of the paired workspace.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import roadmap_data as data  # noqa: E402

IDS = HERE / "roadmap_ids.json"
BOT = os.environ.get("LINKAI_BOT_SCRIPT", str(Path.home() / ".claudex/skills/linkai-skill/linkai/scripts/linkai_bot.py"))


def segment_dates(epic):
    """Each segment's window: its own start and end when it gives them, else the epic's span split into
    consecutive, equal windows."""
    start = dt.date.fromisoformat(epic["start"])
    end = dt.date.fromisoformat(epic["end"])
    n = len(epic["segments"])
    span = (end - start).days + 1
    out = []
    for i, seg in enumerate(epic["segments"]):
        s = start + dt.timedelta(days=span * i // n)
        e = start + dt.timedelta(days=span * (i + 1) // n - 1)
        out.append((seg.get("start", s.isoformat()), seg.get("end", e.isoformat())))
    return out


PACE = float(os.environ.get("ROADMAP_PACE", "1.5"))  # seconds between calls: Link-AI allows 120 requests a minute per caller


def bot(*args):
    """Run linkai_bot.py --json; return the parsed JSON lines. Waits out rate limits; exits on any other failure."""
    for attempt in range(8):
        time.sleep(PACE)
        run = subprocess.run([sys.executable, BOT, "--json", *args], cwd=ROOT, capture_output=True, text=True)
        if run.returncode == 0:
            return [json.loads(line) for line in run.stdout.splitlines() if line.startswith("{")]
        said = (run.stderr or run.stdout).strip()
        if "rate_limit" not in said:
            break
        time.sleep(30 * (attempt + 1))
    sys.exit("linkai_bot {} failed (rc {}): {}".format(args[:2], run.returncode, said))


def load_ids():
    return json.loads(IDS.read_text()) if IDS.exists() else {}


def save_ids(ids):
    IDS.write_text(json.dumps(ids, indent=1, sort_keys=True) + "\n")


def build_board():
    ids = load_ids()
    if "GOAL" not in ids:
        g = data.GOAL
        args = ["goal", "set", g["title"], "--due", g["due"], "--why", g["why"]]
        for d in g["done"]:
            args += ["--done", d]
        found = bot(*args)
        ids["GOAL"] = found[-1].get("id") if found else "set"
        save_ids(ids)
        print("goal set")
    for epic in data.EPICS:
        if epic["key"] not in ids:
            found = bot("epic", "create", epic["title"], "--start", epic["start"], "--end", epic["end"])
            ids[epic["key"]] = next(x["created"] for x in found if x.get("created"))
            save_ids(ids)
            print("epic", epic["key"], ids[epic["key"]])
        for seg, (s, e) in zip(epic["segments"], segment_dates(epic)):
            if seg["key"] not in ids:
                found = bot("segment", "add", ids[epic["key"]], seg["title"], "--start", s, "--end", e)
                ids[seg["key"]] = next(x["segment"] for x in found if x.get("segment"))
                save_ids(ids)
                print("  segment", seg["key"], ids[seg["key"]])
            for key, title, tag, prio, desc in seg["items"]:
                if key not in ids:
                    text = item_text(desc, key, epic["key"], seg["key"])
                    found = bot("work", "new", title, "--tag", tag, "--priority", prio, "--description", text)
                    ids[key] = next(x["created"] for x in found if x.get("created"))
                    save_ids(ids)
                    print("    item", key, ids[key])
                # Recorded apart from the item, so a run stopped between the two calls still adds it on resume.
                if "epic:" + key not in ids:
                    bot("epic", "add", ids[epic["key"]], ids[key])
                    ids["epic:" + key] = ids[epic["key"]]
                    save_ids(ids)


def api(method, path, body=None):
    """One Link-AI API call through linkai_api.py; returns the document, exits on failure."""
    time.sleep(PACE)
    args = [sys.executable, str(HERE / "linkai_api.py"), method, path] + ([json.dumps(body)] if body is not None else [])
    run = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if run.returncode != 0:
        sys.exit("{} {} failed: {}".format(method, path, (run.stdout + run.stderr).strip()))
    return json.loads(run.stdout)


def board_segments():
    """{segment id: (title, start, end)}: the open roadmap (draft or proposed) over the accepted one."""
    project = "loup-duckdb"
    found = {}
    shape = api("GET", "/projects/{}/roadmap".format(project))
    for which in ("current", "open"):
        for epic in (shape.get(which) or {}).get("epics") or []:
            for seg in epic.get("segments") or []:
                found[seg["id"]] = (seg.get("title"), seg.get("planned_start"), seg.get("planned_end"))
    return found


def update_segments():
    """Rename and redate, in the draft roadmap, segments whose title or dates differ from roadmap_data."""
    ids = load_ids()
    board = board_segments()
    ops = []
    for epic in data.EPICS:
        for seg, (s, e) in zip(epic["segments"], segment_dates(epic)):
            sid = ids.get(seg["key"])
            if not sid or sid not in board:
                continue
            title, bs, be = board[sid]
            if title != seg["title"]:
                ops.append({"op": "rename_segment", "segment": sid, "title": seg["title"]})
                print("rename", seg["key"], repr(title), "->", repr(seg["title"]))
            if (bs, be) != (s, e):
                ops.append({"op": "date_segment", "segment": sid, "planned_start": s, "planned_end": e})
                print("date", seg["key"], bs, be, "->", s, e)
    if ops:
        api("POST", "/projects/loup-duckdb/roadmap/draft", {"ops": ops})
    print("{} segment changes in the draft roadmap".format(len(ops)))


def retire_items():
    """Resolve each RETIRED item on the board as wont_fix, with its note."""
    ids = load_ids()
    for key, why in data.RETIRED.items():
        mark = "retired:" + key
        if mark in ids or key not in ids:
            continue
        bot("work", "resolve", ids[key], "wont_fix", "--note", why)
        ids[mark] = ids[key]
        save_ids(ids)
        print("retired", key, ids[key])


def restore_items():
    """Reopen each RESTORED item that --retire resolved, and drop its retired mark."""
    ids = load_ids()
    for key in getattr(data, "RESTORED", []):
        mark = "retired:" + key
        if mark not in ids:
            continue
        if api("GET", "/work-items/" + ids[key]).get("status") == "resolved":
            api("POST", "/work-items/{}/reopen".format(ids[key]), {})
        del ids[mark]
        save_ids(ids)
        print("restored", key, ids[key])


def link_segments():
    """After a person accepts the roadmap: put every item into its segment (Link-AI only links to a current roadmap)."""
    ids = load_ids()
    for epic in data.EPICS:
        for seg in epic["segments"]:
            for key, *_ in seg["items"]:
                mark = "link:" + key
                if mark in ids or key not in ids:
                    continue
                bot("segment", "link", ids[seg["key"]], ids[key])
                ids[mark] = ids[seg["key"]]
                save_ids(ids)
                print("linked", key, "->", seg["key"])


def item_text(desc, key, epic_key, seg_key):
    return "{}\n\nRoadmap key: {} (epic {}, segment {}). Source: tools/roadmap/roadmap_data.py, specs/roadmap.md.".format(
        desc, key, epic_key, seg_key)


def sync_items(keys):
    """Push the current title, tag, priority and description of items already on the board."""
    ids = load_ids()
    found = set()
    for epic in data.EPICS:
        if epic["key"] in keys:
            found.add(epic["key"])
            api("PATCH", "/work-items/" + ids[epic["key"]], {"title": epic["title"]})
            print("synced", epic["key"], ids[epic["key"]])
        for seg in epic["segments"]:
            for key, title, tag, prio, desc in seg["items"]:
                if key not in keys:
                    continue
                found.add(key)
                if key not in ids:
                    sys.exit("{} is not on the board yet: run --board".format(key))
                body = {"title": title, "priority": prio, "tags": [tag],
                        "description": item_text(desc, key, epic["key"], seg["key"])}
                api("PATCH", "/work-items/" + ids[key], body)
                print("synced", key, ids[key])
    missing = set(keys) - found
    if missing:
        sys.exit("unknown keys: " + ", ".join(sorted(missing)))


def render_markdown():
    ids = load_ids()
    out = ["# loup-duckdb roadmap", "",
           "Generated from `tools/roadmap/roadmap_data.py` by `tools/roadmap/build_roadmap.py --markdown`; do not edit by hand.",
           "The live board is project `loup-duckdb` in Link-AI. Item ids appear once the board is built.", "",
           "Conventions: `Ask Loup: ...` items track requests to the Loup project (`specs/loup-runtime.md`, `status/loup-asks/`). "
           "A description that says \"Depends on ask A<n>\" uses the Loup runtime piece of that ask; under Loup's decision "
           "M-16-23 (D11) loup-duckdb builds A1-A4 itself as PRs to the loup repository, in E36. Epics follow "
           "`specs/epic-breakdown.md`, decisions D1-D11 `specs/compatibility-target.md`. \"Done when\" is measured by upstream "
           "sqllogictest files passing unchanged, or by byte compatibility with the reference DuckDB v1.5.6 build.", "",
           "## Goal: " + data.GOAL["title"], "", "Due " + data.GOAL["due"] + ". Done when:", ""]
    out += ["{}. {}".format(i + 1, d) for i, d in enumerate(data.GOAL["done"])]
    out += ["", "## Epics", "", "| Epic | Start | End | Segments | Items |", "| --- | --- | --- | --- | --- |"]
    for epic in data.EPICS:
        n = sum(len(s["items"]) for s in epic["segments"])
        out.append("| {} | {} | {} | {} | {} |".format(epic["title"], epic["start"], epic["end"], len(epic["segments"]), n))
    for epic in data.EPICS:
        out += ["", "## " + epic["title"], "", "{} to {}{}".format(
            epic["start"], epic["end"], " · `{}`".format(ids[epic["key"]]) if epic["key"] in ids else "")]
        for seg, (s, e) in zip(epic["segments"], segment_dates(epic)):
            out += ["", "### {} · {} ({} to {})".format(seg["key"], seg["title"], s, e), "",
                    "| Key | Item | Tag | Priority | Board id |", "| --- | --- | --- | --- | --- |"]
            for key, title, tag, prio, desc in seg["items"]:
                out.append("| {} | {} | {} | {} | {} |".format(key, title.replace("|", "\\|"), tag, prio, ids.get(key, "")))
            for key, title, tag, prio, desc in seg["items"]:
                out.append("")
                out.append("- **{}** {}".format(key, desc))
    out += ["", "## Retired items", "", "Taken off the roadmap after they were on the board; their keys stay used.", "",
            "| Key | Board id | Why |", "| --- | --- | --- |"]
    for key, why in data.RETIRED.items():
        out.append("| {} | {} | {} |".format(key, ids.get(key, ""), why))
    (ROOT / "specs" / "roadmap.md").write_text("\n".join(out) + "\n")
    print("wrote specs/roadmap.md")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--board", action="store_true", help="create what is missing on the Link-AI board")
    ap.add_argument("--propose", metavar="WHY", help="propose the draft roadmap after building")
    ap.add_argument("--markdown", action="store_true", help="render specs/roadmap.md")
    ap.add_argument("--link", action="store_true", help="after acceptance: link every item to its segment")
    ap.add_argument("--sync", nargs="+", metavar="KEY", help="push the title, tag, priority and description of these items")
    ap.add_argument("--segments", action="store_true", help="rename and redate changed segments in the draft roadmap")
    ap.add_argument("--retire", action="store_true", help="resolve the RETIRED items on the board as wont_fix")
    ap.add_argument("--restore", action="store_true", help="reopen the RESTORED items that --retire resolved")
    a = ap.parse_args()
    if not (a.board or a.markdown or a.link or a.sync or a.segments or a.retire or a.restore or a.propose):
        ap.error("give --board, --segments, --propose, --link, --sync, --retire, --restore and/or --markdown")
    if a.board:
        build_board()
    if a.segments:
        update_segments()
    if a.propose:
        print(bot("roadmap", "propose", "--why", a.propose))
    if a.link:
        link_segments()
    if a.sync:
        sync_items(set(a.sync))
    if a.restore:
        restore_items()
    if a.retire:
        retire_items()
    if a.markdown:
        render_markdown()


if __name__ == "__main__":
    main()
