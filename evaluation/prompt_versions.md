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
