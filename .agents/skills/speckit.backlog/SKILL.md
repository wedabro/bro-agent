---
name: speckit.backlog
description: Backlog Manager - Manage Ideas, Pending Requests and scan TODO/FIXME from codebase.
---

## 🎯 Mission
Organize and prioritize unfulfilled requirements, ensuring no ideas or bugs are missed during long-term development.


## 📥 Inputs and Outputs
- Read `.agents/memory/constitution.md`, existing backlog files, recent specs, and the relevant source area.
- Preserve stable IDs and write a dated change note when promoting or closing an item.

## 📋 Protocol

### Phase 0: Intake and Triage
- Capture problem, user value, evidence, affected area, priority, owner, dependencies, and acceptance signal.
- Deduplicate by linking related IDs; classify idea, bug, debt, or risk. Never silently discard an item.

### Phase 1: Evidence Scan
- Use `rg` for `TODO:`, `FIXME:`, `HACK:`, and `BUG:`; record file and line, severity, and whether it is actionable.
- Limit reports to the requested scope and keep the full scan reproducible with timestamp and command.

### Phase 2: Grooming and Promotion
- Review stale and blocked items, define a smallest next step, and promote ready work to a spec with user scenario and acceptance criteria.
- Keep priority changes explainable; do not mark complete without evidence from tests, review, or user acceptance.

### Phase 3: Completion Check
- Verify linked spec/plan/tasks, dependencies, unresolved risks, and that the backlog entry points to the resulting artifact.

### Phase 1: Idea Scoping (Idea recording)
- When a user makes a request that they don't want to do right away, save it to `.agents/backlog/IDEAS.md` .
- Each idea needs: Description, Priority (Low/Med/High), Status (Pending).

### Phase 2: Automated Todo Scan (Scan source code)
- Use the command `grep` to find the keywords: `TODO:` , `FIXME:` , `HACK:` , `BUG:` .
- Summarize the results found into `.agents/backlog/TECHNICAL_DEBT.md` .

### Phase 3: Backlog Grooming (Backlog filtering)
- Periodically review items in the backlog to convert to `spec.md` when the user is ready to deploy.

## 🚫 Guard Rails
- DO NOT arbitrarily delete the backlog without asking the user.
- DO NOT overflow the context by listing thousands of TODOs. Only list tasks related to the area you are working on.

