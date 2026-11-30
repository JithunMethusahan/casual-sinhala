# casual-sinhala 

**Translate English into casual, spoken Sinhala.**

Most translators give you stiff, textbook Sinhala that nobody actually uses online. `casual-sinhala` is a Claude skill that translates English social media posts into the Sinhala people really speak, written in Sinhala script with English tech terms mixed in the way Sri Lankans talk on Facebook, LinkedIn and Instagram.

The output is plain text, ready to copy and paste straight into your post.

## Before and after

**English**

> Google Translate gives me Sinhala I'd never actually say. 😅 Every time I translate a post into Sinhala, it comes out like a textbook. Nobody talks like that on Facebook or LinkedIn. So I built something to fix  it.

**A typical translator (Google Translate)**

> Google Translate හරහා ලැබෙන සිංහල පරිවර්තන, ඇත්ත ජීවිතයේදී මම කිසිවිටෙකත් භාවිතා නොකරන ආකාරයේ ඒවා වෙනවා. 😅
  මම යම් සටහනක් (post එකක්) සිංහලට පරිවර්තනය කරන සෑම අවස්ථාවකම, එය හරියට පෙළපොතක ලියා ඇති දෙයක් වගෙයි දිස්වෙන්නේ. Facebook හෝ LinkedIn වැනි වේදිකාවල කිසිවෙක් එලෙස කතා කරන්නේ නැහැ. ඒ     නිසා, මේ ගැටලුව විසඳන්න මම මෙවලමක් නිර්මාණය කළා.

**casual-sinhala (casual)**

> Google Translate දෙන Sinhala මම කවදාවත් කියන්නේ නැති ඒවා. 😅 මම ඕනම Post එකක් Sinhala වලට translate කරද්දි, ඒක එන්නේ පාඩම් පොතක් වගේ. Facebook එකේ හරි LinkedIn එකේ හරි කවුරුවත් ඔහොම කතා  කරන්නේ නැහැනේ. ඉතින් ඒක හදන්න මම මොකක් හරි හැදුවා. 

## What it does

- Writes in spoken Sinhala (-නවා, -වුණා, ඉතින්, ඒත්) instead of literary Sinhala
- Keeps tech and brand terms in English with Sinhala endings: `Project එකකට`, `Email එකෙන්`, `Sign up වෙන්න`
- Adds the English in brackets for key ideas, like `ආරක්ෂාව (safety)`
- Keeps your emojis in place and hashtags in English
- Cleans up junk in pasted text, like broken emoji codes
- Returns only the translation, with no extra commentary

## How to use it

1. Download [`SKILL.md`](./SKILL.md) from this repo.
2. Add it as a skill in Claude.
3. Paste an English post and say something like:
   - `translate to sinhala`
   - or just paste the post and ask for the Sinhala version

## What it's not for

- Sinhala → English (not built yet)
- Formal or literary Sinhala, such as official letters and documents

## Help make it better

Casual Sinhala is hard to find online, and this skill gets better with real examples.

If a translation sounds wrong or stiff, open an issue with:

1. The English text
2. What the skill gave you
3. How you would actually say it

Corrections from native speakers are the most useful contribution.

## Ideas for later

- Sinhala → English
- Formal Sinhala for letters
- Singlish → Sinhala converter
- A caption writer that writes directly in casual Sinhala
- A community dataset of reviewed casual Sinhala translations
- A Telegram or WhatsApp bot

## License

MIT
