#!/usr/bin/env python3
"""
Live run of TermsGate on GenLayer studionet, gating on the TermsWatch
deployment from scripts/live_run.py. Resumable; every transaction is
recorded in live/gate_run.json and rendered to docs/GATE_LIVE_EVIDENCE.md with
`python -m glkit evidence live/gate_run.json docs/GATE_LIVE_EVIDENCE.md`.

  - deploy TermsGate(policy: no ARBITRATION, no CLASS_WAIVER, reading <= 30 days old)
  - add the two vendors TermsWatch already watches (demo policy = watch 1, GitHub ToS = watch 2)
  - review both: the demo page now carries arbitration + a class waiver -> rejected;
    GitHub's terms carry neither -> approved (is_approved == True)
  - request_check: TermsGate emits a real cross-contract check() to TermsWatch
  - a second gate with a 1-hour freshness rule must refuse the same reading
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.environ.get("GLKIT_PATH", os.path.join(os.path.dirname(ROOT), "glkit")))

from glkit import LiveRun  # noqa: E402

TW = json.load(open(os.path.join(ROOT, "live", "run.json")))["deploy_terms_watch_address"]
POLICY = ["ARBITRATION", "CLASS_WAIVER"]


def main():
    run = LiveRun(os.path.join(ROOT, "live", "gate_run.json"), roles=["owner", "watcher"],
                  keys_path=os.path.join(ROOT, "live", ".keys.json")).connect()
    run.note("terms_watch_address", TW)
    gate = run.deploy("deploy_terms_gate", "owner", os.path.join(ROOT, "contracts", "terms_gate.py"),
                      args=[TW, POLICY, 720])
    run.note("policy", run.read(gate, "get_policy"))

    run.write("add_vendor_demo", "owner", gate, "add_vendor", ["Brightline Notes (demo policy)", 1])
    run.write("add_vendor_github", "owner", gate, "add_vendor", ["GitHub", 2])
    run.write("review_demo_rejected", "owner", gate, "review", [1])
    run.write("review_github_approved", "owner", gate, "review", [2])
    run.note("vendor_demo", run.read(gate, "get_vendor", [1]))
    run.note("vendor_github", run.read(gate, "get_vendor", [2]))
    run.note("is_approved_demo", run.read(gate, "is_approved", [1]))
    run.note("is_approved_github", run.read(gate, "is_approved", [2]))

    strict = run.deploy("deploy_strict_gate_1h", "owner", os.path.join(ROOT, "contracts", "terms_gate.py"),
                        args=[TW, POLICY, 1])
    run.write("strict_add_vendor_github", "owner", strict, "add_vendor", ["GitHub", 2])
    run.write("strict_review_stale_must_revert", "owner", strict, "review", [1])
    run.note("strict_vendor_github", run.read(strict, "get_vendor", [1]))

    run.write("request_check_github_emits_to_terms_watch", "owner", gate, "request_check", [2], fee="llm")
    run.finish()


if __name__ == "__main__":
    main()
