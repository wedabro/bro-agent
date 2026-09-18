---
description: Run the autonomous multi-agent development loop with bro-mcp (Plan -> Dispatch -> Implement -> Review Triad -> Self-Healing Loop)
---

# 🔁 Autonomous Multi-Agent Loop Workflow

## Pre-conditions
- `bro-mcp` server is running on `http://localhost:3088` (run `docker compose up -d` in `f:\wedabro\bro-mcp` if down)
- MCP client (Codex, Cursor, or Antigravity) is connected to `http://localhost:3088/sse`

## Steps

1. **Activate Skill**: Load `@bro-mcp-loop` skill.
2. **Phase 1 - Lead Dispatch**:
   - Synthesize requirements and write 2-4 Acceptance Criteria.
   - Dispatch task via MCP tool: `bro_dispatch_task(title, description, acceptanceCriteria, assignedTo="antigravity")`.
3. **Phase 2 - Execution**:
   - Antigravity fetches task via `bro_fetch_task`.
   - Write code, build, test, capture UI.
   - Submit work via `bro_submit_for_review`.
4. **Phase 3 - Review Triad & Loop**:
   - Review Triad (Code, UI, QA) evaluates.
   - If rejected: Self-healing revision loop triggers until resolved.
   - If approved: Complete task via `bro_complete_task`.

## Success Criteria
- ✅ All Acceptance Criteria met with 0 failing tests.
- ✅ Quality score >= 80/100 from Review Triad.
- ✅ Task marked as COMPLETED.
