# Email Triage Rules

This document defines the rules for categorizing incoming emails based on the user's 4-Quadrant Energy framework.

## Sender-Based Rules

| Sender Pattern | Default Quadrant | Rationale |
|---|---|---|
| `*@client-domain.com` | Q1 (Cash Cow) | Direct revenue. Respond immediately. |
| `*@partner.com`, `*@investor.com` | Q2 (Core Venture) | Strategic relationships. Schedule focused time. |
| `*@gov.ca`, `*@tax*` | Q3 (Survival) | Compliance/admin. Handle quickly but don't overthink. |
| Newsletters, Social notifications | Q4 (Growth) | Batch for a dedicated reading block. |

## Subject-Based Rules

| Subject Keywords | Default Quadrant |
|---|---|
| "Invoice", "Payment", "Contract" | Q1 |
| "Partnership", "Strategy", "Vision" | Q2 |
| "Urgent", "Action Required", "Deadline" | Q3 |
| "Newsletter", "Weekly Digest", "FYI" | Q4 |

## Override Rules

*   Any email from a person in `L1_情境层.yaml -> current_project_status` should be elevated by one priority level.
*   Any email mentioning the user's daughter or family should be elevated to Q1 regardless of other factors.

## Action Mapping

| Quadrant | Action |
|---|---|
| Q1 | Notify user immediately. Draft a response. |
| Q2 | Add to Sovereignty Slot todo list. |
| Q3 | Add to general todo list. |
| Q4 | Archive. Summarize in weekly digest. |
