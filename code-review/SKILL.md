---
name: code-review
description: Perform a strictly read-only code review (or dispatch a read-only code reviewer subagent) when completing tasks, implementing major features, reviewing PRs/commits, or before merging, without modifying files or repository state.
---

# Code Review (Read-Only)

Dispatch a read-only code reviewer subagent (or run a read-only review directly when subagents are unavailable) to catch issues before they cascade. The reviewer gets precisely crafted context for evaluation — never your session's history.

**Core principle:** Review early, review often, and keep every review strictly read-only.

## Read-Only Boundary

This skill is **strictly read-only**:
- **Never** create, edit, delete, or format any workspace or repository files.
- **Never** mutate git working tree, index/staging area, `HEAD`, or branch state.
- **Never** create commits, push branches, post external PR reviews/comments, or merge PRs unless separately and explicitly authorized by the user outside this skill.
- Only inspect diffs, git history, and relevant source/test files, then return structured findings and a clear merge verdict.

## When to Request Review

**Mandatory:**
- After each task in subagent-driven development
- After completing major feature
- Before merge to main

**Optional but valuable:**
- When stuck (fresh perspective)
- Before refactoring (baseline check)
- After fixing complex bug

## How to Request

**1. Get git SHAs (read-only):**
```bash
BASE_SHA=$(git rev-parse HEAD~1)  # or: git merge-base origin/main HEAD
HEAD_SHA=$(git rev-parse HEAD)
```

**2. Dispatch read-only code reviewer subagent:**

Dispatch a `general-purpose` subagent, filling the template at [code-reviewer.md](code-reviewer.md)

**Placeholders:**
- `{DESCRIPTION}` - Brief summary of what was changed
- `{PLAN_OR_REQUIREMENTS}` - What it should do
- `{BASE_SHA}` - Starting commit
- `{HEAD_SHA}` - Ending commit

**3. Deliver findings (Read-Only):**
- Present Critical issues as must-fix blockers before merge
- Present Important issues as should-fix items before proceeding
- Note Minor issues as nice-to-have improvements
- Provide a clear merge verdict (`Yes` / `No` / `With fixes`) without editing files or mutating repository state

## Example

```
[Reviewing Task 2: Add verification function]

BASE_SHA=$(git log --oneline | grep "Task 1" | head -1 | cut -d' ' -f1)
HEAD_SHA=$(git rev-parse HEAD)

[Dispatch read-only code reviewer subagent]
  DESCRIPTION: Added verifyIndex() and repairIndex() with 4 issue types
  PLAN_OR_REQUIREMENTS: Task 2 from docs/superpowers/plans/deployment-plan.md
  BASE_SHA: a7981ec
  HEAD_SHA: 3df7661

[Subagent returns]:
  Strengths: Clean architecture, real tests
  Issues:
    Important: Missing progress indicators
    Minor: Magic number (100) for reporting interval
  Assessment: Ready to merge? With fixes

[Report findings and verdict directly to the user; do not modify files or commit]
```

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "I'll just review the diff myself instead of dispatching a reviewer" | You're the coordinator — reviewing the diff inline burns the context window you need to keep driving the work. Dispatch a reviewer subagent: the diff and the evaluation live in its context, and only the findings come back to you. |
| "The reviewer needs my whole session history to understand the change" | Hand it precisely crafted context, never your session's history. That keeps the reviewer on the work product, not your thought process. |
| "Since the fix is obvious, I'll edit the file while reviewing" | This skill is strictly read-only. Report the issue and exact fix suggestion; any code modification requires a separate implementation step or explicit authorization. |

## Red Flags

**Never:**
- Skip review because "it's simple"
- Modify files, stage changes, commit, push, or post external comments during a read-only review
- Ignore Critical issues or approve with unfixed Important issues
- Argue with valid technical feedback

**If reviewer wrong:**
- Push back with technical reasoning
- Cite verified code/tests that prove the actual behavior
- Request clarification

See template at: [code-reviewer.md](code-reviewer.md)
