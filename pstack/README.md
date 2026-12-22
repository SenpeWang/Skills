# pstack (Curated, Platform-Neutral Edition)

Curated, platform-neutral subset of skills adapted from [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) (MIT License, see [`LICENSE`](./LICENSE)).

## Layout

```text
pstack/
├── LICENSE          # Upstream MIT License
├── README.md        # This file
├── skills/          # 50 installable English-only skills (26 workflow/tool + 24 principle-*)
└── docs/
    └── zh/          # Standalone Chinese reading translations (NOT inside skills/)
```

Keeping Chinese translations under `docs/zh/` ensures that installing or copying any skill directory from `skills/<name>/` never downloads extra translation prose into agent context.

## Chinese Reading Guide

Personal Chinese translations live in [`docs/zh/README.md`](./docs/zh/README.md).

## What Changed vs. Upstream

1. **Excluded 9 platform-specific / heavy / overlapping skills (plus `tdd` consolidated at repo root)**:
   - `tdd` (merged with the existing general TDD skill into top-level [`../tdd/`](../tdd/) to avoid duplicate `tdd` skills)
   - `poteto-mode` (tightly coupled to Cursor playbooks, `bugbot`, `/loop`, `poteto-agent`, `cursor-team-kit`)
   - `poteto-help` (help guide for the Cursor plugin)
   - `setup-pstack` (writes `~/.cursor/rules/pstack-models.mdc` with hardcoded model IDs)
   - `automate-me` (depends on Cursor's built-in `create-skill` and transcript layout)
   - `make-bot-ui` (Grok Bot webhook UI + Tailscale)
   - `recall` (hardcoded `~/.cursor/projects/.../agent-transcripts/` paths)
   - `no-comments` (spawns Cursor-specific `comment-sicko` subagent)
   - `ketchup-video` (specialized mp4 slide-video rendering workflow; `ketchup` covers the core catch-up workflow)
   - `statechart` (498 files / 4.8 MB TLA+ & Lean 4 toolchain)
2. **Removed platform-specific references in retained skills**:
   - Stripped `disable-model-invocation` (and `paths` in `typescript-best-practices`) from YAML frontmatter so all skills use standard `name` + `description`.
   - Replaced Cursor/Claude-specific paths, rule files, agent type names, and hardcoded model slugs in 10 skills (`arena`, `create-verification-skill`, `figure-it-out`, `how`, `interrogate`, `maintain-verification-skill`, `no-prose`, `reflect`, `show-me-your-work`, `swarm`) with platform-neutral wording while preserving the original English instructions.

## Included Skills (50)

### Workflow & Tool Skills (26)

`architect`, `arena`, `benchmark-checklist`, `blast-radius`, `bro`, `correct`, `create-formal-verification-skill`, `create-verification-skill`, `figure-it-out`, `how`, `in-your-own-words`, `interrogate`, `ketchup`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `no-prose`, `reflect`, `reframe`, `sharpen`, `show-me-your-work`, `swarm`, `teach`, `technical-writing`, `typescript-best-practices`, `unslop`, `why`

### Principle Skills (24)

- **Core (10)**: `principle-attack-the-premise`, `principle-build-the-lever`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-foundational-thinking`, `principle-laziness-protocol`, `principle-minimize-reader-load`, `principle-outcome-oriented-execution`, `principle-redesign-from-first-principles`, `principle-subtract-before-you-add`
- **Architecture (6)**: `principle-boundary-discipline`, `principle-make-operations-idempotent`, `principle-migrate-callers-then-delete-legacy-apis`, `principle-model-the-domain`, `principle-separate-before-serializing-shared-state`, `principle-type-system-discipline`
- **Verification (5)**: `principle-explain-the-number`, `principle-fix-root-causes`, `principle-prove-it-works`, `principle-sequence-verifiable-units`, `principle-test-behavior-not-implementation`
- **Delegation (2)**: `principle-guard-the-context-window`, `principle-never-block-on-the-human`
- **Meta (1)**: `principle-encode-lessons-in-structure`

## Installing Individual Skills

Copy only the target folder under `pstack/skills/<name>/` into your agent's skills directory (for example, `skills/<name>/`). Do not copy `docs/zh/` into your skills directory.
