# Use with ChatGPT

ChatGPT does not read `SKILL.md` files, but the same instructions work as a custom GPT or as text you paste into a chat.

Menu names and plan limits change, so look for the closest match and check what your plan allows.

## Option 1: a custom GPT (best, if your plan allows it)

1. Create a new GPT and open its configuration.
2. Paste the contents of [`dist/chatgpt-custom-gpt/instructions.md`](../dist/chatgpt-custom-gpt/instructions.md) into the instructions box.
3. **If the box says the text is too long**, use a shorter version: paste one mode from [`dist/single-mode/`](../dist/single-mode) (for example the casual translator), and attach `core/style-guide.md` as a knowledge file if your plan lets you attach files. Make one GPT per mode if you need several.
4. Save it and try the prompts in [`tests/prompts.md`](../tests/prompts.md).

## Option 2: paste into a chat (works everywhere)

Start a new chat, paste a single-mode file from [`dist/single-mode/`](../dist/single-mode), then paste your text on the next message. This needs no setup, but you have to paste it again in each new chat.

## Notes

- ChatGPT may follow long instructions less closely than a skill that loads only when needed. If the style drifts, use a single-mode file.
- Age rules apply to ChatGPT. If you are under the minimum age, ask a parent or guardian to set it up and use it with you.
