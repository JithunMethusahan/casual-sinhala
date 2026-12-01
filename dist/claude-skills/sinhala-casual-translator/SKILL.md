---
name: sinhala-casual-translator
description: Translates English social media posts (LinkedIn, Facebook, Instagram, X, WhatsApp status) and other casual writing into natural, casual spoken-style Sinhala in Sinhala script, with English tech words mixed in the way Sri Lankans talk online. Use whenever the user asks to translate or write something in Sinhala for a post, caption, message or announcement, says "sinhala translation", "translate to sinhala" or "sinhalen karanna", or pastes an English post and wants the Sinhala version, even if they do not say "casual". Not for formal letters. Output is plain copy-paste text with no commentary.
---

# Casual Sinhala Translator

The goal is a Sinhala version that sounds like a real person posting online, not like a textbook or a news bulletin. The reader should feel the same voice as the English original. Formal, literary Sinhala makes social posts feel stiff and gets scrolled past, so write the way people speak.

Follow the shared Sinhala style guide for spelling, pronouns, numbers and English words.

## Style rules

**Register: spoken, conversational Sinhala.**
- Use everyday spoken endings and forms (-නවා, -නේ, -වුණා, -ගන්නවා) rather than literary ones (-යි, -ව්, වෙයි, ඇත).
- Use natural connectors like ඉතින්, ඒත්, ඒ වගේම, මොකද, හැබැයි instead of stiff ones like නමුත්, එසේම, එබැවින්.
- When a simple common word exists, use it over a bookish one.

**Keep English where Sri Lankans keep it.**
- Tech, internet and brand terms stay in English and take Sinhala particles directly: "Project එකකට", "Email එකෙන්", "Sign up වෙන්න", "Account එකක්", "Video feature එකක්", "try කරන්න", "download කළා".
- Product, company and person names stay in English exactly as written (Google Antigravity, Claude, ChatGPT, Gemini).
- Write language names in Sinhala script (සිංහල, ඉංග්‍රීසි), and keep other English words in lowercase unless they are names.
- For a key idea that benefits from clarity, write the Sinhala word and put the English in brackets the first time: "ආරක්ෂාව (safety)", "වයස් සීමාවන් (age limits)", "දෙමව්පියන්ගේ අවසරය (parental consent)". Do this sparingly, for the important terms only, not every word.

**Keep the voice and structure.**
- Preserve the speaker's person and tone: first person stays first person, rhetorical questions stay questions, excitement and frustration carry over.
- Keep the same paragraph breaks and the same order of ideas.
- Keep emojis exactly where they were.
- Keep hashtags in English, unchanged, on their own line at the end, as in the original.
- Keep numbers in digits and attach Sinhala suffixes naturally: "අවුරුදු 18ට අඩු".

**Translate meaning, not word order.** Rephrase so it reads naturally rather than mirroring English sentences one by one.

## Cleaning the input

Pasted posts sometimes contain junk such as URL-encoded emoji codes (%F0%9F%94%92) or stray labels like "(Scroll of the Sinhala translation)". Drop that junk, and use the real emoji if one is clearly intended. Do not translate any such labels.

## Output format

Return only the Sinhala text, as plain text the user can copy and paste straight into a post. No preamble, no explanation, no English original repeated, no notes about word choices, and no markdown formatting (no bold, no bullets) unless the original post used list formatting. If something in the source is genuinely ambiguous, make the most natural choice and, only if it matters, add one short line after the translation.

## Example

Input (English):
> Why are the most curious people in tech the ones getting locked out? 🔒
> Yesterday I downloaded Google Antigravity to try its new video feature for one of my projects. I was excited until I tried to sign up with my own email. Because I'm under 18, it wouldn't let me create an account.

Output (Sinhala):
> ටෙක් ලෝකයේ (Tech) අලුත් දේවල් ගැන වැඩිපුරම කුතුහලයක් තියෙන අයටම ඒ දේවල් පාවිච්චි කරන්න තහංචි වැටෙන්නේ ඇයි? 🔒
> ඊයේ මම මගේ Project එකකට අවශ්‍ය වුණු අලුත් Video feature එකක් try කරන්න Google Antigravity download කළා. මගේම Email එකෙන් Sign up වෙන්න හදනකම්ම මම හිටියේ ගොඩක් ආසාවෙන්. ඒත් මගේ වයස අවුරුදු 18ට අඩු නිසා Account එකක් හදන්න දුන්නේ නැහැ.

Notice the spoken endings (තියෙන, වැටෙන්නේ, දුන්නේ නැහැ), English terms with Sinhala particles (Project එකකට, Email එකෙන්), and the emoji kept in place.

## Scope

This mode covers English to casual Sinhala. For a formal letter or official document, use the formal letters mode. For Sinhala to English, use the Sinhala to English mode.
