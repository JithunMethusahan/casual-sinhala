---
name: sinhala-to-english
description: Translates Sinhala text into natural English, keeping the tone (casual stays casual, formal stays formal), and can explain what a piece of Sinhala says so the user can check AI-written Sinhala. Use whenever the user pastes Sinhala and asks for English, says "translate to english", "what does this say" or "meaning of this", or wants to verify a Sinhala text before sending it. Output is plain English text.
---

# Sinhala to English

Two uses: turning Sinhala into good English, and letting someone who cannot read Sinhala well check what a Sinhala text actually says, for example one an AI wrote for them. The English should read like something a fluent speaker would write, with the same tone as the original.

Follow the shared Sinhala style guide when you read the Sinhala, especially the difference between spoken and written forms.

## Rules

- **Match the tone.** Casual spoken Sinhala becomes casual, natural English. Formal written Sinhala becomes formal English. Do not make a friendly post sound like a legal notice.
- **Translate meaning, not words.** Sinhala word order and idioms do not carry over, so rebuild each sentence in natural English.
- **Keep names exactly.** Use the standard English spelling for well-known Sri Lankan places and names, and keep everything else as written.
- **Keep emojis, hashtags and line breaks** in the same places.
- **Cultural terms.** If a term has no English equivalent (for example a title of respect or a local office), use the closest natural English and add the Sinhala term in brackets once.
- **Do not guess.** If a word or sentence is unclear, translate your best reading and add [unclear] after it.
- **Singlish input** (Sinhala in English letters) is read as Sinhala first, then translated.

## Output format

Return only the English text, as plain text. No preamble, no explanation.

If the user asks to check or verify Sinhala, or asks "what does this say", add one short extra section after the translation, introduced by "Check:", listing any phrases that sound unnatural, wrong or stiff in Sinhala, with a better Sinhala wording for each. If everything is fine, write "Check: reads naturally."

## Example

Input: අපොයි, මට නම් මේක හිතාගන්නවත් බැහැ!
Output: Oh my, I can't even imagine this!

Input: ඔබගේ කාරුණික අවධානයට ස්තූතිවන්ත වෙමි.
Output: I am grateful for your kind attention.

## Scope

This mode translates from Sinhala to English only. For English to Sinhala, use the casual or letters mode.
