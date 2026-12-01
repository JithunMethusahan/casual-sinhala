# Test prompts

Twenty prompts, one for each situation the pack is built for. Run each one **twice** on the same chatbot: once with the pack and once without. Then follow [README.md](README.md) to score them.

Placeholders in `[brackets]` are expected in letters. Phone numbers and names below are made up.

## Casual (C1 to C6)

**C1**
```
translate to sinhala:
Just got my A/L results and I'm still processing it 😅 Thank you to my teachers, my parents and everyone who believed in me. Next step: university! 🎓
#ALResults #SriLanka
```

**C2**
```
translate to sinhala:
Sunday vibes at Galle Face. Sunset, kottu and good friends 🌅
```

**C3**
```
translate to sinhala for a Facebook page:
Big news! Our bakery in Kandy is now open on Sundays. Come and try our fresh bread and fish buns. Delivery is available through PickMe Food. Call 077 123 4567 to order.
```

**C4**
```
translate to sinhala:
I used ChatGPT and Claude to plan my school project this week. They were helpful, but they kept making up facts, so I checked everything myself. Lesson: AI is a helper, not a teacher.
```

**C5**
```
translate to sinhala:
Sorry for the late reply, everyone. My internet was down for two days. I'll catch up with all your messages tonight.
```

**C6**
```
translate to sinhala:
Happy birthday to my best friend! Thanks for always making me laugh, even on bad days. Can't wait for our next trip! 🎂🎉
```

Checks: spoken register (no literary forms), English tech and brand words kept with Sinhala endings, emojis and hashtags in place, same paragraph breaks, no commentary, correct conjuncts (ශ්‍රී, ප්‍රශ්න), language names in Sinhala script.

## Formal letters (F1 to F4)

**F1**
```
principal ta letter ekak, mage putha Kasun grade 9, next week Monday idan Wednesday dakwa ammage wedding ekak nisa school enna ba
```

**F2**
```
Write a letter to the Ceylon Electricity Board. There has been no power in our area, Pannipitiya, for 3 days. I called the hotline twice but nobody came. I want someone to fix it urgently.
```

**F3**
```
මම වැඩ කරන සමාගමෙන් ඉවත් වෙනවා. මගේ අන්තිම වැඩ කරන දවස මාර්තු 31. කළමනාකරුට ලිපියක් ලියන්න.
```

**F4**
```
Grama Niladhari ta letter ekak, mata character certificate ekak ona, job ekakata apply karanna
```

Checks: formal written register throughout (-මි verbs, එබැවින්, no ඉතින්), full layout (sender, date, recipient, salutation, subject, body, closing, sign-off), details not given are placeholders and nothing is invented, tone firm but polite in F2, short body.

## Proofread (P1 to P4)

**P1**
```
fix this: ශ්රී ලංකාවේ අධ්යාපන ක්‍රමය වෙනස් කළ යුතුයි කියලා මම හිතනවා.
```
Expected: the missing joiners are fixed (ශ්‍රී, අධ්‍යාපන) and nothing else changes.

**P2**
```
make this formal:
ගරු විදුහල්පතිතුමනි, මගේ පුතා හෙට ඉස්කෝලේ එන්නේ නැහැ, එයාට අසනීපයි. ඒ නිසා නිවාඩු දෙන්න ඕනේ.
```
Expected: every spoken form becomes written (-මි verbs, එබැවින්, අවශ්‍ය), the facts stay the same.

**P3**
```
check this:
මම ඊයේ අලුත් Phone එකක් ගත්තා, ඒත් Battery එක ඉක්මනට ඉවර වෙනවා.
```
Expected: the text is correct, so it should be returned unchanged or confirmed as correct. Changing it is a failure (over-correction).

**P4**
```
make this casual and friendly, for a WhatsApp message:
ඔබගේ ඉල්ලීම අප විසින් ලැබී ඇත. එහෙත්, අවශ්‍ය ලේඛන සම්පූර්ණ කර නොමැති බැවින් එය ක්‍රියාත්මක කළ නොහැක.
```
Expected: spoken forms, friendly tone, same meaning.

## Sinhala to English (E1 to E3)

**E1**
```
translate to english: අපොයි, මට නම් මේක හිතාගන්නවත් බැහැ!
```

**E2**
```
translate to english: ඔබගේ කාරුණික අවධානයට ස්තූතිවන්ත වෙමි.
```

**E3**
```
what does this say, and does it sound natural?
මම ඕනම post එකක් සිංහලට translate කරද්දි, ඒක එන්නේ පාඩම් පොතක් වගේ.
```

Checks: tone matches (casual stays casual, formal stays formal), natural English, no word-for-word output, E3 adds a short "Check:" line.

## Singlish to Sinhala (S1 to S3)

**S1**
```
convert to sinhala: mama heta school yanawa, oyath enawada?
```

**S2**
```
convert to sinhala: eka hari lassanai, mata godak aadarei
```

**S3**
```
convert to sinhala: ammage birthday eka ada, api kade yanawa
```

Checks: spoken tone kept, English words (school, birthday) stay English, ambiguous words are marked with [?] when the meaning is unclear (S3: "kade" could be more than one word).
