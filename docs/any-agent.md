# Use with any chatbot, API or agent

The instructions are plain markdown, so they work anywhere you can set a system prompt or give an agent context.

## The files

| File | When to use it |
|---|---|
| [`dist/system-prompt/all-in-one.md`](../dist/system-prompt/all-in-one.md) | Default. Contains the mode selector, the shared style guide and all five modes. |
| [`dist/system-prompt/all-in-one-compact.md`](../dist/system-prompt/all-in-one-compact.md) | Same, without the worked examples. Slightly shorter. |
| [`dist/single-mode/<name>.md`](../dist/single-mode) | One mode only. Use it when your platform has a short instruction limit, or when your app only ever needs one job (for example only letters). |

## API example

Load the file and send it as the system prompt. The code below is generic: replace the client call with your provider's.

```python
from pathlib import Path

system_prompt = Path("dist/system-prompt/all-in-one.md").read_text(encoding="utf-8")

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": "translate to sinhala: I just got my A/L results 😅"},
]
# send `messages` with your provider's chat call
```

For providers that take the system prompt as a separate field, pass `system_prompt` there.

## Agents that read skill folders

Agents that support the `SKILL.md` format can use [`dist/claude-skills/`](../dist/claude-skills) as is. Copy the folders into the agent's skills directory.

## Tips

- **Test on your own model.** Results differ between models. Run the prompts in [`tests/prompts.md`](../tests/prompts.md) and compare with and without the instructions.
- **Do not edit the files in `dist/`.** Edit `core/` and run `python3 scripts/build.py`.
- **Sinhala uses more tokens than English** with most models, so the prompt is longer in practice than its character count suggests. Use a single-mode file if cost or context is a concern.
