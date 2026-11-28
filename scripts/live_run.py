#!/usr/bin/env python3
"""
Live run of TermsWatch on GenLayer studionet, driven by glkit.LiveRun
(https://github.com/yoyoblair333-wq/glkit). Resumable; every transaction is
recorded in live/run.json and rendered to docs/LIVE_EVIDENCE.md with
`python -m glkit evidence live/run.json docs/LIVE_EVIDENCE.md`.

Phase 1 (this script, no args):
  - deploy TermsWatch
  - watch + check a demo policy we control (v1: courts, no arbitration)
  - watch + check a real, long policy (GitHub Terms of Service)
  - prove the 6-hour rate limit and the URL guard revert on-chain
Phase 2 (`--phase2`, >= 6 h later, after the demo page is changed to v2 with
  arbitration + class waiver): check again -> version 2, changed_since(1).
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.environ.get("GLKIT_PATH", os.path.join(os.path.dirname(ROOT), "glkit")))

from glkit import LiveRun  # noqa: E402

DEMO = "https://yoyoblair333-wq.github.io/termswatch/demo-terms.html"
REAL = "https://docs.github.com/en/site-policy/github-terms/github-terms-of-service"


def main():
    phase2 = "--phase2" in sys.argv
    run = LiveRun(os.path.join(ROOT, "live", "run.json"), roles=["owner", "watcher"],
                  keys_path=os.path.join(ROOT, "live", ".keys.json")).connect()
    tw = run.deploy("deploy_terms_watch", "owner", os.path.join(ROOT, "contracts", "terms_watch.py"))
    if not phase2:
        run.write("watch_demo_policy", "watcher", tw, "watch", [DEMO, "Brightline Notes ToS (demo)"])
        run.write("check_demo_v1", "watcher", tw, "check", [1], fee="llm")
        run.note("demo_after_v1", run.read(tw, "get_watch", [1]))
        run.write("watch_github_tos", "watcher", tw, "watch", [REAL, "GitHub Terms of Service"])
        run.write("check_github_tos", "watcher", tw, "check", [2], fee="llm")
        run.note("github_after_check", run.read(tw, "get_watch", [2]))
        run.note("github_check_detail", run.read(tw, "get_check", [2, 0]))
        run.write("recheck_within_6h_must_revert", "watcher", tw, "check", [1])
        run.write("http_url_must_revert", "watcher", tw, "watch", ["http://example.com/terms", "bad"])
        run.note("clause_arbitration_demo_v1", run.read(tw, "clause", [1, "ARBITRATION"]))
    else:
        run.write("check_demo_v2", "watcher", tw, "check", [1], fee="llm")
        run.note("demo_after_v2", run.read(tw, "get_watch", [1]))
        run.note("demo_version_2", run.read(tw, "get_version", [1, 2]))
        run.note("changed_since_v1", run.read(tw, "changed_since", [1, 1]))
        run.note("clause_arbitration_demo_v2", run.read(tw, "clause", [1, "ARBITRATION"]))
    run.finish()


if __name__ == "__main__":
    main()
