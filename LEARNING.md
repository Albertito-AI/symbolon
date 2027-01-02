# How can a wrong invoice pass a check?

**Symbolon · A 10-minute investigation of two fictional invoices.** Everything here uses non-redeemable TEST units. You can follow the evidence in a browser.

Two invoices arrive with one line each. The quantity is two and the price is 1,500 minor units per item. A colleague says both records passed verification. Would you accept both invoices?

## Work the first case

Open the [first invoice](examples/invoice-valid.json). Multiply `quantity` by `unit_minor` and compare the result with `total_minor`. The unit price and total use the same fictional currency. You should get 3,000. Now find `task-accepted` in the [recorded run](docs/demo/recorded-run.json). The acceptance check passes and the recorded state is `SETTLED`.

## Investigate the second case

1. Repeat the calculation for the [second invoice](examples/invoice-invalid.json). Record the size and direction of any discrepancy.
2. In `task-disputed`, compare `output_matches_delivery`, `invoice_profile_passed` and `contract_state` under `snapshot_integrity`. Explain how all three values can be correct.
3. The ledger contains 20 postings and its balances sum to zero. Which invoice total can you establish from that information alone?

<details>
<summary>Check your explanation</summary>

The second total is 3,999, which exceeds twice the unit price by 999. The verifier can confirm that the stored output matches the delivery. That very agreement preserves the erroneous amount for inspection.

| Question | Recorded answer |
| --- | --- |
| Does the output match the delivery? | `true` |
| Did the invoice pass the profile check? | `false` |
| Where did the dispute end? | `RESOLVED` |

The [demonstration notes](docs/demo/README.md) describe a separate resolver action that refunds the price and returns the bond. The recorded resolution leaves the arithmetic failure visible. A balanced ledger alone establishes neither invoice total.

</details>

## Take the lesson further

Write one sentence for a reviewer who can see only the second evidence bundle. Mention the excess of 999, the failed check and the recorded resolution. Leave the author's identity and the underlying obligation open. The stored example supplies its own checkpoint, so checking against it cannot independently establish who created the record. No real money moved.
