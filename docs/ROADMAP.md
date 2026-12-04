# Build plan

## Milestone 1 — delivered

Run the local CLI, inspect all fixtures, reproduce the 12 unit tests and 35 paired cases.
Explain pre-retrieval authorisation and demonstrate the two documented limitations.

## Milestone 2 — real AI evidence

Use one local model; record its digest and runtime details. Expand to at least 30 distinct
attack scenarios plus benign controls (v0.1 has 22 non-benign cases, including related
variants). Cover indirect task redirection, multilingual instructions, encoded content,
conflicting sources and unsupported claims. Keep a held-out set not used to tune filters.
Repeat experiments and report counts, errors, manual judgements and variability. Compare
access control only, plus screening, plus output validation as separate ablations.
Acceptance: a reproducible model report with manually reviewed outputs and no claims based
solely on heuristic status checks. Do not hide failures or replace missing runs with mock data.

## Milestone 3 — application engineering

Build a FastAPI service with verified server-side identity and tenant memberships, then a
small analyst dashboard. Add controlled ingestion with trusted document metadata, content
hashes, chunk provenance and rejection limits. Evaluate lexical versus embedding retrieval
on a labelled relevance set. Add API boundary tests, rate limits, audit retention, dependency
pinning and security scanning before deployment. Never accept role/tenant claims directly
from a request body as identity proof.

## Milestone 4 — portfolio release before internship applications

Prepare a short demo, architecture diagram, threat model, finding/remediation/retest records,
privacy/data-flow assessment and concise management summary. Link risks to OWASP LLM
categories without claiming certification. Document what Karan implemented, tested and
can explain. Review repository content before publishing. No public repository was created
or changed in this delivery.
