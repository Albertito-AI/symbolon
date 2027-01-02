# Symbolon · Reproducibility exercise

**An invoice adds up but refers to a different agreement. Can it pass validation?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/symbolon/tree/c324ffcecb2b834ddcf9a652757ea702394be230). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Compare the contract identifier, currency and line amounts independently. Change just one identifier in an otherwise balanced example.

**Boundary of the conclusion**
Correct arithmetic cannot settle the contractual question.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/symbolon/blob/c324ffcecb2b834ddcf9a652757ea702394be230/README.md)
- [docs/architecture.md](https://github.com/Albertito-AI/symbolon/blob/c324ffcecb2b834ddcf9a652757ea702394be230/docs/architecture.md)
- [docs/conformance-matrix.md](https://github.com/Albertito-AI/symbolon/blob/c324ffcecb2b834ddcf9a652757ea702394be230/docs/conformance-matrix.md)
- [docs/validation.md](https://github.com/Albertito-AI/symbolon/blob/c324ffcecb2b834ddcf9a652757ea702394be230/docs/validation.md)

## Compare the workflow

Check the same synthetic invoices for arithmetic consistency and a mismatched order identifier.

Use [EN 16931 validation artefacts](https://github.com/ConnectingEurope/eInvoicing-EN16931) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Arithmetic discrepancies identified and incorrectly accepted mismatches.
- **Scope** Score checks requiring an external contract separately from invoice-format validation.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
65f85fc555bdc6289331bc0e35e228fda6cf6e96271b54b1660b2a51d242ae49  README.md
f087ddfbcc567b3d7aa6e5e13b166e8cda546481f9366692506eea517307798a  docs/architecture.md
a9cc83b421def60af1d01fc69c3c138f60a8a9fbb40b8fae2e507493a5c3c022  docs/conformance-matrix.md
c2e8d11b8d0a41953c4f61a4d16d58295c58a7f14b40d2d1bdae6fc1f2d4c668  docs/validation.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
