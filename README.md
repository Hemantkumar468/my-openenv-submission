# OpenEnv Submission: Support Triage

## Environment Description
This environment simulates a technical support dashboard where an AI agent must process messy customer tickets.

## Action Space
- `category`: [Billing, Technical, Account]
- `priority`: Float (0.0 to 1.0)
- `refund_amount`: Float
- `reasoning`: String (Min 20 chars)

## Observation Space
- `task_id`: String
- `description`: Text of the support ticket.