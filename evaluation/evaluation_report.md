# Prompt Engineering Evaluation Report

**Status:** Demonstration using illustrative responses authored in one session. Replace them with actual independently collected responses before claiming a completed model experiment.

## Fixed test inputs

- T1: My invoice shows a charge I never approved. Expected: `{"category":"billing","priority":"high"}`
- T2: The app closes every time I open it, so I cannot access my account. Expected: `{"category":"technical","priority":"high"}`
- T3: Can you tell me whether weekend support is available? Expected: `{"category":"general","priority":"normal"}`

# Prompt iteration experiment

Task: classify fictional customer support tickets into billing, technical or general categories, and assign high or normal priority. Use exactly the same three inputs for every version. The desired answer is JSON with category and priority keys.

## V1 — Basic zero-shot

> Classify this customer support ticket: [TICKET]

## V2 — Role and output format

> Act as a customer support assistant. Classify this ticket as billing, technical or general. Return a JSON object with the category key. Ticket: [TICKET]

## V3 — Constraints and priority

> Act as a support ticket classifier. Return only JSON with exactly two keys: category (billing, technical, general) and priority (high, normal). Billing includes payments and invoices; technical includes software errors and access problems; general covers other requests. High priority means the customer cannot use a core service; otherwise use normal. Choose one category and one priority. Ticket: [TICKET]

## V4 — Few-shot with explicit tie-break rules

> Act as a support ticket classifier. Return only a valid JSON object with exactly two keys: category (billing, technical, general) and priority (high, normal). Billing includes payments, duplicate charges and invoices; technical includes software errors and login/access problems; general includes information requests and other topics. High priority means the customer explicitly cannot access or use a core service, or reports an unauthorized payment. Otherwise use normal. If the message includes both billing and technical issues, classify according to the main problem stated; if unclear, use the first issue stated. Do not invent missing facts. Examples:
> - "I was billed twice for my subscription." -> {"category":"billing","priority":"normal"}
> - "The login page crashes and I cannot sign in." -> {"category":"technical","priority":"high"}
> - "What are your opening hours?" -> {"category":"general","priority":"normal"}
> - "I see a payment I did not authorize." -> {"category":"billing","priority":"high"}
>
> Ticket: [TICKET]

V4 adds an explicit unauthorized-payment rule, a tie-break rule and examples distinct from the fixed test inputs. These are proposed improvements, not proof of general model reliability.

## Recorded illustrative outputs

### V1

**T1**

```text
Billing issue
```

**T2**

```text
Technical issue
```

**T3**

```text
General inquiry
```

### V2

**T1**

```text
{"category":"billing"}
```

**T2**

```text
{"category":"technical"}
```

**T3**

```text
{"category":"general"}
```

### V3

**T1**

```text
{"category":"billing","priority":"normal"}
```

**T2**

```text
{"category":"technical","priority":"high"}
```

**T3**

```text
{"category":"general","priority":"normal"}
```

### V4

**T1**

```text
{"category":"billing","priority":"high"}
```

**T2**

```text
{"category":"technical","priority":"high"}
```

**T3**

```text
{"category":"general","priority":"normal"}
```

## Measured results on the included samples

| Version | Valid schema | Category correct (JSON) | Priority correct | All checks |
|---|---:|---:|---:|---:|
| V1 | 0/3 | 0/3 | 0/3 | 0/3 |
| V2 | 0/3 | 3/3 | 0/3 | 0/3 |
| V3 | 3/3 | 3/3 | 2/3 | 2/3 |
| V4 | 3/3 | 3/3 | 3/3 | 3/3 |

V1 plain text is not evaluated for semantic category accuracy; the category metric requires JSON. V2 intentionally requests only one key and fails the target schema.

## What changed the result most?

For these constructed samples, requesting exact JSON keys and explicit priority rules produced the largest increase in full-check passes (V2 to V3: 0 to 2 out of 3). The additional unauthorized-payment rule in V4 resolves T1. Few-shot examples may help clarify the desired behavior, but their independent effect is not measured here.

## Reproducibility and limitations

- Evaluator unit tests: 6/6 passed. Debugging example: 2/2 assertions passed.
- Only three fixed examples; no independent model runs or unseen evaluation set. The 3/3 score for V4 is not a general accuracy claim.
- For an actual experiment, record model, date, settings and each raw output, and repeat each version in fresh conversations. Use separate unseen tickets to assess generalization.
- Actual model/date/settings: [complete after running].
