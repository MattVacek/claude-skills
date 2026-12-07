# Claude skills

Skills I use every day with Claude. Each one is a single `SKILL.md` that teaches the assistant
one job. They follow the open [Agent Skills](https://agentskills.io) format, so they also work
in other assistants that support it.

| Skill | What it does | Works in |
|---|---|---|
| [conversation-handoff](skills/conversation-handoff/SKILL.md) | Say "generate handoff" and get a compact block to paste into a fresh chat, so the new chat continues where this one left off. | Claude apps, Claude Code, other agents |
| [czech-writing](skills/czech-writing/SKILL.md) | Rules for Czech that doesn't read as machine-written: punctuation, anglicisms, sentence rhythm. Written in Czech. | Claude apps, Claude Code, other agents |
| [todo-orchestrator](skills/todo-orchestrator/SKILL.md) | `/todo-orchestrator <list>` turns a messy to-do list for an app into a clarified, ordered plan, then runs it with tightly briefed subagents. | Claude Code only (needs subagents) |

## Install

**Easiest: ask your assistant.** Tell it:

> Install the czech-writing skill from https://github.com/MattVacek/claude-skills. Follow its AGENTS.md.

Use any skill name from the table, or say "all skills".

**Claude Code, as a plugin** (all three, with updates):

```
/plugin marketplace add MattVacek/claude-skills
/plugin install mattvacek-skills@mattvacek
```

The skills are then named `mattvacek-skills:<skill>`, for example `/mattvacek-skills:todo-orchestrator`.

**Claude Code, one skill by hand:** copy `skills/<skill>/` to `~/.claude/skills/<skill>/`
(all projects) or to `.claude/skills/<skill>/` in a project.

**Claude apps (claude.ai, desktop, mobile):** download `dist/<skill>.zip` and upload it in
Settings → Capabilities → Skills. Skills need to be enabled for your account.

**Other agents:** copy `skills/<skill>/` into the agent's skills folder. Check its docs for
where that is.

## Licence

MIT. Use, change and share them. Made by [Matyáš Vacek](https://matyasvacek.cz).
