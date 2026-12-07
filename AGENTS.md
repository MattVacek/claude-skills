# Instructions for AI assistants installing these skills

The user wants one or more skills from this repository. Each skill is a folder under
`skills/` containing `SKILL.md`. Install exactly what the user asked for, ask before
overwriting an existing skill with the same name, and don't edit the skill files.

## Available skills

- `conversation-handoff`: works everywhere.
- `czech-writing`: works everywhere. The content is in Czech, and that's intended.
- `todo-orchestrator`: Claude Code only. It needs subagents and is started with
  `/todo-orchestrator`. If the user isn't in Claude Code, say so and don't install it.

## Pick the method for where you are running

**You are Claude Code (or can run its CLI):**
- All skills, with updates: run `claude plugin marketplace add MattVacek/claude-skills`, then
  `claude plugin install mattvacek-skills@mattvacek` (inside a session, use
  `/plugin marketplace add ...` and `/plugin install ...`). Tell the user the skills are named
  `mattvacek-skills:<skill>`, and that they take effect in a new session or after `/reload-plugins`.
- Single skills: copy `skills/<skill>/` to `~/.claude/skills/<skill>/` for all projects, or to
  `<project>/.claude/skills/<skill>/` for one project. Get the files with
  `git clone --depth 1 https://github.com/MattVacek/claude-skills.git` into a temporary
  folder, or download
  `https://raw.githubusercontent.com/MattVacek/claude-skills/main/skills/<skill>/SKILL.md`.

**You are another agent with file access** (Codex, Cursor, Gemini CLI, etc.): copy
`skills/<skill>/` into your own skills directory if you support the Agent Skills format.
If you don't, tell the user and offer to save `SKILL.md` where they can paste it into your
custom instructions.

**You are a chat assistant without file access** (claude.ai, the Claude desktop or mobile app,
ChatGPT, etc.): you can't install it yourself. Give the user the download link
`https://github.com/MattVacek/claude-skills/raw/main/dist/<skill>.zip` and the steps for their
app. In Claude apps that's Settings → Capabilities → Skills → upload the zip, and skills must be
enabled for their account.

## After installing

Tell the user how to trigger the skill:
- conversation-handoff: say "generate handoff" near the end of a long chat.
- czech-writing: triggers on its own when writing formal Czech. It can also be asked for by name.
- todo-orchestrator: `/todo-orchestrator <the list, or a path to a file with it>`.

## Maintainers

After editing anything in `skills/`, run `python3 build_zips.py` and commit `dist/`. Validate
with `claude plugin validate .`.
