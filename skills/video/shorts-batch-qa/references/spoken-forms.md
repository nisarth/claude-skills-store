# Spoken forms for TTS

These fixes were found with an espeak-based English voice (Kokoro). Other engines differ: test yours. Change only the voiced text; captions keep digits and real spellings.

| Written | Misread as | Voice this instead |
|---|---|---|
| 1867 (year) | one thousand eight hundred sixty seven | eighteen sixty seven |
| 1600s | one thousand six hundred z | sixteen hundreds |
| 120s | one hundred twenty z | one-twenties |
| 1976 | nineteen hundred seventy six | nineteen seventy six |
| January 19 | January nineteen | January nineteenth |
| 1 August | | the first of August |
| $300 | dollar three hundred | 300 dollars |
| $7.2M | | 7.2 million dollars |
| 100 dollars bill | | 100-dollar bill |
| Mark II | Mark Roman two | Mark Two |
| World War II | | World War Two |
| QWERTY | cue-WUR-tee | Kwerty |

## Rules
- Years 1001 to 1999 and decades become words. 2000 onward already sounds natural.
- A four-digit number followed by a unit (km, kg, people, years, dollars, words) is a quantity, not a year. Write quantities with a thousands comma so they are never voiced as years.
- Order matters: respell names, then dates, then money, then decades, then years.
- Phone numbers are spoken digit by digit, so caption timing must weight them that way (captions drifted up to 2 s when it did not).

## Pronunciation list
Keep one file of `"Written": "Said"` pairs. Add a pair each time review reports a wrong name, and phonemize new names before rendering. Examples that needed it: Diomede, Gagarin, Baikonur, Maldives, Croesus, Gustave, Kazakhstan.

Re-voice every already-approved but not-yet-posted video after a rule changes, then run review again.
