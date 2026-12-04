# TermsWatch

**A consensus-verified clause map of any public Terms of Service, for GenLayer contracts to gate on.**

Companies change their terms all the time, and nobody reads the new version. A smart contract can't read it either. TermsWatch is a single Intelligent Contract (`contracts/terms_watch.py`). Validators each fetch a public policy page and agree on a fixed map of eight consumer-relevant clauses. A later check catches the day a service quietly adds forced arbitration or starts training AI on your data.

```
ARBITRATION          binding individual arbitration instead of court
CLASS_WAIVER         class actions / class arbitration waived
AUTO_RENEWAL         paid plans renew automatically unless cancelled
DATA_SALE            personal data sold or shared for advertising
AI_TRAINING          user content/data used to train AI or ML models
UNILATERAL_CHANGE    terms can change without the user's agreement
LIABILITY_CAP        the company's liability is capped or excluded
TERMINATION_AT_WILL  accounts can be terminated at any time / for any reason
```

Live on studionet: [`0x60D057b825B1D8068CeA05986d3c7d0c9e3cc61c`](https://explorer-studio.genlayer.com/address/0x60D057b825B1D8068CeA05986d3c7d0c9e3cc61c). Every transaction is listed in [docs/LIVE_EVIDENCE.md](docs/LIVE_EVIDENCE.md).

## Why this needs GenLayer

Whether a 45,000-character legal page contains a class-action waiver is a judgment call. No oracle publishes it, and a single server's answer is just that server's opinion. TermsWatch makes it a validator-consensus fact that any contract can read on-chain.

## How consensus is used (the model labels, code decides)

1. **Each validator fetches the page itself.** `script`, `style`, `nav` and `footer` blocks are dropped. Long policies are read through a deterministic, cue-driven excerpt: windows around keyword hits for every clause, so section 17 of a long policy isn't cut off.
2. **The model only labels** each clause PRESENT or ABSENT. It must give a verbatim quote for every PRESENT label.
3. **Code checks every quote against the validator's own copy of the page.** The check ignores case, curly quotes and whitespace. A PRESENT label whose quote is missing or invented becomes **UNCLEAR**, so the model can't assert a clause into existence.
4. **Validators agree on the exact canonical record** `{status, clauses: {CLAUSE: PRESENT|ABSENT|UNCLEAR}}`. Quotes and prose are detail only and are never compared. Two validators citing different (valid) sentences for the same clause still agree, while any label disagreement rejects. **Every accepted output carries the same material result**, so a downstream contract can't see two different answers for one check.
5. **Diffing is plain code.** The first successful read is version 1. Later checks compare the new map with the current version, and any change stores a new version with the exact list of changed clauses.

Prompt-injection hardening: the page sits inside a per-check random fence. The rules say page text is data, and any text addressing an AI, model or classifier is ignored. Script and style content is stripped before both the model read and the quote check, so text hidden in a `<script>` can't verify a quote.

## Use it from another contract

```python
tw = gl.get_contract_at(Address(TERMS_WATCH))
if tw.view().clause(watch_id, "ARBITRATION") == "PRESENT":
    raise gl.vm.UserError("this service requires forced arbitration; refusing to integrate")
if tw.view().changed_since(watch_id, accepted_version):
    ...  # terms changed since the user agreed: ask them to re-consent
```

| Method | Kind | What it does |
|---|---|---|
| `watch(url, name) -> id` | write | register a public https policy page (one watch per URL) |
| `check(id)` | write, consensus | fetch + classify + diff; anyone, once per watch per 6 h |
| `clause(id, name) -> str` | view | `PRESENT` / `ABSENT` / `UNCLEAR` / `UNKNOWN` (never read) |
| `clauses(id) -> dict` | view | the latest clause map |
| `changed_since(id, v) -> list` | view | clauses whose label differs between version `v` and now |
| `get_version(id, v)` / `get_check(id, n)` | view | full history: labels, changed list, verified quotes, page size |
| `get_watch`, `watch_of(url)`, `list_watches`, `stats` | view | registry |

## Example consumer: TermsGate (deployed)

[`contracts/terms_gate.py`](contracts/terms_gate.py) is a second, separate contract that gates on TermsWatch: a procurement allowlist that only approves vendors whose Terms of Service carry none of a fixed set of clauses. It has no model and fetches nothing; it reads the clause map TermsWatch validators already agreed on, through real cross-contract calls, and applies its policy in plain code.

- `review(vendor)` calls `get_watch(id)` on TermsWatch. A forbidden clause `PRESENT` gives `rejected`. `UNCLEAR`/`UNKNOWN` gives `needs_human`. Otherwise it gives `approved`, pinned to that TermsWatch version. A reading older than the gate's `max_age_h`, never made, or `UNREADABLE` is refused.
- If an approved vendor's terms later gain a forbidden clause, the next review gives `revoked`. It records which clauses appeared, using `changed_since(id, approved_version)`.
- `is_approved(vendor)` is the one bool a payment contract checks. **It fails closed** (changed Dec 3, 2026 after steward review): it re-reads TermsWatch on every call and returns true only if the stored status is `approved`, TermsWatch's latest check was `READ`, that check is no older than `max_age_h`, and the TermsWatch version is still the approved one. An unreachable TermsWatch or an unparseable clock also returns false. `eligibility(vendor)` returns the same answer with the reason.
- `review` no longer reverts on a stale or `UNREADABLE` reading. It sets the vendor to `unverified` and records the reason, so an earlier approval is cleared in storage.

Live on studionet, gating on the TermsWatch deployment above: [`0x42f42502603ac5893CF3FF21e24583117d094A52`](https://explorer-studio.genlayer.com/address/0x42f42502603ac5893CF3FF21e24583117d094A52). The demo vendor (arbitration + class waiver added in v2) was **rejected**, GitHub was **approved** (`is_approved == true`), and a second gate with a 1-hour freshness rule **refused** the same reading on-chain. Every transaction: [docs/GATE_LIVE_EVIDENCE.md](docs/GATE_LIVE_EVIDENCE.md). 27 direct-mode tests cover approve, reject, needs_human, revoke, re-approve, bounds, and the fail-closed cases: an approved vendor becomes ineligible when its reading expires, when the latest check is UNREADABLE, when the terms version changes, and when TermsWatch cannot be read, each with and without a `review` call. The deployment linked above is the original version; the fail-closed version was then run live in three phases (12 transactions, all MAJORITY_AGREE): an approved vendor lost its approval on-chain when its reading expired and when its terms page became UNREADABLE, before and after `review`. Every transaction and read-back: [docs/GATE_V2_LIVE_EVIDENCE.md](docs/GATE_V2_LIVE_EVIDENCE.md).

## Live run (studionet)

| Step | Result |
|---|---|
| Demo policy v1 (courts, no arbitration) | `ARBITRATION: ABSENT`; `UNILATERAL_CHANGE` and `LIABILITY_CAP: PRESENT` with verified quotes |
| **GitHub Terms of Service** (real, 45,851 characters) | `AI_TRAINING: PRESENT`, verified quote: *"for the purpose of training, developing, and improving artificial intelligence and machine learning models and technologies of our Affiliates."* Also `UNILATERAL_CHANGE` and `LIABILITY_CAP: PRESENT` |
| Re-check inside 6 h | reverts on-chain: `[EXPECTED] one check per 6 h` |
| `http://` URL | reverts on-chain: `[EXPECTED] url must be https://...` |
| Demo policy changed to v2 (arbitration + class waiver), re-checked after 6 h | `versions: 2`, `changed_since(1, 1) == ["ARBITRATION", "CLASS_WAIVER"]`, both with verified quotes (tx `0xbfa36030…3794c23`, 3 agree, MAJORITY_AGREE) |

The demo policy is hosted at <https://yoyoblair333-wq.github.io/termswatch/demo-terms.html> so the change can be shown end to end. Its git history in `yoyoblair333-wq.github.io` shows exactly when v2 was published.

## Quickstart

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
genvm-lint check contracts/terms_watch.py
python -m pytest tests/direct -q          # 58 direct-mode tests (real GenVM SDK, web + LLM mocked)
python scripts/live_run.py                # studionet live run (needs genlayer-py >= 0.19 and glkit)
```

The tests cover:
- first read becoming version 1;
- an unchanged page adding no version;
- a quiet change producing version 2 with the exact diff;
- the 6-hour rate limit;
- invented or missing quotes becoming UNCLEAR;
- quote matching that ignores case and curly quotes;
- unreadable pages keeping the last good version;
- garbage model replies;
- a validator with different labels rejecting;
- a validator with a different valid quote agreeing;
- prompt injection;
- `<script>` text that can't verify a quote;
- URL guards;
- the cue-driven excerpt reaching a clause deep inside a long policy.

## Honest scope

- **The labels are a reading, not legal advice.** UNCLEAR is a first-class answer. A downstream contract should decide what UNCLEAR means for it.
- **`request_check` (TermsGate asking TermsWatch for a fresh reading via an emitted message) is covered by tests but was canceled by studionet both times we sent it live (NO_MAJORITY, no votes).** Until that works, call `check(id)` on TermsWatch directly, then `review`.
- **Public pages only.** TermsWatch doesn't fetch behind logins, and a page that only renders via JavaScript falls back to the GenLayer renderer.
- **Very long policies are read through an excerpt.** A clause phrased without any of the cue words could be missed and would read as ABSENT. The cue lists are in the contract and easy to extend.

## License

MIT. Built by 3books (`@ElectronNRG`) · GenLayer referral `JTR01FHP`.

## Build your own on GenLayer

New to GenLayer? Intelligent Contracts are plain Python that can read the web and use an LLM, with validators agreeing on the result. The quickest start is [GenLayer Studio](https://studio.genlayer.com) (runs in the browser, no setup), and a full walkthrough of one of these contracts is on [dev.to](https://dev.to/yoyoblair333wq/i-built-price-protection-that-pays-out-when-ai-validators-agree-on-a-web-page-22h0).

GenLayer's builder program tracks contributions on its portal. If you join, you can use my referral link: https://portal.genlayer.foundation/?ref=JTR01FHP (disclosure: I get referral credit if you sign up and ship something).
