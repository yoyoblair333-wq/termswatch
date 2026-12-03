#!/usr/bin/env python3
"""
Live run of the fail-closed TermsGate on GenLayer studionet, against the
TermsWatch deployment from scripts/live_run.py.

It shows, on chain, that an ALREADY APPROVED vendor becomes ineligible
(a) when its TermsWatch reading passes max_age_h, and
(b) when TermsWatch's latest check of its page is UNREADABLE,
in both cases before anyone calls review(), and that review() then clears
the stored approval instead of reverting.

TermsWatch allows one check per watch every 6 hours, so the run has three
phases, each resumable and recorded in live/gate_v2_run.json:

  python scripts/live_run_gate_v2.py phase1   # deploy, approve two vendors
  python scripts/live_run_gate_v2.py phase2   # >= 61 min later: the 1-hour gate has expired
  python scripts/live_run_gate_v2.py phase3   # >= 6 h later, after the fixture page is removed

Uses genlayer-py >= 0.19 only (it attaches transaction fees). Keys are generated on first run in live/.keys.json
(git-ignored); studionet accounts are funded from the studio faucet.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

from eth_account import Account
from genlayer_py import create_account, create_client
from genlayer_py.chains import studionet

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = os.path.join(ROOT, "live", "gate_v2_run.json")
KEYS = os.path.join(ROOT, "live", ".keys.json")
TW = json.load(open(os.path.join(ROOT, "live", "run.json")))["deploy_terms_watch_address"]
GATE_SRC = open(os.path.join(ROOT, "contracts", "terms_gate.py")).read()
FIXTURE_URL = "https://raw.githubusercontent.com/yoyoblair333-wq/termswatch/main/live/fixtures/gate-test-terms.txt"
POLICY = ["ARBITRATION", "CLASS_WAIVER"]
GITHUB_WATCH = 2


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Run:
    def __init__(self):
        self.d = json.load(open(RUN)) if os.path.exists(RUN) else {"network": "studionet", "terms_watch": TW,
                                                                    "steps": [], "reads": []}
        keys = json.load(open(KEYS)) if os.path.exists(KEYS) else {}
        if "gate_v2_owner" not in keys:
            keys["gate_v2_owner"] = Account.create().key.hex()
            json.dump(keys, open(KEYS, "w"))
        self.acct = create_account(keys["gate_v2_owner"])
        self.c = create_client(chain=studionet, account=self.acct)
        self.d["owner"] = self.acct.address
        if not self.d.get("funded"):
            try:
                self.c.fund_account(self.acct.address, 10 ** 20)
                self.d["funded"] = True
            except Exception as e:  # studionet may not need funding
                self.d["funded"] = "skipped: " + str(e)[:80]
        self.save()

    def save(self):
        json.dump(self.d, open(RUN, "w"), indent=1)

    def done(self, name):
        return next((s for s in self.d["steps"] if s["name"] == name and s.get("ok")), None)

    def _wait(self, h):
        r = self.c.wait_for_transaction_receipt(transaction_hash=h, wait_until="decided",
                                                interval=5000, retries=90, full_transaction=False)
        return r

    def _record(self, name, h, r, extra=None):
        r = dict(r) if not isinstance(r, dict) else r
        step = {"name": name, "tx": h if isinstance(h, str) else h.hex(), "at": now(),
                "status": str(r.get("status_name") or r.get("status")),
                "result": str(r.get("result_name") or r.get("result"))}
        leader = (r.get("consensus_data") or {}).get("leader_receipt")
        leader = leader[0] if isinstance(leader, list) and leader else leader
        if isinstance(leader, dict):
            step["execution"] = str(leader.get("execution_result"))
            res = leader.get("result")
            if res is not None:
                step["leader_result"] = json.loads(json.dumps(res, default=str))
        step["ok"] = step.get("execution") not in ("ERROR", "None") if "execution" in step else True
        if extra:
            step.update(extra)
        self.d["steps"] = [s for s in self.d["steps"] if s["name"] != name] + [step]
        self.save()
        print(name, step["status"], step["result"], step.get("execution"), flush=True)
        return step

    def deploy(self, name, args):
        s = self.done(name)
        if s:
            return s["address"]
        h = self.c.deploy_contract(code=GATE_SRC, args=args, fees=self.c.estimate_transaction_fees())
        r = self._wait(h)
        addr = (r.get("data") or {}).get("contract_address") or r.get("recipient") or r.get("to_address")
        self._record(name, h, r, {"address": addr, "args": args})
        return addr

    def write(self, name, address, fn, args, expect_fail=False):
        s = self.done(name)
        if s:
            return s
        h = self.c.write_contract(address=address, function_name=fn, args=args,
                                  fees=self.c.estimate_transaction_fees())
        r = self._wait(h)
        step = self._record(name, h, r, {"contract": address, "method": fn, "args": args})
        return step

    def read(self, name, address, fn, args=None):
        v = self.c.read_contract(address=address, function_name=fn, args=args or [])
        v = json.loads(json.dumps(v, default=str))
        self.d["reads"].append({"name": name, "at": now(), "contract": address, "method": fn, "args": args or [],
                                "value": v})
        self.save()
        print("read", name, json.dumps(v)[:300], flush=True)
        return v


def phase1(run):
    # A fresh GitHub reading, and a new watch on a fixture page we control.
    run.write("tw_check_github_fresh", TW, "check", [GITHUB_WATCH])
    gh = run.read("tw_github_after_check", TW, "get_watch", [GITHUB_WATCH])
    if not run.d.get("fixture_watch"):
        run.write("tw_watch_fixture", TW, "watch", [FIXTURE_URL, "Harbor Ledger ToS (TermsGate fixture)"])
        run.d["fixture_watch"] = int(run.c.read_contract(address=TW, function_name="watch_of", args=[FIXTURE_URL]))
        run.save()
    fx = run.d["fixture_watch"]
    run.write("tw_check_fixture_read", TW, "check", [fx])
    run.read("tw_fixture_after_check", TW, "get_watch", [fx])

    # Gate A: 1-hour freshness, GitHub. Gate B: 30-day freshness, the fixture page.
    a = run.deploy("deploy_gate_1h", [TW, POLICY, 1])
    b = run.deploy("deploy_gate_30d", [TW, POLICY, 720])
    run.write("a_add_vendor_github", a, "add_vendor", ["GitHub", GITHUB_WATCH])
    run.write("a_review_github_approved", a, "review", [1])
    run.read("a_vendor_after_review", a, "get_vendor", [1])
    run.read("a_is_approved_while_fresh", a, "is_approved", [1])
    run.read("a_eligibility_while_fresh", a, "eligibility", [1])
    run.write("b_add_vendor_fixture", b, "add_vendor", ["Harbor Ledger (fixture)", fx])
    run.write("b_review_fixture_approved", b, "review", [1])
    run.read("b_vendor_after_review", b, "get_vendor", [1])
    run.read("b_is_approved_while_readable", b, "is_approved", [1])
    run.read("b_eligibility_while_readable", b, "eligibility", [1])
    run.d["phase1_done_at"] = now()
    run.d["github_reading_at"] = gh.get("last_check")
    run.save()


def phase2(run):
    """Run at least 61 minutes after the GitHub reading: gate A's approval has expired by itself."""
    a = run.done("deploy_gate_1h")["address"]
    run.read("a_vendor_stored_status_before_any_review", a, "get_vendor", [1])
    run.read("a_is_approved_after_expiry_no_review", a, "is_approved", [1])
    run.read("a_eligibility_after_expiry_no_review", a, "eligibility", [1])
    run.write("a_review_stale_clears_approval", a, "review", [1])
    run.read("a_vendor_after_stale_review", a, "get_vendor", [1])
    run.read("a_is_approved_after_stale_review", a, "is_approved", [1])
    run.d["phase2_done_at"] = now()
    run.save()


def phase3(run):
    """Run at least 6 h after the fixture's READ check, with the fixture page removed from the repo."""
    b = run.done("deploy_gate_30d")["address"]
    fx = run.d["fixture_watch"]
    run.read("b_is_approved_before_unreadable_check", b, "is_approved", [1])
    run.write("tw_check_fixture_unreadable", TW, "check", [fx])
    run.read("tw_fixture_after_unreadable_check", TW, "get_watch", [fx])
    run.read("b_vendor_stored_status_before_any_review", b, "get_vendor", [1])
    run.read("b_is_approved_after_unreadable_no_review", b, "is_approved", [1])
    run.read("b_eligibility_after_unreadable_no_review", b, "eligibility", [1])
    run.write("b_review_unreadable_clears_approval", b, "review", [1])
    run.read("b_vendor_after_unreadable_review", b, "get_vendor", [1])
    run.read("b_is_approved_after_unreadable_review", b, "is_approved", [1])
    run.d["phase3_done_at"] = now()
    run.save()


if __name__ == "__main__":
    {"phase1": phase1, "phase2": phase2, "phase3": phase3}[sys.argv[1]](Run())
