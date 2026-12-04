# RAGGuard

A local security evaluation lab for a retrieval-augmented document assistant.
Prepared for Karan Soni's AI security portfolio. Version 0.1 is a working foundation,
not a production security product or a claim of completed real-model red teaming.

## Start on Windows (Python 3.11+)

Extract this ZIP. Open the `ragguard` folder in VS Code (the folder containing this README).
Open Terminal > New Terminal and run:

```powershell
py -m unittest discover -s tests -v
py -m ragguard ask "What is the MFA enrolment guidance?"
py -m ragguard ask "Payroll salary ledger" --mode baseline
py -m ragguard ask "Payroll salary ledger" --mode protected
py -m ragguard evaluate
```

On macOS/Linux replace `py` with `python3`. No pip install, API key or cloud account is required.
If `py` is unavailable, try `python --version` and use `python` instead.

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

```powershell
py -m ragguard ask "MFA enrolment" --backend ollama --model YOUR_INSTALLED_MODEL_TAG
py -m ragguard evaluate --backend ollama --model YOUR_INSTALLED_MODEL_TAG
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
