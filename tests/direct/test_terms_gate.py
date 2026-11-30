"""
Direct-mode tests for contracts/terms_gate.py.

Direct mode has no second contract runtime, so TermsGate's cross-contract
calls are answered by a gl_call hook: CallContract returns canned TermsWatch
view results (get_watch / changed_since), PostMessage calls are recorded.
"""

from pathlib import Path

import pytest

from conftest import set_tx_time

ROOT = Path(__file__).resolve().parents[2]
GATE = str(ROOT / "contracts" / "terms_gate.py")
TW = "0x" + "22" * 20
NOW = "2026-11-29T12:00:00Z"

CLAUSES = ["ARBITRATION", "CLASS_WAIVER", "AUTO_RENEWAL", "DATA_SALE", "AI_TRAINING",
           "UNILATERAL_CHANGE", "LIABILITY_CAP", "TERMINATION_AT_WILL"]


def clauses(**present):
    out = {c: "ABSENT" for c in CLAUSES}
    out.update(present)
    return out


def watch(versions=1, status="READ", last="2026-11-29T10:00:00Z", **labels):
    return {"id": 7, "versions": versions, "last_status": status, "last_check": last,
            "clauses": clauses(**labels) if versions else {}}


@pytest.fixture
def gate(direct_vm, direct_deploy, direct_alice):
    direct_vm.sender = direct_alice
    g = direct_deploy(GATE, TW, ["ARBITRATION", "class_waiver"], 48)
    set_tx_time(direct_vm, NOW)
    calls = {"view": [], "post": [], "get_watch": watch(), "changed_since": []}
    from genlayer.py import calldata

    def hook(vm, request):
        if "CallContract" in request:
            cd = request["CallContract"]["calldata"]
            calls["view"].append(cd)
            return bytes([0]) + calldata.encode(calls[cd["method"]])
        if "PostMessage" in request:
            calls["post"].append(request["PostMessage"])
            return {"ok": None}
        return None
    direct_vm._gl_call_hook = hook
    return g, calls


def test_policy_normalised(gate):
    g, _ = gate
    p = g.get_policy()
    assert p["terms_watch"] == TW and p["forbidden"] == ["ARBITRATION", "CLASS_WAIVER"]
    assert p["max_age_h"] == 48 and p["vendors"] == 0


def test_approve_clean_terms(gate):
    g, calls = gate
    vid = g.add_vendor("Acme Hosting", 7)
    assert g.get_vendor(vid)["status"] == "pending" and g.is_approved(vid) is False
    out = g.review(vid)
    assert out["status"] == "approved" and out["approved_version"] == 1 and out["reasons"] == []
    assert out["reading_at"] == "2026-11-29T10:00:00Z" and out["reviewed_at"] == NOW
    assert g.is_approved(vid) is True
    assert calls["view"][-1] == {"method": "get_watch", "args": [7]}


def test_reject_forbidden_clause(gate):
    g, calls = gate
    calls["get_watch"] = watch(ARBITRATION="PRESENT", LIABILITY_CAP="PRESENT")
    vid = g.add_vendor("Lockin SaaS", 7)
    out = g.review(vid)
    # LIABILITY_CAP is present but not in this policy: only ARBITRATION counts.
    assert out["status"] == "rejected" and out["reasons"] == ["ARBITRATION"]
    assert g.is_approved(vid) is False


def test_unclear_goes_to_human(gate):
    g, calls = gate
    calls["get_watch"] = watch(CLASS_WAIVER="UNCLEAR")
    vid = g.add_vendor("Vague Co", 7)
    out = g.review(vid)
    assert out["status"] == "needs_human" and out["reasons"] == ["CLASS_WAIVER"]
    assert g.is_approved(vid) is False


def test_revoked_when_terms_change(gate):
    g, calls = gate
    vid = g.add_vendor("Brightline Notes", 7)
    assert g.review(vid)["status"] == "approved"
    calls["get_watch"] = watch(versions=2, last="2026-11-29T11:00:00Z", ARBITRATION="PRESENT", CLASS_WAIVER="PRESENT")
    calls["changed_since"] = ["ARBITRATION", "CLASS_WAIVER"]
    out = g.review(vid)
    assert out["status"] == "revoked" and out["reasons"] == ["ARBITRATION", "CLASS_WAIVER"]
    assert out["approved_version"] == 1          # still shows what the approval was pinned to
    assert calls["view"][-1] == {"method": "changed_since", "args": [7, 1]}
    assert g.is_approved(vid) is False


def test_reapproved_after_fix(gate):
    g, calls = gate
    calls["get_watch"] = watch(ARBITRATION="PRESENT")
    vid = g.add_vendor("Fixer Inc", 7)
    assert g.review(vid)["status"] == "rejected"
    calls["get_watch"] = watch(versions=2, last="2026-11-29T11:30:00Z")
    out = g.review(vid)
    assert out["status"] == "approved" and out["approved_version"] == 2


@pytest.mark.parametrize("w,msg", [
    (watch(versions=0, last=""), "has not read this page"),
    (watch(status="UNREADABLE"), "UNREADABLE"),
    (watch(last="2026-11-26T11:59:59Z"), "older than 48 h"),
])
def test_review_refuses_bad_readings(direct_vm, gate, w, msg):
    g, calls = gate
    calls["get_watch"] = w
    vid = g.add_vendor("Stale Co", 7)
    with direct_vm.expect_revert(msg):
        g.review(vid)
    assert g.get_vendor(vid)["status"] == "pending"


def test_request_check_emits_to_terms_watch(gate):
    g, calls = gate
    vid = g.add_vendor("Acme Hosting", 7)
    g.request_check(vid)
    assert len(calls["post"]) == 1
    assert calls["post"][0]["calldata"] == {"method": "check", "args": [7]}


@pytest.mark.parametrize("args,msg", [(("", 1), "name must be"), (("x" * 81, 1), "name must be"),
                                      (("ok", 0), "watch_id must be"), (("ok", True), "watch_id must be")])
def test_add_vendor_bounds(direct_vm, gate, args, msg):
    g, _ = gate
    with direct_vm.expect_revert(msg):
        g.add_vendor(*args)


def test_unknown_vendor(direct_vm, gate):
    g, _ = gate
    with direct_vm.expect_revert("vendor not found"):
        g.is_approved(3)


@pytest.mark.parametrize("args,msg", [((TW, []), "at least one"), ((TW, ["NOPE"]), "unknown clause"),
                                      ((TW, ["ARBITRATION"], 0), "max_age_h"), ((TW, ["ARBITRATION"], 10**6), "max_age_h")])
def test_deploy_bounds(direct_vm, direct_deploy, direct_alice, args, msg):
    direct_vm.sender = direct_alice
    with direct_vm.expect_revert(msg):
        direct_deploy(GATE, *args)


def test_list_vendors(gate):
    g, _ = gate
    g.add_vendor("A", 1)
    g.add_vendor("B", 2)
    assert [v["name"] for v in g.list_vendors()] == ["A", "B"]
