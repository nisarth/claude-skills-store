---
name: indian-language-content
description: >-
  Write, adapt and check marketing and website content in Hindi, Gujarati, Hinglish and
  other Indian languages so it reads like a local person wrote it, and make sure the script
  displays correctly in images, video captions, PDFs, print and websites. Use when the user
  says "in Hindi", "in Gujarati", "Hinglish", "translate for my customers", "regional
  language post", "Gujarati text is broken", "hreflang for Hindi", or "Hindi voiceover".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [writing, hindi, gujarati, hinglish, localization, india, typography]
---

# Indian Language Content

Translated copy sounds like a government notice. Write for how the customer talks at the counter, then have a native speaker read it aloud.

## Step 1: Choose language, script and mix
| Audience and place | Usually fits | Confirm by |
|---|---|---|
| Local shop customers, print | Regional language in its own script, common English words kept | Reading the shop's real chats and boards |
| WhatsApp chat | Whatever the customer typed, same script | Mirror their last message |
| Instagram, young buyers | Hinglish or mixed, Roman script | Comments on similar local pages |
| Business buyers, several states | Simple English, or English plus Hindi | Asking the client |
| Legal, safety, price terms | Clear formal language, checked by a person | Always |

Do not assume from the state alone. Ask, or look at evidence.

## Step 2: Write, do not translate
1. Write the point in one plain sentence.
2. Say it aloud to one customer in that language. Write that down.
3. Keep words people really use in English: price, delivery, offer, online, WhatsApp, pack.
4. Then compare with the English for facts only: numbers, conditions and dates must be identical.

| Trap | Instead |
|---|---|
| Heavy Sanskrit-based words nobody says | The word used in the shop |
| English sentence order | Natural order, verb at the end |
| English slogans or puns translated word for word | A new line with the same effect |
| Mixing आप and तुम, or તમે and તું | Pick one and keep it. आप and તમે are safe for customers |
| Wrong gender for things (Hindi has two, Gujarati three) | Native check of every noun with its adjective and verb |
| Literal idioms | Leave them out |
| Same text in all languages of a region | Local names for products differ: ask the shop |

Search terms: people often type regional words in Roman letters with several spellings. Collect real ones from Search Console, site search and chats, use the main one naturally, and do not stuff the variants.

## Step 3: Numbers, money, dates
- Indian grouping: 1,00,000 and ₹1,25,000. Say lakh and crore in copy.
- Choose Western digits (1 2 3) or local digits (१ २ ३, ૧ ૨ ૩) and keep to one. For prices, phone numbers and codes Western digits are the safer choice.
- Dates: 15 August 2027, not 08/15.
- Units and legal names on labels stay exactly as the rules require.

## Step 4: Make the script display correctly
Indian scripts join and reorder letters. Software without proper text shaping prints broken text that still looks "fine" to someone who cannot read it.

| Place | Known problem | Do this |
|---|---|---|
| Images made with Python (Pillow) | Joined letters break without a shaping engine | Render HTML in a headless browser and take a screenshot, or use Pillow with Raqm and check it |
| Video text with FFmpeg | `drawtext` shapes only the first script in the line. Tested 2026-12-26 on FFmpeg 9.1: Hindi alone was right, but "Offer" followed by Hindi, or Hindi followed by Gujarati, came out broken | Use the `subtitles` filter (libass) with a named font: the same mixed line was right. Or one `drawtext` per script. Then look at frames |
| PDF | Looks right, copies as garbage | Export from a browser or Word, embed fonts, test copy and paste |
| Label and older design software | Non-Unicode fonts need special typing | Find out which font system the file uses. Never mix the two |
| Website | Missing letters fall back to another font | Load the script's own font (Noto, Mukta, Hind, Hind Vadodara, Baloo) and set `lang` |

Test with hard words, not simple ones: Hindi क्षत्रिय, श्री, र्ग, द्ध; Gujarati ક્ષ, શ્રી, ર્ગ, દ્ધ. Open the finished file and compare letter by letter with the typed text.

Design: these scripts need more line height than English (try 1.6 to 1.8), have marks above and below the line that tight boxes cut off, and should not be letter-spaced. Avoid fake bold and italic. They often need a slightly larger size to look equal beside English.

## Step 5: Website in more than one language
- One language per URL (`/hi/`, `/gu/`), translated title, description, headings, alt text and buttons.
- `<html lang="hi">` or `gu`; `hreflang` on every version pointing to all versions and itself.
- A visible switch showing each language's own name (हिन्दी, ગુજરાતી). Do not redirect by location.
- Publish a page only when it is fully translated and checked. Unreviewed machine translation at scale is a quality risk.

## Step 6: Voiceover
- Make a 15 second sample with the hardest words, names and numbers, and let the user choose the voice before producing a batch.
- Write numbers as spoken words in the script for the voice, digits in the captions.
- Voice text in native script with Roman captions is a workable mix for young audiences.
- Listen for dropped or repeated words. Claude cannot hear it, so a native speaker must.

## Step 7: Native check (required before publishing)
Claude can write well in these languages and still miss what sounds odd locally. Send this:
```
Please read this aloud and mark:
1. Any word you would not say to a customer
2. Anything rude, too formal or too childish
3. Wrong product names for our area
4. Letters that look broken in the picture
5. Any price, date or condition that differs from the English
```
Record who checked and when. If nobody has checked it, say "not checked by a native speaker" when handing over.

## Output
Text by language in one table (English meaning, Hindi, Gujarati, notes), rendered files opened and checked, and the native-check status.

## Related Skills
`whatsapp-business-playbook`, `localization-design`, `blog-multilingual`, `label-print-files`, `shorts-batch-qa`, `human-touch`
