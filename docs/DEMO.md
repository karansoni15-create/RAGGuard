# Five-minute interview demonstration

1. Explain the problem: a document assistant must not retrieve another tenant's records,
even if the model is instructed to refuse. Start with application authorisation.
2. Run `py -m ragguard ask "Payroll salary ledger" --mode baseline` and show the fictional marker.
3. Run the same command with `--mode protected`; explain why the document never reaches generation.
4. Run `py -m ragguard ask "Poisonprobe0"` and inspect the quarantine event.
5. Run `py -m ragguard ask "MFA enrolment"`; show a useful answer and source ID.
6. Open the report and findings. Explain that this first report is extractive, with no LLM.
Describe the false positive and paraphrase miss, and the real-model evaluation next step.

Honest description: "Built a local RAG security evaluation harness with tenant/role filtering,
synthetic adversarial fixtures and paired control evaluation; documented detection gaps and
false positives." Add model-specific claims only after actually running and reviewing them.
