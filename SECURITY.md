# Security Policy

RAGGuard is a portfolio and research lab, not a production security product. All data in it is synthetic.

## Reporting a vulnerability

Please report security issues privately through GitHub: open the **Security** tab of this repository and choose **Report a vulnerability**. If that option is not shown, contact the maintainer through the LinkedIn profile linked on the GitHub profile page instead of opening a public issue.

Include the command you ran, the mode (`baseline` or `protected`), the backend, and the expected versus actual result.

## In scope

- Retrieval logic in `ragguard/core.py`: tenant and role filtering before retrieval, and source-ID validation.
- Guard logic in `ragguard/core.py`: direct-input screening, suspicious-document quarantine, the synthetic-secret output guard and refusal when there is no evidence.
- The evaluation harness in `ragguard/evaluate.py` where a bug would make a failing case report as passing.

Out of scope: the synthetic corpus contents, the optional local Ollama service itself, and deployments of this CLI as a network service, which the README says not to do.

## Known limits

These are documented, not vulnerabilities. See [Scope and limitations](README.md#scope-and-limitations) in the README for the full list.

- CLI identities are trusted test inputs; there is no authentication.
- The regex injection filter is bypassable, and the output guard only recognises one synthetic token format.
- A valid citation does not prove an answer is factually supported.
