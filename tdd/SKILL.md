---
name: tdd
description: "Test-driven development for features and bug fixes. Use when building features or fixing bugs test-first, mentioning red-green-refactor, adding a regression test, or when a bug has an obvious cheap local test target. Skip adding a new test when the test path is unclear, brittle, expensive, or integration-heavy."
---

# Test-Driven Development

TDD is the red → green loop. Every test you write must be able to **actually catch the bug or broken behavior**: encode intended behavior, fail before the change for the intended reason, and pass after. Every section applies on every cycle — consult them before and during the loop, not after.

When exploring the codebase, read `CONTEXT.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification — "user can checkout with valid cart" tells you exactly what capability exists — and survives refactors because it doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Seams — where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

- **For new features or broad changes, test only at pre-agreed seams.** Before writing tests, write down the seams under test and confirm them with the user. You can't test everything — agreeing the seams up front keeps testing effort on critical paths and complex logic instead of every edge case. Ask: "What's the public interface, and which seams should we test?"
- **For focused bug fixes**, pick the narrowest existing unit, component, integration, or regression test already used for that codepath. Do not build a new harness from scratch just to satisfy the workflow.

## Bug-Fix Workflow

When fixing a bug with a clear, cheap test path, make the broken behavior executable before changing production code. The goal is a focused regression test that fails before the fix and passes after it.

1. **Understand the bug.** Identify the intended behavior, current behavior, affected path, and smallest observable reproduction.
2. **Choose the narrowest executable check.** Prefer the closest unit, component, integration, or regression test already used for that codepath. If no practical test path is obvious, do not create one from scratch just to satisfy the workflow.
3. **Write the failing test first.** Add the smallest focused test that would have caught the bug. The test should encode intended behavior, not mirror the current implementation.
4. **Run the new test before fixing.** Confirm it fails for the intended reason (not an unrelated import, setup, or mock error). If it passes or fails for an unrelated reason, correct the test or reproduction before editing the implementation.
5. **Fix the bug.** Make the smallest production change that satisfies the intended behavior while preserving nearby contracts.
6. **Rerun the regression test.** Confirm the test now passes, and run nearby relevant checks.

## When a Failing Test Is Impractical

Do not force a test when it would require broad harness setup, brittle mocks, slow end-to-end infrastructure, production-only state, vague reproduction steps, or large unrelated fixture churn.

**Prefer no new test over a bad test.** A bad test mostly tests mocks, encodes current implementation details, depends on timing or unrelated global state, needs expensive infrastructure for a small fix, or would be deleted immediately after proving the fix.

In those cases, skip adding a new test and use the closest executable regression check instead: a targeted script, manual reproduction command, browser automation, snapshot comparison, log assertion, or focused integration check.

## Anti-patterns

- **Implementation-coupled** — mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological** — the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth — a known-good literal, a worked example, or the spec.
- **Horizontal slicing** — writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead — one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first and run it before editing production code to prove it actually catches the target defect or missing behavior.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle. Don't anticipate future tests or add speculative features.
- **Guardrails.**
  - Do not change tests merely to match a wrong implementation.
  - Do not weaken existing assertions unless expected behavior has genuinely changed and the reason is clear.
  - Keep regression tests focused on the bug; avoid broad fixture churn or unrelated coverage expansion.
  - If the bug is flaky, make the test deterministic where possible and document the signal being locked down.
  - If the bug exposes a broader class of failures, first land the focused regression path, then consider sibling coverage.
- **Refactoring is not part of the loop.** It belongs to the review stage (see the `code-review` skill), not the red → green implementation cycle.

## Final Response

Report the evidence, not just the outcome:

- Name the failing-before test or executable check and the failure it produced.
- Name the passing-after test run and any nearby validation performed.
- If failing-before evidence could not be demonstrated, state why and describe the closest regression check used instead.
