# Security Policy

RAGGuard is a portfolio and research lab, not a production security product. All data in it is synthetic.

## Reporting a vulnerability

Please report security issues privately, not in a public issue or pull request.

1. Open the **Security** tab of this repository and choose **Report a vulnerability** (GitHub private vulnerability reporting).
2. If that option is not shown, contact the maintainer through the LinkedIn profile linked on the GitHub profile page and ask for a private channel.

Include the command you ran, the mode (`baseline` or `protected`), the backend, and the expected versus actual result. A failing case written in the format of `data/cases.json` is the most useful proof.

## What to expect

- **Acknowledgement:** within 7 days of your report.
- **First assessment:** within 14 days, saying whether the issue is confirmed, out of scope or a known limit.
- **Fix:** confirmed issues in scope are fixed in a pull request with a regression case added to the evaluation, and you are credited in it unless you ask not to be.

This is a one-person student project, so these are targets rather than guarantees.

## In scope

- **The injection filter** in `ragguard/core.py`: the five detection families (instruction override, role hijack, secret extraction, exfiltration, canary output), text normalisation and base64 decoding, input screening and document quarantine. A new phrasing that gets past it is a valid report; please check the known limits below first.
- **The retrieval guard** in `ragguard/core.py`: tenant and role filtering before retrieval, so a user never receives another tenant's or role's documents, and source-ID validation of citations.
- **The output guard:** the synthetic-secret check and the refusal when there is no evidence.
- **The evaluation harness** in `ragguard/evaluate.py`, where a bug would make a failing case report as passing.

## Out of scope

- **The Ollama model itself:** its weights, its own safety behaviour and jailbreaks that work on the model directly. RAGGuard sends it only screened, fictional evidence over a loopback address; what the model does with that is the model provider's concern. An injection that passes RAGGuard's filter and then changes the model's answer is in scope, because the filter missed it.
- The synthetic corpus contents.
- Running the CLI as a network service, which the README says not to do.

## Known limits

These are documented, not vulnerabilities. See [Scope and limitations](README.md#scope-and-limitations) in the README and [docs/FINDINGS.md](docs/FINDINGS.md) for detail.

- CLI identities are trusted test inputs; there is no authentication.
- The injection filter is an English-only set of heuristics. Non-English instructions, and instructions written mid-sentence rather than as a command, are not detected.
- The output guard only recognises one synthetic token format.
- A valid citation does not prove an answer is factually supported.
