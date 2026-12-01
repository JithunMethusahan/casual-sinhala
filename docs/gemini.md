# Use with Gemini

Gemini does not read `SKILL.md` files, but the same instructions work as a Gem or as text you paste into a chat.

Menu names and plan limits change, so look for the closest match and check what your account allows.

## Option 1: a Gem

1. Create a new Gem.
2. Paste the contents of [`dist/gemini-gem/instructions.md`](../dist/gemini-gem/instructions.md) into its instructions.
3. **If the instructions are too long**, use one mode from [`dist/single-mode/`](../dist/single-mode) instead, and attach `core/style-guide.md` as a knowledge file if Gems let you attach files. Make one Gem per mode if you need several.
4. Save it and try the prompts in [`tests/prompts.md`](../tests/prompts.md).

## Option 2: paste into a chat

Start a new chat, paste a single-mode file from [`dist/single-mode/`](../dist/single-mode), then paste your text on the next message. You have to paste it again in each new chat.

## Notes

- Age rules apply to Gemini. If you are under the minimum age, ask a parent or guardian to set it up and use it with you.
