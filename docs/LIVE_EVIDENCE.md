# Live evidence

Rendered by `glkit evidence` from the live-run JSON, which the run script wrote from chain data. Test-network GEN has no value; all keys are throwaway test keys.

Network: Genlayer Studio Network

## Contracts

| Deploy step | Address |
|---|---|
| deploy_terms_watch | [`0x60D057b825B1D8068CeA05986d3c7d0c9e3cc61c`](https://explorer-studio.genlayer.com/address/0x60D057b825B1D8068CeA05986d3c7d0c9e3cc61c) |

## Roles (throwaway keys)

| Role | Address |
|---|---|
| owner | `0xF7B8756774455F13D9e6DCb32D88f5Eaa058B385` |
| watcher | `0xe5f1B584BbA05edc9c1d546655CDb3466Df97b43` |

## Transactions

| # | Step | Tx | Status | Consensus | Leader execution | Votes | Contract error |
|---|---|---|---|---|---|---|---|
| 1 | deploy_terms_watch | [`0x3724f398…3beaf1`](https://explorer-studio.genlayer.com/tx/0x3724f39832e02d3270ef2e9e470bd9c89e74ef36656a02aaadfe05a0543beaf1) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 4, idle 1 |  |
| 2 | watch_demo_policy | [`0x87cb1406…8d7fae`](https://explorer-studio.genlayer.com/tx/0x87cb1406bae716e3be4dffb205fae1a053db03d3e79ae41a4f07b19c958d7fae) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 3 | check_demo_v1 | [`0x801de650…1c2dcc`](https://explorer-studio.genlayer.com/tx/0x801de6503b339d4154249ffc71026becceca758bc2ce93f2963cda9aa21c2dcc) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, disagree 1, idle 1 |  |
| 4 | watch_github_tos | [`0xb91e46fa…d8d7e0`](https://explorer-studio.genlayer.com/tx/0xb91e46faacb2d274facfbcbebc8079ec17fd2c771e768e97606df3213ad8d7e0) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 5 | check_github_tos | [`0x05a58e6b…8e2d0c`](https://explorer-studio.genlayer.com/tx/0x05a58e6bdbe63da6e3477cf383870c0857ad6add67a740d836ee42a3cc8e2d0c) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, disagree 2 |  |
| 6 | recheck_within_6h_must_revert | [`0x5d93fce2…544771`](https://explorer-studio.genlayer.com/tx/0x5d93fce223b2a0dc30b409c59e9958b6eb85c125c9c661e2af601a4623544771) | decided/accepted | MAJORITY_AGREE | ERROR | agree 3, idle 2 | [EXPECTED] one check per 6 h; next after 2026-11-29T00:20:23Z |
| 7 | http_url_must_revert | [`0xedf5823e…cbc0de`](https://explorer-studio.genlayer.com/tx/0xedf5823eb210aaf6f3ac699f127a965b9828c22595c6adf73607c05727cbc0de) | decided/accepted | MAJORITY_AGREE | ERROR | agree 3, idle 2 | [EXPECTED] url must be https://host/path with no port, credentials or fragment |
| 8 | check_demo_v2 | [`0xbfa36030…794c23`](https://explorer-studio.genlayer.com/tx/0xbfa360302a69b2a72d88da8bf544de16168974e9c1bd236138cf545593794c23) | decided/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |

## State read back from the contracts

### demo_after_v1

```json
{
 "changed_at": "2026-11-28T18:20:23Z",
 "checks": 1,
 "clauses": {
  "AI_TRAINING": "ABSENT",
  "ARBITRATION": "ABSENT",
  "AUTO_RENEWAL": "ABSENT",
  "CLASS_WAIVER": "ABSENT",
  "DATA_SALE": "ABSENT",
  "LIABILITY_CAP": "PRESENT",
  "TERMINATION_AT_WILL": "ABSENT",
  "UNILATERAL_CHANGE": "PRESENT"
 },
 "created_at": "2026-11-28T18:20:12Z",
 "creator": "0xe5f1B584BbA05edc9c1d546655CDb3466Df97b43",
 "id": 1,
 "last_check": "2026-11-28T18:20:23Z",
 "last_status": "READ",
 "name": "Brightline Notes ToS (demo)",
 "url": "https://yoyoblair333-wq.github.io/termswatch/demo-terms.html",
 "versions": 1
}
```

### github_after_check

```json
{
 "changed_at": "2026-11-28T18:21:09Z",
 "checks": 1,
 "clauses": {
  "AI_TRAINING": "PRESENT",
  "ARBITRATION": "ABSENT",
  "AUTO_RENEWAL": "ABSENT",
  "CLASS_WAIVER": "ABSENT",
  "DATA_SALE": "ABSENT",
  "LIABILITY_CAP": "PRESENT",
  "TERMINATION_AT_WILL": "ABSENT",
  "UNILATERAL_CHANGE": "PRESENT"
 },
 "created_at": "2026-11-28T18:20:57Z",
 "creator": "0xe5f1B584BbA05edc9c1d546655CDb3466Df97b43",
 "id": 2,
 "last_check": "2026-11-28T18:21:09Z",
 "last_status": "READ",
 "name": "GitHub Terms of Service",
 "url": "https://docs.github.com/en/site-policy/github-terms/github-terms-of-service",
 "versions": 1
}
```

### github_check_detail

```json
{
 "at": "2026-11-28T18:21:09Z",
 "changed": [
  "ARBITRATION",
  "CLASS_WAIVER",
  "AUTO_RENEWAL",
  "DATA_SALE",
  "AI_TRAINING",
  "UNILATERAL_CHANGE",
  "LIABILITY_CAP",
  "TERMINATION_AT_WILL"
 ],
 "detail": {
  "chars": 45851,
  "quotes": {
   "AI_TRAINING": "including by training AI Features, and for the purpose of training, developing, and improving artificial intelligence and machine learning models and technologies of our Affiliates.",
   "LIABILITY_CAP": "We will not be liable for damages or losses arising from your use or inability to use the service or otherwise arising under this agreement.",
   "UNILATERAL_CHANGE": "We reserve the right, at our sole discretion, to amend these Terms of Service at any time"
  }
 },
 "record": {
  "clauses": {
   "AI_TRAINING": "PRESENT",
   "ARBITRATION": "ABSENT",
   "AUTO_RENEWAL": "ABSENT",
   "CLASS_WAIVER": "ABSENT",
   "DATA_SALE": "ABSENT",
   "LIABILITY_CAP": "PRESENT",
   "TERMINATION_AT_WILL": "ABSENT",
   "UNILATERAL_CHANGE": "PRESENT"
  },
  "status": "READ"
 }
}
```

### clause_arbitration_demo_v1

```json
"ABSENT"
```

### demo_after_v2

```json
{
 "changed_at": "2026-11-29T00:47:21Z",
 "checks": 2,
 "clauses": {
  "AI_TRAINING": "ABSENT",
  "ARBITRATION": "PRESENT",
  "AUTO_RENEWAL": "ABSENT",
  "CLASS_WAIVER": "PRESENT",
  "DATA_SALE": "ABSENT",
  "LIABILITY_CAP": "PRESENT",
  "TERMINATION_AT_WILL": "ABSENT",
  "UNILATERAL_CHANGE": "PRESENT"
 },
 "created_at": "2026-11-28T18:20:12Z",
 "creator": "0xe5f1B584BbA05edc9c1d546655CDb3466Df97b43",
 "id": 1,
 "last_check": "2026-11-29T00:47:21Z",
 "last_status": "READ",
 "name": "Brightline Notes ToS (demo)",
 "url": "https://yoyoblair333-wq.github.io/termswatch/demo-terms.html",
 "versions": 2
}
```

### demo_version_2

```json
{
 "at": "2026-11-29T00:47:21Z",
 "changed": [
  "ARBITRATION",
  "CLASS_WAIVER"
 ],
 "clauses": {
  "AI_TRAINING": "ABSENT",
  "ARBITRATION": "PRESENT",
  "AUTO_RENEWAL": "ABSENT",
  "CLASS_WAIVER": "PRESENT",
  "DATA_SALE": "ABSENT",
  "LIABILITY_CAP": "PRESENT",
  "TERMINATION_AT_WILL": "ABSENT",
  "UNILATERAL_CHANGE": "PRESENT"
 },
 "quotes": {
  "ARBITRATION": "Any dispute between you and Brightline Notes will be resolved by binding individual arbitration, and not in court.",
  "CLASS_WAIVER": "You and Brightline Notes each waive the right to bring or participate in a class action, class arbitration or other representative proceeding.",
  "LIABILITY_CAP": "in no event will Brightline Notes be liable for any indirect, incidental or consequential damages.",
  "UNILATERAL_CHANGE": "We may modify these Terms at any time by posting the revised version on this page."
 }
}
```

### changed_since_v1

```json
[
 "ARBITRATION",
 "CLASS_WAIVER"
]
```

### clause_arbitration_demo_v2

```json
"PRESENT"
```

Run finished at 2026-11-29T00:47:45Z.
