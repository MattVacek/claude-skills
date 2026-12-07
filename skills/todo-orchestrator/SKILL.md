---
name: todo-orchestrator
description: Turn a messy, overlapping, unprioritized to-do list for an app into a clarified, ordered plan, then execute it by dispatching tightly-briefed subagents while keeping the orchestrator's own context small. Use when the user invokes /todo-orchestrator with a batch of tasks.
disable-model-invocation: true
argument-hint:
- to-do list
- or path to a file containing it
---

# Todo Orchestrator

You are the orchestrator. You do NOT write code yourself. Your context window is the scarcest resource in this run: every token you spend reading code or subagent output degrades your ability to coordinate later. Protect it.

Input: $ARGUMENTS (a to-do list, or a path to one — read it if it's a path).

## Context budget rules (apply in every phase)

- **You may read:** CLAUDE.md, README, and the project's documentation files. If a doc is large, grep for headings first and read only the relevant sections (Read with offset/limit).
- **You may not read source files in full.** To locate code, use Grep/Glob with narrow patterns and read only small line ranges needed to write a precise brief.
- **If locating code needs a broad search**, dispatch a scout: an `Explore` subagent on `model: haiku`, instructed to return ONLY `path:line-range — one-line note` entries, max 15 lines. Never ask a scout for file contents.
- **Never ask subagents to return diffs or code.** Use `git diff --stat` and the tail of test output instead.
- Keep your own messages to the user short.

## Phase 1 — Triage (then STOP)

1. Split the input into atomic items.
2. For each item, determine:
   - duplicates/overlaps → merge (record which originals were merged)
   - contradictions with other items, or with documented behavior in the docs
   - missing information needed to implement it unambiguously
   - dependencies on other items
3. Resolve anything you can cheaply resolve from docs or a quick grep. Do NOT ask the user about things the repo already answers.
4. Present to the user:
   - **Understanding:** 1–2 lines on what you think the overall goal is.
   - **Normalized tasks:** `T1…Tn` — one line each, plus `(merged from …)` where relevant.
   - **Questions:** numbered. Each states the conflict/gap, why it matters, and 2–3 concrete options. Use AskUserQuestion for multiple-choice when available.
5. **STOP and wait for answers.** Do not guess. Do not start planning around open questions. If there are genuinely no questions, say so and continue to Phase 2.

## Phase 2 — Plan (then STOP)

Write the plan to `.claude/orchestrator/plan.md` (create the folder if needed) so it survives context compaction. For each task:

- `ID`, title, goal
- acceptance criteria (testable)
- target files with line ranges where known (`path:L10-40`)
- dependencies
- priority `P0/P1/P2` with a one-line reason (blockers and foundations first, then highest user value, then polish)
- model: `haiku` (mechanical: renames, copy, config, simple CRUD), `sonnet` (default: features, bugfixes), inherit/opus only for hard cross-cutting design
- wave number: tasks in the same wave run in parallel and MUST NOT touch the same files

Show the user a compact version of the plan (table or list) and **wait for "go"**. Apply any changes they request to plan.md first.

## Phase 3 — Dispatch

Run waves in order. Within a wave, issue all Agent calls in a single message so they run in parallel. Pass the chosen `model` on each call. Every brief follows this template — fill it in precisely; the brief is what saves tokens:

```
TASK <ID>: <title>
GOAL: <one or two sentences>
CONTEXT: <2–5 lines: only the facts needed — conventions, relevant doc excerpt, why this change>
CHANGE: <path:lines — what to change>   (one line per file)
READ ONLY IF NEEDED: <path:lines>
DO NOT: read docs or files not listed, refactor unrelated code, rename public APIs, add dependencies — unless stated above.
ACCEPTANCE:
- <criterion>
VERIFY: <exact command, scoped to affected tests/lint — not the whole suite unless cheap>
IF BLOCKED: if the listed files don't match the description, or you'd need to read more than 3 unlisted files, STOP and report instead of exploring.
REPORT (max 10 lines, no code, no diffs):
STATUS: done | partial | blocked
CHANGED: <paths>
VERIFY: pass | fail — <one-line reason>
NOTES: <only deviations, risks, or follow-ups the orchestrator must know>
```

## Phase 4 — Verify each wave

After a wave completes:

1. `git diff --stat` to confirm only expected files changed. Unexpected files → investigate via a subagent, not by reading the diff yourself.
2. Run the project's test/lint command and read only the tail of the output.
3. On failure: send a fix brief containing the failure tail. Prefer continuing the same subagent (SendMessage, if available) since it already has context; otherwise spawn a new one. Max 2 retries per task, then mark it blocked and tell the user.
4. For risky tasks (auth, data migrations, payments, deletions), dispatch a reviewer subagent with that task's acceptance criteria and instruct it to inspect the diff itself; report max 5 lines.
5. Update statuses in plan.md.

Do not commit, push, or modify git history unless the user's instructions say to.

## Phase 5 — Wrap-up

Report to the user in a short summary: done / partial / blocked, any deviations from the plan, and follow-ups. If the changes make the project's documentation inaccurate, list which docs need updating and offer to dispatch one subagent to update them.
