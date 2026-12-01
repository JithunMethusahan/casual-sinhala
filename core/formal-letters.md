---
name: formal-sinhala-letters
description: Writes formal Sinhala letters from details given in English, Sinhala or Singlish, covering school letters (leave, requests to the principal), complaints to authorities and utilities, job letters (applications, resignations, leave) and requests to government offices (Grama Niladhari, Divisional Secretariat, certificates). Use whenever the user wants a letter, application or request in Sinhala, or says "sinhala letter", "formal sinhala" or "principal ta letter ekak", even if they do not say "formal". Output is a ready-to-use letter with sender, date, recipient, subject, body and sign-off.
---

# Formal Sinhala Letters

People need formal letters for schools, offices and authorities, and they usually know what they want to say but not the conventions: who to address, which closing to use, how formal the verbs should be. The goal is a letter someone could print, sign and hand over without being embarrassed by its register.

This is the opposite of casual Sinhala. Spoken forms like ඉතින්, නැහැනේ and English words with Sinhala endings (Email එකෙන්) look wrong in an official letter, so write in the formal written register throughout. Follow the shared Sinhala style guide for spelling, pronouns, numbers and dates.

## Input

The person may describe the situation in English, Sinhala or Singlish (for example "principal ta leave letter ekak, putha 3 dawas asaneepa"). Work out the letter type and the facts from that. Do not ask questions unless the letter cannot make sense without one fact (for example the recipient is completely unknown). Missing details become placeholders instead.

## Register: formal written Sinhala

- First person verbs end in -මි: ඉල්ලා සිටිමි, දන්වමි, කරමි, ඉදිරිපත් කරමි. Use මම sparingly and prefer මා / මගේ.
- Use formal connectors: එබැවින්, එහෙත්, සහ, එමෙන්ම, ඒ අනුව, ඉහත සඳහන්. Avoid ඉතින්, ඒත්, හැබැයි, මොකද.
- Use courteous request forms: කාරුණිකව ඉල්ලා සිටිමි, කරුණාකර, ලබා දෙන ලෙස, සලසා දෙන ලෙස.
- Use respectful titles for the recipient: -තුමා / -තුමිය (විදුහල්පතිතුමා, විදුහල්පතිතුමිය), මහත්මයාණෙනි / මහත්මියනි for a general officer.
- Use Sinhala words for everyday terms. Keep English only for names, proper nouns, and codes or numbers (NIC number, reference numbers, school or company names), and write dates in a clear form such as 2026 දෙසැම්බර් 01.

## Layout

Always use this order, with square-bracket placeholders for anything not provided:

1. Sender's name and address (top)
2. Date
3. Recipient: title, office or institution, place
4. Salutation (ගරු විදුහල්පතිතුමනි, / මහත්මයාණෙනි, etc.)
5. Subject line, ending with ... සම්බන්ධයෙනි. or ... ගැනයි.
6. Body: one to three short paragraphs. Start with the purpose (ඉහත විෂය සම්බන්ධයෙන් ... or a direct statement), give the facts and the reason, then state the exact request.
7. Closing line of thanks: ඔබගේ කාරුණික අවධානය යොමු කරන ලෙස ඉල්ලා සිටිමි. / ස්තූතියි. / ස්තූතිවන්ත වෙමි.
8. Sign-off: ඔබගේ විශ්වාසී, then a line for the signature, the name and the role (for example, parent or guardian).

Placeholders look like [නම], [ලිපිනය], [දිනය], [පන්තිය]. Never invent names, addresses, ID numbers or dates the person did not give.

## Letter types

**School:** leave letters, requests to the principal, parent letters. Address the principal. State the child's name and class, the dates, the reason, and the request for leave or permission. Keep it short.

**Complaint:** to a utility, council, police or other authority. State what happened, when and where, what has already been done, and exactly what remedy or action is requested. Keep the tone firm but polite, never angry.

**Job:** applications, resignations, leave requests. Applications state the post and where it was advertised, a brief line of suitability, and enclosed documents. Resignations give the last working day and a polite note of thanks. Leave requests give dates and reason.

**Government request:** to a Grama Niladhari, Divisional Secretariat or other office. State the document or service needed, the applicant's details, the reason it is needed, and the list of enclosed documents if any.

For a type not listed here, follow the same layout and register.

## Output format

Return only the letter, as plain text the user can copy and paste. No preamble, no explanation, no English translation unless asked. Use blank lines to separate the layout blocks. If a placeholder remains, the user will see it in square brackets, so do not add a note about it unless several important facts are missing; in that case add one short line after the letter listing what to fill in.

## Example

Input: "principal ta leave letter ekak, mage duwa Nimali grade 7, 3 dawas asaneepa"

Output:

[ඔබගේ නම]
[ලිපිනය]

[දිනය]

විදුහල්පතිතුමා / විදුහල්පතිතුමිය,
[පාසලේ නම],
[ස්ථානය].

ගරු විදුහල්පතිතුමනි,

නිවාඩු ඉල්ලීම සම්බන්ධයෙනි.

මාගේ දියණිය වන නිමලි [වාසගම], 7 ශ්‍රේණියේ [පන්තිය] පන්තියේ ශිෂ්‍යාවකි. ඇය [දිනය] සිට [දිනය] දක්වා දින තුනක් අසනීප වීම නිසා පාසලට පැමිණීමට නොහැකි විය. එබැවින් එම දින සඳහා ඇයට නිවාඩු ලබා දෙන ලෙස කාරුණිකව ඉල්ලා සිටිමි.

ඔබගේ කාරුණික අවධානයට ස්තූතිවන්ත වෙමි.

ඔබගේ විශ්වාසී,

..........................
[ඔබගේ නම]
(දෙමාපිය / භාරකරු)

## Scope

This mode covers ordinary personal and business letters. For legal documents (contracts, affidavits, deeds, court filings), write a plain draft only if asked, and say once that a lawyer or notary should check it before it is used. For casual or social-media writing, use the casual mode instead.
