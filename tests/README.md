# How to test the pack

The goal is evidence, not a feeling. For each of the 20 prompts in [prompts.md](prompts.md), you compare the output **with** the pack against the output **without** it, and native Sinhala speakers pick the better one without knowing which is which.

## 1. Generate the outputs

For each prompt:

1. Run it on a chatbot **without** the pack and save the reply as `B`.
2. Run the same prompt on the same chatbot **with** the pack and save the reply as `A`.
3. Use a fresh chat each time, so earlier answers do not leak into the next.

Repeat on every chatbot you want to cover (for example Claude, ChatGPT and Gemini). Keep each chatbot's results separate, because the improvement will differ.

## 2. Make it blind

Put each pair into a document or form as **Option 1** and **Option 2**, and shuffle which one is the pack. Keep a private key of which is which. Raters must not know.

## 3. Rate

Give each rater a copy of [scoring-sheet.csv](scoring-sheet.csv) and ask them to fill in, for each prompt and each option:

- **Natural (1 to 5):** would a Sri Lankan actually say or write this?
- **Correct (1 to 5):** are the spelling, grammar and meaning right?
- **Register (yes or no):** is it the right level of formality (spoken for posts, written for letters)?

Then ask which option they prefer overall.

Use at least 3 raters, ideally with different ages and backgrounds (a teacher, a student, a business owner). One rater is a start but not evidence.

## 4. Count

Count how often the pack won overall, and by mode (casual, letters, proofread, English, Singlish). Report it plainly, for example: "Raters preferred the pack in 31 of 40 comparisons, with the biggest gain in letters and the smallest in Singlish."

Also note the cases where it lost. They tell you what to fix next.

## 5. Fix and repeat

Collect the specific lines raters marked as wrong or stiff. Fix the rules in `core/`, run `python3 scripts/build.py`, and run the failing prompts again.

## What to share

Say how many raters you had, how many prompts, and which chatbots. Do not say it "works perfectly". A small, honest result is more credible than a big claim.
