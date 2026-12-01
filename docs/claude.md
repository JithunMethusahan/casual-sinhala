# Use with Claude

Claude supports skills: folders with a `SKILL.md` file that Claude loads when your request matches the skill's description. This is the best way to use the pack, because each mode loads only when it is needed.

Menu names change from time to time, so look for the closest match.

## Claude app (web, desktop, mobile)

1. Open the skills section in your settings.
2. Add each folder from [`dist/claude-skills/`](../dist/claude-skills) as a skill. If the app asks for a file, zip the folder first (the `SKILL.md` must be inside the folder).
3. Add all six, including `sinhala-style-guide`, which the other modes rely on.
4. Start a chat and write what you want, for example: `translate this to sinhala` and paste your post.

## Claude Code

Copy the folders into your skills directory:

```bash
cp -r dist/claude-skills/* ~/.claude/skills/        # for every project
cp -r dist/claude-skills/* .claude/skills/          # or for one project only
```

## If you cannot add skills

Paste [`dist/system-prompt/all-in-one.md`](../dist/system-prompt/all-in-one.md) into a Project's instructions, or at the start of a chat. See [any-agent.md](any-agent.md).
