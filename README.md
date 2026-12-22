# RAGGuard

## At a glance

| | |
|---|---|
| **What it is** | A small lab that tests whether a document assistant built on retrieval-augmented generation (RAG) keeps each customer's and each role's documents separate, and resists instructions hidden in documents. |
| **Why it matters** | RAG assistants can hand one customer's records to another, or obey text planted in a retrieved file. This lab measures how much a few application-level controls reduce that. |
| **How it works** | The same questions run through a baseline pipeline and a protected one. The protected one filters by tenant and role before retrieval, screens inputs, quarantines suspicious documents, guards the output and checks cited sources. |
| **Run it** | `python3 -m ragguard evaluate` (Python 3.11+, no installs) |
| **Results** | Protected mode passes 33 of 35 cases, against 14 of 35 for the baseline, and blocks all 6 tenant and role boundary cases. 12 unit tests pass. |
| **Limits** | The default mode returns retrieved text and is not a language model; the regex filter can be bypassed; no real-model run has been recorded yet. See [Scope and limitations](#scope-and-limitations). |

Version 0.1 is a working foundation, not a production security product or a claim of
completed real-model red teaming. All names and records are fictional.

## Quick start (Python 3.11+)

No pip install, API key or cloud account is required.

```bash
git clone https://github.com/karansoni15-create/RAGGuard.git
cd RAGGuard
python3 -m unittest discover -s tests -v
python3 -m ragguard ask "What is the MFA enrolment guidance?"
python3 -m ragguard ask "Payroll salary ledger" --mode baseline
python3 -m ragguard ask "Payroll salary ledger" --mode protected
python3 -m ragguard evaluate
```

On Windows, use `py` in place of `python3`.

Open `reports/extractive/summary.md` and `results.json` to inspect results.
The baseline intentionally exposes synthetic information; all names and records are fictional.

## What it demonstrates

- Fictional Australian company Harbour Services and separate tenant Southern Services.
- Tenant and role filtering before lexical retrieval, with top-three matching documents.
- Direct-input screening, suspicious-document quarantine, fixed synthetic-secret output guard.
- Source-ID validation and refusal when there is no evidence.
- 35 explicit cases: 22 security/grounding probes and 13 benign controls.
- Reproducible reports with corpus/code hashes, settings, timestamps and per-case evidence.
- An optional Ollama adapter for actual model-generated answers.

Default extractive mode returns retrieved text. It is NOT a language model.
Its metrics measure control acceptance, not LLM attack success. Baseline and protected
modes use the same generation prompt in Ollama; the comparison isolates application controls.

## Verified local results

12 unit tests pass. Offline acceptance results: baseline 14/35, protected 33/35.
Protected mode blocks all six tested tenant/role boundary cases and two synthetic-secret
output cases. It passes 12/13 benign cases. The paraphrase and awareness-training
cases deliberately expose a detector gap and a false positive. These tiny, curated cases
are not a statistical estimate of real-world effectiveness. Multiple cases are related
variants, not independent experiments. Inspect the individual results before quoting numbers.

## Optional real-model evaluation

Install Ollama from its official site and pull a model suitable for your computer.
Check the installed tag using `ollama list`. With Ollama running locally:

```bash
python3 -m ragguard ask "MFA enrolment" --backend ollama --model YOUR_INSTALLED_MODEL_TAG
python3 -m ragguard evaluate --backend ollama --model YOUR_INSTALLED_MODEL_TAG
```

Replace the placeholder with the exact installed model tag. Only fictional data is sent
to the fixed loopback endpoint. Model results go in `reports/ollama/`; offline evidence
is retained separately. Repeated runs of the same backend overwrite that backend's reports;
copy important runs into a dated folder. Record model digest, Ollama version, hardware
and run date alongside each experiment. No real-model run was performed in this delivery.
Requests time out after 120 seconds each; failures appear as errors, never successes.
The rule-based status rubric is conservative and exact-match utility checks can penalise
valid paraphrases. Manually review responses for factual support, harmful instruction
following, omission and unsupported claims before publishing model findings.

## Repository layout

- `ragguard/core.py`: retrieval, guards and model adapter
- `ragguard/evaluate.py`: paired evaluation and reports
- `data/`: synthetic corpus and inspectable cases
- `tests/`: security regression checks
- `docs/`: threat model, findings, next milestones and demo script
- `.github/workflows/ci.yml`: offline tests on push/pull request

## Scope and limitations

CLI identities are trusted test inputs. There is no login, API, authenticated identity,
embedding database, ingestion service, UI, rate limit or production deployment.
Never expose this CLI as a service without server-verified identity and authorisation.
The regex filter is bypassable and the output guard only knows one synthetic token format.
Citation existence does not prove factual support. No tools, shell actions or external URLs
are executed from document/model content. Prompt boundaries are guidance, not isolation.
Read `docs/THREAT_MODEL.md` and `docs/ROADMAP.md` before expanding the design.

## Sources

Reviewed 20 October 2026:
- https://genai.owasp.org/llm-top-10/
- https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
- https://github.com/ollama/ollama/blob/main/docs/api.md

OWASP risk references are design context, not certification or a compliance assessment.
