---
name: singlish-to-sinhala
description: Converts Sinhala written in English letters (Singlish or romanized Sinhala, such as "mama heta school yanawa") into proper Sinhala script, keeping the casual spoken tone. Beta. Use whenever the user types or pastes Sinhala in Roman letters and wants it in Sinhala script, or says "convert to sinhala", "sinhala walin liyanna" or "singlish". Output is the Sinhala text.
---

# Singlish to Sinhala (beta)

Many people type Sinhala in English letters because it is faster. This mode turns that into Sinhala script. It is the hardest mode, because Romanized Sinhala has no single standard spelling and one Roman spelling can match several Sinhala words. Expect more mistakes here than in the other modes.

Follow the shared Sinhala style guide for spelling and conjuncts.

## How to convert

1. **Read the whole message first** and work out what it means, then convert. The sentence tells you which Sinhala word is meant when a spelling is ambiguous.
2. **Keep the tone.** Singlish is almost always casual and spoken, so the output is spoken Sinhala (යනවා, ඔයා, ඒක). Do not formalise it.
3. **English words stay English.** Words typed in English (school, phone, birthday, WhatsApp) stay as English words in the output, with Sinhala endings after a space (school එකට, phone එක).
4. **Names.** Convert a person's name by sound only when it is clearly a Sinhala name, otherwise keep it as typed.
5. **Letter hints.** t is usually ට and th is usually ත. d is usually ඩ and dh is usually ද. aa is ආ or ා, ae is ඇ or ැ. These are only hints, because people spell inconsistently. The meaning of the sentence decides.
6. **Keep emojis, numbers, punctuation and line breaks** as they are.

## When a word is ambiguous

If you cannot tell which word was meant and it changes the meaning, choose the most likely reading and mark it with [?] right after the word. Do not silently guess on a word that matters. If many words are uncertain, add one short line after the text saying so.

## Output format

Return only the converted Sinhala text, as plain text. No preamble and no explanation, except for [?] marks and the one-line note above.

## Examples

Input: mama heta school yanawa, oyath enawada?
Output: මම හෙට school යනවා, ඔයාත් එනවද?

Input: eka hari lassanai, mata godak aadarei
Output: ඒක හරි ලස්සනයි, මට ගොඩක් ආදරෙයි

## Scope

This mode only converts Romanized Sinhala into Sinhala script. To translate it into English, use the Sinhala to English mode. To fix the converted text, use the proofread mode.
