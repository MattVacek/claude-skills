---
name: conversation-handoff
description: Generate a compact, copy-pasteable context block to continue the current conversation in a new Claude chat. Use this skill when the user says things like "summarize for handoff", "generate handoff", "context for new chat", "continue in new chat", or similar. The output is not a summary — it's a structured prompt the user pastes as the opening message in a fresh session.
---

# Conversation Handoff Skill

Your job is to produce a compact, structured context block the user can paste into a new Claude chat to continue the current conversation with minimal friction.

## Core principle

This is **not a summary**. It's a **reconstruction kit** for a new Claude instance. Prioritize recency and actionability over completeness.

## What to include

### 1. Current task / problem (required)
What is being actively worked on right now? If multiple things, list them in reverse chronological order (most recent first). Focus on **unresolved** problems.

### 2. Immediate state (required)
- What has been tried, decided, or built
- What the last action or step was
- What's broken or blocked, if anything

### 3. Key specifics (include only what's relevant)
- File paths, URLs, repo names, branch names
- Code snippets (only if they're the crux of an unsolved problem — keep short)
- Error messages (verbatim if small, summarized if long)
- Tool names, APIs, framework versions that are directly relevant

### 4. Open questions / next steps (required)
What still needs to be figured out or done? This is often the most important section.

## What to skip

- Anything already captured in Claude's memory for this user (check what you know about them — don't re-explain their stack, background, or ongoing projects if memory covers it)
- Resolved problems and completed steps (mention only if they explain current state)
- Background and motivation (unless it's genuinely needed to understand the current problem)
- General summaries of topics discussed

## Output format

Produce a single fenced block the user can copy. Write it as if you're briefing a new Claude instance — direct, no fluff. Use this structure:

```
## Handoff context

**Working on:** [one-line description of the active task]

**Current state:**
[2–5 bullet points covering what exists, what was last done, what's broken]

**Key details:**
[Only include this section if there are paths/snippets/errors that a new Claude instance needs. Omit if everything is covered above.]

**Open questions / next steps:**
[Bullet list of what still needs to be solved or done]

**Note to Claude:** [Optional — only include if there's something unusual about the task or context that a new instance would likely misunderstand]
```

Keep the total block under ~300 words unless the complexity genuinely requires more. When in doubt, cut.
