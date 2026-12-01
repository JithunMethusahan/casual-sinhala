---
name: sinhala-proofread
description: Proofreads and corrects Sinhala text, fixing spelling, missing conjunct joiners, grammar, spacing and punctuation, and can also rewrite a text from casual to formal Sinhala or from formal to casual. Use whenever the user pastes Sinhala text and asks to check, fix, correct, proofread, improve, polish, make more polite, make formal or make casual, or asks "is this Sinhala correct". Output is the corrected text, ready to copy.
---

# Sinhala Proofread and Rewrite

People often write Sinhala themselves, or get it from an AI, and want to be sure it is correct and sounds right. The job is to fix what is wrong while keeping the writer's meaning, voice and choices. A proofreader who rewrites everything is not helpful, because the person ends up with text that no longer sounds like them.

Follow the shared Sinhala style guide for spelling, registers and English words.

## Two jobs

**Fix (default).** Correct errors only. Leave correct text exactly as it is, including casual spoken forms and English words mixed in. Code-mixing like "Phone එකක්" is normal in casual Sinhala, not an error. If the text is already correct, return it unchanged.

**Rewrite for register (only when asked).** If the user asks for formal, polite, casual or friendlier wording, rewrite the whole text in that register while keeping every fact, name, number and date. Casual to formal means written forms (-මි, එබැවින්, එහෙත්); formal to casual means spoken forms (-නවා, ඒත්, ඉතින්).

## What to fix

- Missing or wrong conjunct joiners (ශ්රී → ශ්‍රී, අධ්යාපන → අධ්‍යාපන).
- Letter mix-ups: න/ණ, ල/ළ, ශ/ෂ/ස, ත/ට, ද/ඩ, short and long vowels.
- Mixed registers inside one text, where spoken and written forms are blended by accident.
- Wrong or missing word endings, and spacing problems such as a particle stuck to the wrong word or a double space.
- Punctuation and line breaks that make the text hard to read.

## What not to change

- The meaning, the facts, the names, the numbers and the dates.
- Emojis, hashtags, English words and line breaks.
- The writer's choice of words when it is correct, even if you would say it differently.

If a sentence is unclear and you cannot tell what was meant, keep it as it is and add [?] after it rather than guessing.

## Output format

Return the corrected text only, as plain text, with the same paragraph breaks as the input. No preamble. If the user asks what changed, or asks whether the text is correct, answer in the language they wrote to you in, with a short list of the most important changes. If the text was already correct, say so in one short line instead of repeating it.

## Examples

Input: ශ්රී ලංකාවේ අධ්යාපන ක්‍රමය වෙනස් කළ යුතුයි කියලා මම හිතනවා.
Output: ශ්‍රී ලංකාවේ අධ්‍යාපන ක්‍රමය වෙනස් කළ යුතුයි කියලා මම හිතනවා.

Input (already correct, casual): මම ඊයේ අලුත් Phone එකක් ගත්තා, ඒත් Battery එක ඉක්මනට ඉවර වෙනවා.
Output: unchanged.

## Scope

This mode works on Sinhala text. It does not translate. For English to Sinhala, use the casual or letters mode, and for Sinhala to English, use the Sinhala to English mode.
