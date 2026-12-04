# TermsGate v2 — live evidence (expiry and unreadable pages)

Rendered from `live/gate_v2_run.json`, written by `scripts/live_run_gate_v2.py` from Studionet chain data. Test-network GEN has no value; all keys are throwaway test keys.

This run proves the TermsGate fix the stewards asked for: an approval no longer stays valid forever. It is cleared when the TermsWatch reading gets too old, and when TermsWatch can no longer read the vendor's terms page.

- Network: studionet
- TermsWatch contract: `0x60D057b825B1D8068CeA05986d3c7d0c9e3cc61c`
- Phase 1 (fresh reading, fixture page added): done before 2026-12-03T21:42:27Z
- Phase 2 (reading older than the gate's limit): done at 2026-12-03T22:41:26Z
- Phase 3 (fixture page removed, TermsWatch reports UNREADABLE): done at 2026-12-04T03:52:08Z

## Transactions

| # | Step | Tx | Consensus | Leader execution | Time (UTC) |
|---|---|---|---|---|---|
| 1 | tw_check_github_fresh | [`0x5c9c713f…b8f37d`](https://explorer-studio.genlayer.com/tx/0x5c9c713f700167c98af86053b11149ce6ca27cae03840946fdf6d94f58b8f37d) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:40:45Z |
| 2 | tw_watch_fixture | [`0xf1ed0374…039790`](https://explorer-studio.genlayer.com/tx/0xf1ed0374c6f92ff092d0ac4510a5ebaf2b4b58ca033660ebdddea356c4039790) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:40:55Z |
| 3 | tw_check_fixture_read | [`0x62eb52bb…9b6bd6`](https://explorer-studio.genlayer.com/tx/0x62eb52bbf46df01149de63de9b883191d0715dde4de35d809e0675ab479b6bd6) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:41:17Z |
| 4 | deploy_gate_1h | [`0x57280f87…27f209`](https://explorer-studio.genlayer.com/tx/0x57280f874532cbb1674531f29e2a19a10903ab8cdf8c6deedac8514ae527f209) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:41:28Z |
| 5 | deploy_gate_30d | [`0xa39de406…ecc6dd`](https://explorer-studio.genlayer.com/tx/0xa39de406067a48973da09e16d4dcf09da76af92a7f1b13f5d7101e3d7decc6dd) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:41:39Z |
| 6 | a_add_vendor_github | [`0xb04833ae…6b0199`](https://explorer-studio.genlayer.com/tx/0xb04833aefede3ee5315a48ad05f047a9b3dcada0ab5b24aff5b824ef046b0199) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:41:49Z |
| 7 | a_review_github_approved | [`0x3119bca0…72710d`](https://explorer-studio.genlayer.com/tx/0x3119bca0391631a2fad06afb3305e47dfb54fb83cd7ab913a5b073a5fa72710d) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:42:00Z |
| 8 | b_add_vendor_fixture | [`0x0826d9f6…c23a0e`](https://explorer-studio.genlayer.com/tx/0x0826d9f6dc7151f2c208ef612457fece64303b01130cd39eb9201608edc23a0e) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:42:13Z |
| 9 | b_review_fixture_approved | [`0x25c3aa57…453c06`](https://explorer-studio.genlayer.com/tx/0x25c3aa573fd8f357c894b463e43ca0daa71a7b0d78abce37bd73bd0de2453c06) | MAJORITY_AGREE | SUCCESS | 2026-12-03T21:42:24Z |
| 10 | a_review_stale_clears_approval | [`0x31406aa7…c844c5`](https://explorer-studio.genlayer.com/tx/0x31406aa7d62402ad2692cc8250487aff6d3908a063a6f57d6e6e7cdcb7c844c5) | MAJORITY_AGREE | SUCCESS | 2026-12-03T22:41:25Z |
| 11 | tw_check_fixture_unreadable | [`0xcdfe65ff…9e71fa`](https://explorer-studio.genlayer.com/tx/0xcdfe65ff7fca859430c66f78fc7fd11898c2d0dac9660f15db451683bb9e71fa) | MAJORITY_AGREE | SUCCESS | 2026-12-04T03:50:31Z |
| 12 | b_review_unreadable_clears_approval | [`0x5f5a7e9a…902723`](https://explorer-studio.genlayer.com/tx/0x5f5a7e9a4d8629915c665aa40e01253a81e865c13341f2f5d276032769902723) | MAJORITY_AGREE | SUCCESS | 2026-12-04T03:52:07Z |

## State read back from the contracts

| Read | Time (UTC) | Value |
|---|---|---|
| tw_github_after_check | 2026-12-03T21:40:46Z | `{"changed_at": "2026-11-28T18:21:09Z", "checks": 2, "clauses": {"AI_TRAINING": "PRESENT", "ARBITRATION": "ABSENT", "AUTO_RENEWAL": "ABSENT", "CLASS_WAIVER": …` |
| tw_fixture_after_check | 2026-12-03T21:41:18Z | `{"changed_at": "2026-12-03T21:40:58Z", "checks": 1, "clauses": {"AI_TRAINING": "ABSENT", "ARBITRATION": "ABSENT", "AUTO_RENEWAL": "ABSENT", "CLASS_WAIVER": "…` |
| a_vendor_after_review | 2026-12-03T21:42:01Z | `{"added_by": "0x17c4ff22CDBa0cb8DaDAA158380c142D169d636E", "approved_version": 1, "id": 1, "name": "GitHub", "reading_at": "2026-12-03T21:38:08Z", "reasons":…` |
| a_is_approved_while_fresh | 2026-12-03T21:42:02Z | `true` |
| a_eligibility_while_fresh | 2026-12-03T21:42:03Z | `{"eligible": true, "reason": "approved and current"}` |
| b_vendor_after_review | 2026-12-03T21:42:24Z | `{"added_by": "0x17c4ff22CDBa0cb8DaDAA158380c142D169d636E", "approved_version": 1, "id": 1, "name": "Harbor Ledger (fixture)", "reading_at": "2026-12-03T21:40…` |
| b_is_approved_while_readable | 2026-12-03T21:42:25Z | `true` |
| b_eligibility_while_readable | 2026-12-03T21:42:27Z | `{"eligible": true, "reason": "approved and current"}` |
| a_vendor_stored_status_before_any_review | 2026-12-03T22:41:13Z | `{"added_by": "0x17c4ff22CDBa0cb8DaDAA158380c142D169d636E", "approved_version": 1, "id": 1, "name": "GitHub", "reading_at": "2026-12-03T21:38:08Z", "reasons":…` |
| a_is_approved_after_expiry_no_review | 2026-12-03T22:41:14Z | `false` |
| a_eligibility_after_expiry_no_review | 2026-12-03T22:41:15Z | `{"eligible": false, "reason": "TermsWatch reading is older than 1 h"}` |
| a_vendor_after_stale_review | 2026-12-03T22:41:26Z | `{"added_by": "0x17c4ff22CDBa0cb8DaDAA158380c142D169d636E", "approved_version": 1, "id": 1, "name": "GitHub", "reading_at": "2026-12-03T21:38:08Z", "reasons":…` |
| a_is_approved_after_stale_review | 2026-12-03T22:41:26Z | `false` |
| b_is_approved_before_unreadable_check | 2026-12-04T03:50:20Z | `true` |
| tw_fixture_after_unreadable_check | 2026-12-04T03:50:33Z | `{"changed_at": "2026-12-03T21:40:58Z", "checks": 2, "clauses": {"AI_TRAINING": "ABSENT", "ARBITRATION": "ABSENT", "AUTO_RENEWAL": "ABSENT", "CLASS_WAIVER": "…` |
| b_vendor_stored_status_before_any_review | 2026-12-04T03:50:33Z | `{"added_by": "0x17c4ff22CDBa0cb8DaDAA158380c142D169d636E", "approved_version": 1, "id": 1, "name": "Harbor Ledger (fixture)", "reading_at": "2026-12-03T21:40…` |
| b_is_approved_after_unreadable_no_review | 2026-12-04T03:50:34Z | `false` |
| b_eligibility_after_unreadable_no_review | 2026-12-04T03:50:35Z | `{"eligible": false, "reason": "TermsWatch's latest check was UNREADABLE"}` |
| b_is_approved_before_unreadable_check | 2026-12-04T03:51:37Z | `false` |
| tw_fixture_after_unreadable_check | 2026-12-04T03:51:38Z | `{"changed_at": "2026-12-03T21:40:58Z", "checks": 2, "clauses": {"AI_TRAINING": "ABSENT", "ARBITRATION": "ABSENT", "AUTO_RENEWAL": "ABSENT", "CLASS_WAIVER": "…` |
| b_vendor_stored_status_before_any_review | 2026-12-04T03:51:39Z | `{"added_by": "0x17c4ff22CDBa0cb8DaDAA158380c142D169d636E", "approved_version": 1, "id": 1, "name": "Harbor Ledger (fixture)", "reading_at": "2026-12-03T21:40…` |
| b_is_approved_after_unreadable_no_review | 2026-12-04T03:51:40Z | `false` |
| b_eligibility_after_unreadable_no_review | 2026-12-04T03:51:41Z | `{"eligible": false, "reason": "TermsWatch's latest check was UNREADABLE"}` |
| b_vendor_after_unreadable_review | 2026-12-04T03:52:07Z | `{"added_by": "0x17c4ff22CDBa0cb8DaDAA158380c142D169d636E", "approved_version": 1, "id": 1, "name": "Harbor Ledger (fixture)", "reading_at": "2026-12-04T03:50…` |
| b_is_approved_after_unreadable_review | 2026-12-04T03:52:08Z | `false` |

## What it shows

1. **Expiry (phase 2):** once the TermsWatch reading was older than the gate's `max_age_h`, `is_approved` returned false straight away, before anyone called `review`, and `review` then cleared the stored approval.
2. **Unreadable page (phase 3):** after the fixture terms page was removed, TermsWatch's check recorded UNREADABLE. `is_approved` returned false and `eligibility` gave the reason "TermsWatch's latest check was UNREADABLE", again before any review; `review` then stored the reason `UNREADABLE` and cleared the approval.
3. Every transaction was decided by validator consensus (see the table above).
