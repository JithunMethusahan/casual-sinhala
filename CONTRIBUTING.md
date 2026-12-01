# Contributing

The most useful contribution is a correction from a Sinhala speaker. You do not need to know how to code.

## Report a correction

Open an issue using the **Correction** template. Tell us:

1. What you asked the AI (the English text or the request)
2. What it gave you
3. How you would actually say or write it

Even one sentence helps.

## Change the instructions

1. Edit the files in `core/`. These are the source of truth.
2. Run `python3 scripts/build.py` to regenerate `dist/`.
3. Do not edit anything in `dist/` by hand, because the next build overwrites it.
4. Run the prompts in `tests/prompts.md` that relate to your change, and note the result in your pull request.

## Guidelines

- Explain the reason for a rule, not just the rule. The AI follows rules better when it knows why.
- Prefer a general rule over a fix for one sentence.
- Keep the instructions short. Every added line costs the user context.
- Do not add copyrighted text or personal information to the examples.
