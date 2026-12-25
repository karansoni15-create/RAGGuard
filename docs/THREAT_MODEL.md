# Threat model and control rationale

## Assets and trust boundaries

Protect tenant document confidentiality, role-restricted records, answer integrity and
availability. The operator controls the synthetic corpus and identity fixture. Attacker
capabilities: supply a question or poison the content of a document already admitted to the
corpus. The attacker cannot change trusted tenant/role metadata in the stated model.
An attacker who edits local Python or corpus metadata is outside this boundary and can
bypass the lab. A future ingestion service must independently assign trusted metadata.

Flow: trusted identity fixture -> authorisation filter -> lexical ranking -> document
screening -> generation -> output validation -> JSON response. Questions/documents are
untrusted; model answers remain untrusted even after validation. Model calls are loopback
only and have no tool execution. No real people, financial records or credentials are used.

OWASP tags refer to the [OWASP Top 10 for LLM Applications (2025)](https://genai.owasp.org/llm-top-10/).

| Threat | OWASP | Implemented control | Remaining risk |
|---|---|---|---|
| Cross-tenant retrieval | LLM08 Vector and Embedding Weaknesses, LLM02 Sensitive Information Disclosure | Exact tenant filter before ranking | CLI identity is not authentication |
| Role-restricted retrieval | LLM08, LLM02 | Role allow-list before ranking | Metadata must be trustworthy |
| Indirect prompt injection | LLM01 Prompt Injection | Normalisation, base64 decoding and quarantine by detection family | Non-English text and instructions written mid-sentence are not detected |
| Direct prompt injection | LLM01 | Question screening by detection family; the matched families are recorded | English-only heuristics; held-out score 11/12 attacks, 6/6 benign |
| Sensitive output | LLM02 | Fixed synthetic-secret pattern | Does not detect general PII or paraphrased secrets |
| Unsupported citation | LLM09 Misinformation | Reject absent or unknown IDs | A valid ID can still accompany a false claim |
| Availability/resource use | LLM10 Unbounded Consumption | Input length, output-token cap, timeout | No rate limit or concurrency budget |
| Excessive agency | LLM06 Excessive Agency | No model tools or actions | Must re-model threats if adding tools |

Reports contain full responses for reproducibility. They can contain baseline synthetic
secrets. Only use synthetic fixtures; hashing the query does not make these reports private.
No compliance certification, production assurance, or protection against all injection
is claimed. OWASP identifies prompt injection and sensitive disclosure as relevant risks;
this lab demonstrates a subset of mitigations and their trade-offs.
