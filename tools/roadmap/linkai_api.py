#!/usr/bin/env python3
"""
Call the Link-AI API with linkai_bot.py's own client and the current bot's credentials, for what its commands do not
cover (editing a work item, renaming a segment). Used by build_roadmap.py.

    python3 tools/roadmap/linkai_api.py METHOD PATH [JSON-BODY]

Prints the response document as JSON (exit 0), or `error <code>` and the problem document (exit 5). A PATCH of a
work item fetches its version first and sends it with the body.
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

BOT = os.environ.get("LINKAI_BOT_SCRIPT", str(Path.home() / ".claudex/skills/linkai-skill/linkai/scripts/linkai_bot.py"))


def main():
    method, path = sys.argv[1].upper(), sys.argv[2]
    body = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
    spec = importlib.util.spec_from_file_location("linkai_bot", BOT)
    lb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lb)

    def run(ctx, _path):
        try:
            kw = {}
            if body is not None:
                kw["body"] = dict(body)
            if method == "PATCH" and path.startswith("/work-items/"):
                kw["body"]["version"] = ctx.bot.call("GET", path, query={"fields": "version"}).document.get("version")
            if method == "POST":
                kw["key"] = lb.new_key()
            print(json.dumps(ctx.bot.call(method, path, **kw).document))
            return 0
        except lb.BotError as failed:
            print("error {}".format(failed.code), json.dumps(failed.problem))
            return 5

    # `work show <id>` sets up the client for the current bot; run the call in its place.
    lb.work_show = run
    return lb.main(["work", "show", "-"])


if __name__ == "__main__":
    sys.exit(main())
