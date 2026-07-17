---
name: cpplint-checker
description: > 
    AI-powered C++ code cpplint inspection and auto-fix system. This system automatically scans C++ files (.cpp/.h/.hpp) within local projects or pending Git staged changes, performs comprehensive coding style compliance checks, and automatically fixes ERROR-level problematic code.Trigger Conditions: This system activates when the user inputs `/cpplint-checker`, `cpplint-checker commit`, or `/cpplint-checker <mr_url>`.
---

# Cpplint Check And Auto-Fix Skill

> AI-powered C++ code cpplint inspection and auto-fix system. This system automatically scans C++ files (.cpp/.h/.hpp) within local projects or pending Git staged changes, performs comprehensive coding style compliance checks, and automatically fixes ERROR-level problematic code.

**Core Pipeline**: `Retrieve C++ source files → cpplint check → Submit correction suggestions for ERROR-level faulty code → Code correction`

> [!CAUTION]
> ## 🚨 Global Execution Discipline (MANDATORY)
>
> **The following rules have the highest priority — violating any one of them constitutes execution failure:**
>
> 1. **SERIAL EXECUTION** — Steps MUST be executed in order; the output of each step is the input for the next. Non-BLOCKING adjacent steps may proceed continuously once prerequisites are met, without waiting for the user to say "continue"
> 2. **BLOCKING = HARD STOP** — Steps marked ⛔ BLOCKING require a full stop; the AI MUST wait for an explicit user response before proceeding and MUST NOT make any decisions on behalf of the user
> 3. **NO CROSS-PHASE BUNDLING** — Cross-phase bundling is FORBIDDEN.(Note: the Submit correction suggestions for ERROR-level faulty code stage in Step 3 is ⛔ BLOCKING— the AI MUST present recommendations and wait for explicit user confirmation before proceeding. Once the user confirms, all subsequent non-BLOCKING steps may proceed automatically without further user confirmation)
> 4. **GATE BEFORE ENTRY** — Each Step has prerequisites (🚧 GATE) listed at the top; these MUST be verified before starting that Step
> 5. **NO SPECULATIVE EXECUTION** — "Pre-preparing" content for subsequent Steps is FORBIDDEN
> 6. **Prohibit modification of Python files** — Modification of any `.py` files under the scripts folder of this skill is prohibited, and generation of any new `.py` files is also disallowed.

> [!IMPORTANT]
> ## 🌐 Language & Communication Rule
>
> - **Response language**: match the user's input and source materials. Explicit user override (e.g., "请用英文回答") takes precedence.

> [!IMPORTANT]
> ## 🔌 Compatibility With Generic Coding Skills
> - Do NOT create `.worktrees/`, `tests/`, branch workflows, or generic engineering structure by default

## Rule Strength Labels

| Label | Meaning |
|---|---|
| `MUST` | Required behavior; violation is workflow failure |
| `MUST NOT` | Forbidden behavior |
| `DEFAULT` | Used when the user has not specified otherwise |
| `OPTIONAL` | Run only when explicitly triggered or when the route says so |
| `GATE` | Required checkpoint before entering the next step |

## Cross-Cutting Authorities

| Concern | Authority | Contract |
|---|---|---|
| Main pipeline sequencing | This `SKILL.md` | Owns Step 1-7 order, gates, role switching, and mandatory commands |
| Route selection | [`workflows/routing.md`](workflows/routing.md) | Owns deterministic route choice before the main pipeline or a standalone workflow |
| Workflow registry | [`workflows/index.md`](workflows/index.md) | Owns standalone workflow trigger/precondition/output inventory |

### PPTX Route Boundary

| User input command | Route |
|---|---|
|/cpplint-checker|[`all-cpplint-check`](workflow/)|
|/cpplint-checker commit|
|/cpplint-checker <mr_url>|
**note:** `<mr_url>` refers to a GitLab merge request URL