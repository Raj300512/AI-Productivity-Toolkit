# Task 02 — Structured Output

**Module:** Prompt Engineering & AI Productivity  
**Due:** 21 December 2026

## Objective

Convert AI-generated customer-support ticket classifications into reliable, typed Python data. The script rejects malformed or schema-invalid JSON, retries with a corrective prompt, and returns a validated manual-review result if all three attempts fail.

## Quick start

Requires Python 3.9+. No third-party Python packages or API keys are required for the offline demo.

```bash
cd task-02-structured-output
python3 structured_output.py
python3 -m unittest -v
```

The demo uses deliberately invalid fixture responses twice, then a valid response. Diagnostic messages appear on stderr; stdout contains only JSON.

```json
{"category": "technical", "priority": "high", "summary": "Cannot sign in."}
```

## Real AI mode (optional local model setup)

Install [Ollama](https://ollama.com/) and ensure its local service is running. Download a model supported by your computer, for example:

```bash
ollama pull llama3.2
python3 structured_output.py --model llama3.2 --text "I cannot sign in to my account."
```

The adapter sends the JSON schema in the format field of Ollama's local chat API, with streaming disabled. See [Ollama API documentation](https://docs.ollama.com/api/chat). The returned message is independently validated even when schema-constrained generation is enabled. Use fictional or non-sensitive inputs.

## Schema

| Field | Type | Constraints |
|---|---|---|
| category | string | billing, technical, general, unknown |
| priority | string | high, normal, unknown |
| summary | string | 1–160 characters; nonblank |

All fields are required. Extra and duplicate keys are rejected. Successful validation constructs an immutable Ticket dataclass. No type coercion is used.

## Workflow

1. Build a prompt containing the ticket text and schema.
2. Generate a response through the selected model adapter.
3. Parse JSON and validate all fields.
4. If invalid or generation fails, issue a corrective prompt and retry (three attempts total).
5. Return validated typed data, or an explicit unknown/manual-review result after exhausting retries.

The fallback is schema-valid but is not a successful AI classification. Consumers must handle unknown values by sending the ticket for manual review. Valid structure does not guarantee semantic accuracy. Unexpected programming errors or invalid CLI arguments may still raise errors.

## Test report

Nine automated tests passed locally on the Python implementation: valid typed result, malformed JSON, missing/extra/duplicate keys, wrong type, invalid enum, summary constraints, successful retry, exhausted retries, and unavailable model. The offline demonstration was executed successfully. The live Ollama model has not been run in this environment; run the real AI command above before submitting if live-model evidence is required.

## Files

- schema.json — required JSON contract
- structured_output.py — validation, typed data, retry and model adapters
- test_structured_output.py — automated tests
- README.md — setup, design decisions and verification

## Design decision

A small standard-library validator implements the constraints of this specific schema rather than introducing a general JSON Schema dependency. A local model option avoids API-key handling. A bounded retry and explicitly unknown fallback prioritize safe downstream handling over invented answers.
