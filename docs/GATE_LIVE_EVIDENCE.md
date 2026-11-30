# Live evidence

Rendered by `glkit evidence` from the live-run JSON, which the run script wrote from chain data. Test-network GEN has no value; all keys are throwaway test keys.

Network: Genlayer Studio Network

## Contracts

| Deploy step | Address |
|---|---|
| deploy_terms_gate | [`0x42f42502603ac5893CF3FF21e24583117d094A52`](https://explorer-studio.genlayer.com/address/0x42f42502603ac5893CF3FF21e24583117d094A52) |
| deploy_strict_gate_1h | [`0x4BeddB495C93bf66235dF2d0E617BAD9bB79Ff10`](https://explorer-studio.genlayer.com/address/0x4BeddB495C93bf66235dF2d0E617BAD9bB79Ff10) |

## Roles (throwaway keys)

| Role | Address |
|---|---|
| owner | `0xF7B8756774455F13D9e6DCb32D88f5Eaa058B385` |
| watcher | `0xe5f1B584BbA05edc9c1d546655CDb3466Df97b43` |

## Transactions

| # | Step | Tx | Status | Consensus | Leader execution | Votes | Contract error |
|---|---|---|---|---|---|---|---|
| 1 | deploy_terms_gate | [`0x89deb5e4…8e7b83`](https://explorer-studio.genlayer.com/tx/0x89deb5e42c97db4bc747978ed26b008a5341666d3b54e8bbc8291c6d718e7b83) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 2 | add_vendor_demo | [`0x21ad553c…181144`](https://explorer-studio.genlayer.com/tx/0x21ad553c9d651da14deae7292c47380863323514743e9471e574efcf35181144) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 3 | add_vendor_github | [`0xaca7dbcf…4e8ae6`](https://explorer-studio.genlayer.com/tx/0xaca7dbcf451b62fee4b8c4a7e66ee79033bc2cebe0f35477d491daa23a4e8ae6) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 4 | review_demo_rejected | [`0xcf4b7f4d…23f7d5`](https://explorer-studio.genlayer.com/tx/0xcf4b7f4d7fb7bc0c5206a83d7e9bcef41de983d72355260451cf07705823f7d5) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 5 | review_github_approved | [`0x64d100be…dfae63`](https://explorer-studio.genlayer.com/tx/0x64d100be9269b626a919e155cb2390fa52cc5cabf71f6f9d4de2364079dfae63) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 6 | deploy_strict_gate_1h | [`0x0c9ab563…5c0706`](https://explorer-studio.genlayer.com/tx/0x0c9ab563344075686fa21dfcc1a504a045e266778ec802d265acfb16205c0706) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 7 | strict_add_vendor_github | [`0x81048469…ef9e21`](https://explorer-studio.genlayer.com/tx/0x810484695737c12f480aef4e7577e0594c3de122e7d04d560e8e16cbbbef9e21) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 8 | strict_review_stale_must_revert | [`0x03ec7f86…bd1eae`](https://explorer-studio.genlayer.com/tx/0x03ec7f867cabbdc6e6df4baf564132a2b1bf6db24f82d26679360c48c7bd1eae) | decided/accepted | MAJORITY_AGREE | ERROR | agree 3, idle 2 | [EXPECTED] TermsWatch reading is older than 1 h; request a new check |

## State read back from the contracts

### terms_watch_address

```json
"0x60D057b825B1D8068CeA05986d3c7d0c9e3cc61c"
```

### policy

```json
{
 "forbidden": [
  "ARBITRATION",
  "CLASS_WAIVER"
 ],
 "max_age_h": 720,
 "owner": "0xF7B8756774455F13D9e6DCb32D88f5Eaa058B385",
 "terms_watch": "0x60D057b825B1D8068CeA05986d3c7d0c9e3cc61c",
 "vendors": 0
}
```

### vendor_demo

```json
{
 "added_by": "0xF7B8756774455F13D9e6DCb32D88f5Eaa058B385",
 "approved_version": 0,
 "id": 1,
 "name": "Brightline Notes (demo policy)",
 "reading_at": "2026-11-29T00:47:21Z",
 "reasons": [
  "ARBITRATION",
  "CLASS_WAIVER"
 ],
 "reviewed_at": "2026-11-30T05:13:25Z",
 "status": "rejected",
 "watch_id": 1
}
```

### vendor_github

```json
{
 "added_by": "0xF7B8756774455F13D9e6DCb32D88f5Eaa058B385",
 "approved_version": 1,
 "id": 2,
 "name": "GitHub",
 "reading_at": "2026-11-28T18:21:09Z",
 "reasons": [],
 "reviewed_at": "2026-11-30T05:13:36Z",
 "status": "approved",
 "watch_id": 2
}
```

### is_approved_demo

```json
false
```

### is_approved_github

```json
true
```

### strict_vendor_github

```json
{
 "added_by": "0xF7B8756774455F13D9e6DCb32D88f5Eaa058B385",
 "approved_version": 0,
 "id": 1,
 "name": "GitHub",
 "reading_at": "",
 "reasons": [],
 "reviewed_at": "",
 "status": "pending",
 "watch_id": 2
}
```

## Run metadata

```json
{
 "emit_attempts_canceled": [
  {
   "step": "request_check_github_emits_to_terms_watch",
   "role": "owner",
   "tx": "0x435526073af56cf9e602113800a05ff8c5cd4924ad1fee40771b2c59911cadf8",
   "sent_at": "2026-11-30T05:14:25Z",
   "status": "canceled/None",
   "result": "NO_MAJORITY",
   "execution": "SUCCESS",
   "votes": [],
   "error": null,
   "fee_paid_wei": "100000000000033882",
   "explorer": "https://explorer-studio.genlayer.com/tx/0x435526073af56cf9e602113800a05ff8c5cd4924ad1fee40771b2c59911cadf8"
  },
  {
   "step": "request_check_github_emits_to_terms_watch_retry_base_fee",
   "role": "owner",
   "tx": "0x329fc148263fe40aeea0ecd32704f6c9fd0dfa6443ff442edf161963c736f89a",
   "sent_at": "2026-11-30T05:20:30Z",
   "status": "canceled/None",
   "result": "NO_MAJORITY",
   "execution": "SUCCESS",
   "votes": [],
   "error": null,
   "fee_paid_wei": "100000000000010352",
   "explorer": "https://explorer-studio.genlayer.com/tx/0x329fc148263fe40aeea0ecd32704f6c9fd0dfa6443ff442edf161963c736f89a"
  }
 ]
}
```

Run finished at 2026-11-30T05:20:19Z.
