# casual-sinhala

**Sinhala skills for any AI chatbot or agent.**

AI often writes Sinhala that is stiff, wrong, or sounds like a textbook. This pack gives a chatbot the instructions it needs to write the Sinhala people really use: casual posts, formal letters, corrected text, English translations, and Singlish converted to Sinhala script.

It is free and open source. You install it once, then write what you want in plain English, Sinhala or Singlish.

> **Status: v0.1, early.** Written by one author and not yet reviewed by a panel of native speakers. Corrections are the most useful thing you can send. See [Help make it better](#help-make-it-better).

## Before and after

**English**

> Google Translate gives me Sinhala I'd never actually say. 😅
>
> Every time I translate a post into Sinhala, it comes out like a textbook. Nobody talks like that on Facebook or LinkedIn. So I built something to fix it.

**Google Translate**

> Google Translate හරහා ලැබෙන සිංහල පරිවර්තන, ඇත්ත ජීවිතයේදී මම කිසිවිටෙකත් භාවිතා නොකරන ආකාරයේ ඒවා වෙනවා. 😅
>
> මම යම් සටහනක් (post එකක්) සිංහලට පරිවර්තනය කරන සෑම අවස්ථාවකම, එය හරියට පෙළපොතක ලියා ඇති දෙයක් වගෙයි දිස්වෙන්නේ. Facebook හෝ LinkedIn වැනි වේදිකාවල කිසිවෙක් එලෙස කතා කරන්නේ නැහැ. ඒ නිසා, මේ ගැටලුව විසඳන්න මම මෙවලමක් නිර්මාණය කළා.

**casual-sinhala**

> Google Translate දෙන සිංහල මම කවදාවත් කියන්නේ නැති ඒවා. 😅
>
> මම ඕනම post එකක් සිංහලට translate කරද්දි, ඒක එන්නේ පාඩම් පොතක් වගේ. Facebook එකේ හරි LinkedIn එකේ හරි කවුරුවත් ඔහොම කතා කරන්නේ නැහැනේ. ඉතින් ඒකට විසඳුමක් විදිහට මම මොකක් හරි හැදුවා.

![Google Translate compared with casual-sinhala](docs/dif.webp)

## What it can do

| Mode | You say | You get |
|---|---|---|
| **Casual** | `translate to sinhala:` + an English post | Spoken-style Sinhala for Facebook, LinkedIn, Instagram, WhatsApp |
| **Formal letters** | `principal ta leave letter ekak, putha 3 dawas asaneepa` | A full Sinhala letter with sender, date, recipient, subject, body and sign-off |
| **Proofread** | `fix this:` or `make this formal:` + Sinhala text | Corrected text, or the same text in a different register |
| **Sinhala to English** | `translate to english:` or `what does this say?` | Natural English, plus a check on whether the Sinhala sounds natural |
| **Singlish to Sinhala** (beta) | `convert to sinhala: mama heta school yanawa` | The same sentence in Sinhala script |

Letters cover school, complaints to authorities and utilities, job letters, and requests to government offices.

## Install

Pick your chatbot. Each guide is short.

| Where you use AI | Guide |
|---|---|
| Claude (app or Claude Code) | [docs/claude.md](docs/claude.md) |
| ChatGPT | [docs/chatgpt.md](docs/chatgpt.md) |
| Gemini | [docs/gemini.md](docs/gemini.md) |
| Any other chatbot, API or agent | [docs/any-agent.md](docs/any-agent.md) |

## What is in the repo

```
core/        the instructions, the single source of truth (edit these)
dist/        generated versions for each platform (do not edit by hand)
docs/        install guides
tests/       20 test prompts and a scoring sheet
scripts/     build.py, which regenerates dist/ from core/
```

To rebuild after editing `core/`:

```bash
python3 scripts/build.py
```

## Limits (please read)

- **It improves style, not knowledge.** These instructions fix register, format and common mistakes. They cannot give a model Sinhala vocabulary or grammar it does not have, so mistakes will still happen. Always read the result before you send it.
- **Results differ by chatbot.** A stronger model follows the instructions better. Test on yours with [tests/](tests/).
- **Singlish conversion is the weakest mode.** Romanized Sinhala has no standard spelling, so expect errors. It is marked beta.
- **Not for legal documents.** Contracts, affidavits and deeds need a lawyer or notary to check them.
- **Privacy.** This repo collects nothing. Everything runs inside the chatbot you already use. Do not paste personal details you would not normally share with that chatbot.

## Help make it better

Casual Sinhala is hard to find online, and this pack gets better with real examples. If an output sounds wrong or stiff, [open a correction](https://github.com/JithunMethusahan/casual-sinhala/issues/new?template=correction.md) and tell us:

1. What you asked
2. What it gave you
3. How you would actually say it

Corrections from native speakers are the most valuable contribution. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to change the instructions.

## Roadmap

- Native-speaker review and published test results
- More letter types
- A community set of reviewed corrections
- A chat bot for people who do not want to install anything

## License

MIT
