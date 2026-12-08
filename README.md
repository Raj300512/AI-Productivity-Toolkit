# AI Productivity Toolkit

A beginner-friendly collection of reusable AI prompts, structured-output examples, and a local prompt-evaluation utility. Prepared as a starter project for the Prompt Engineering & AI Productivity module.

## Objectives covered

| Objective | Project evidence |
|---|---|
| Zero-shot, few-shot, roles, context, instructions and constraints | `evaluation/prompt_versions.md`, `prompts/` |
| JSON, summarization, classification and generation | `prompts/`, `examples/workflows.md` |
| AI-assisted coding/debugging, reusable templates and testing | `examples/debugging.md`, `evaluation/`, `evaluate.py` |
| Productivity workflows for summary, email, resume, coding and research | `prompts/` |

## How to use

1. Open a prompt template in `prompts/`.
2. Replace placeholders with your own non-sensitive input.
3. Paste the completed prompt into an AI assistant. Review and verify the output before using it.
4. For the evaluation exercise, use the same three inputs in `evaluation/test_inputs.json` with all four prompts in `evaluation/prompt_versions.md`.
5. Replace the illustrative responses in `evaluation/sample_outputs.json` with your actual recorded responses, then run the evaluator again. Keep the model name, date, and settings in your report.

## Run the local evaluation

Requires Python 3.9 or later. No dependencies, API key or internet connection required.

```bash
python3 evaluate.py
python3 -m unittest discover -s tests -v
```

The evaluator checks JSON structure and expected category/priority against a fixed answer key. It does not contact an AI model. The included sample outputs are illustrative, authored for this starter project, not evidence of four independent AI runs. The measured scores describe those samples only.

## Responsible use

Do not enter confidential data. Check facts, generated code and resume claims. Treat research citations as unverified until checked. AI-generated emails should be reviewed before sending.

## Task 02 — Structured Output

[Open the Task 02 project](task-02-structured-output/) for JSON schema validation, typed results, retries, and a local Ollama model adapter. The offline demo and nine tests pass; live model execution remains to be verified.
