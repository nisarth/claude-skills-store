---
name: whatsapp-business-playbook
description: >-
  Set up and run WhatsApp for a small shop or service: business profile, catalogue, quick
  replies, labels, order messages, permission-based offers, festival campaigns, website
  chat links and QR codes, and when to move to the paid platform. Follows WhatsApp's own
  business policy. Use when the user says "WhatsApp marketing", "WhatsApp for my shop",
  "broadcast message", "quick replies", "WhatsApp catalogue", "order on WhatsApp", "wa.me
  link", "festival offer message", or "my WhatsApp number got restricted".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [marketing, whatsapp, small-business, india, messaging, orders]
---

# WhatsApp Business Playbook

For a small shop, WhatsApp is a counter, not a loudspeaker. Fast, clear answers to people who wrote first bring more orders than any broadcast.

## Hard rules
- Claude drafts; the owner sends. No message, broadcast, profile change or group post without an explicit yes for that exact message and list.
- Never use unofficial bulk senders, modified apps or scraped or bought number lists. They break WhatsApp's rules and can cost the shop its number.
- Customer numbers and chats stay in the shop's own records: never in git, a shared sheet or a prompt that does not need them.

## What WhatsApp's policy says
Read 2026-12-26 at https://whatsappbusiness.com/policy (page updated 2026-01-01). Read it again before a campaign.
| Topic | Rule |
|---|---|
| Permission | Message people only if they gave their number **and** agreed to receive messages from the business |
| Stop | Respect every request to stop, and remove that person from the contact list |
| Do not ask for | Full card or bank account numbers, personal ID numbers, other sensitive identifiers |
| Not allowed to sell | Among others: tobacco, drugs, medical and healthcare products, adult products. Alcohol is heavily restricted. Check the list for the shop's own products |
| Automatic replies | Allowed when answering, but the customer must have an easy way to reach a person |

Free app broadcast lists (https://faq.whatsapp.com/861663048350950): up to 256 contacts per list, and only people who **saved the shop's number** receive it. The app's paid "business broadcasts" are a separate feature, only in some countries.

Do not quote open rates or response rates for WhatsApp unless you can name the study. Most figures online have no source.

## Step 1: Profile (one hour, once)
Business name exactly as on the shop and Google listing, category, address with map pin, hours, website, a description in plain words, logo readable at thumbnail size. Use the same details as `india-local-listings`. Turn on two-step verification; the owner keeps the PIN.

## Step 2: Catalogue
Start with the 10 to 20 things people ask for most. Each: clear photo (`phone-product-shoot`), name customers use, pack size, price or "ask for today's price", one line on what it is. A wrong price is worse than none, so hide prices that change daily.

## Step 3: Quick replies
Write for the questions the shop really gets. Ask the owner to read out the last 20 chats, then draft:
| Shortcut | Reply |
|---|---|
| /price | "Today [item] is ₹[__] per [unit]. How much do you need?" |
| /address | Address, landmark, map link, hours |
| /order | "Please send: 1) item and quantity 2) name 3) area 4) pickup or delivery" |
| /delivery | Areas, charge, usual time. Only what the shop really does |
| /pay | Ways to pay. "We never ask for your OTP or card number" |
| /stock | "Let me check and reply in [__] minutes" |
| /bulk | "For a quote: item, quantity, city, date needed" |

Write them in the customer's own language and script mix (`indian-language-content`). End with one question, so the chat moves forward.

- **Greeting**: who we are, hours, what to send to order. Two lines.
- **Away**: when we open and when we will reply. Do not promise "24x7".

## Step 4: Labels as a simple pipeline
New enquiry, Price sent, Order confirmed, Payment pending, Ready or dispatched, Regular customer, Bulk buyer. Each evening clear "Price sent": one polite follow-up, then stop.

## Step 5: Order flow
1. Repeat the order back: items, quantity, total, delivery or pickup, time. Wait for "yes".
2. Payment details typed the same way every time, from the saved reply. Check the money in the bank app, not from a screenshot.
3. "Ready" or "sent" message with who to call.
4. Two days later: "Was everything fine?" If yes, ask for a Google review, the same way for everybody.

## Step 6: Offers people do not block
**Get permission properly.** At the counter, on the bill or website: "Get new arrivals and offers from [Shop] on WhatsApp? Send YES to [number], and save our number." Record date and how they joined. Say how to stop in every offer: "Send STOP and we will not message again."

**Before each broadcast**
- Would a regular customer thank us for this? If not, do not send.
- One message, one offer, one picture, one action, a real end date.
- Right people: bulk buyers and home customers get different messages.
- Send to the shop's own numbers first. Check price, spelling, link and date.
- Starting rhythm: 2 to 4 offers a month. If blocks or "stop" replies rise, send fewer.

```
Namaste [name],
[What is new or special, one line.]
[Price or offer, real end date.]
Reply 1 to order, 2 for the full list.
[Shop], [area]
Send STOP to not get offers.
```
**Festivals**: plan backwards. Stock and photos 4 weeks before, bulk and gift enquiries 3 weeks, home orders 10 days, last-order date 3 days, thank you after. A greeting with no offer is fine once, not from every list.

## Step 7: Bring people into chat
- Link: `https://wa.me/<country code and number, digits only>?text=<encoded message>`, for example `https://wa.me/91XXXXXXXXXX?text=Price%20of%20`.
- A different prefilled text per place (counter, Instagram, product page) shows where the chat came from.
- QR on counter, bag, bill and label. Print it at least 2 cm wide with a white border, and scan the print, not the screen.
- Put the button on product pages with the product name already in the message.

## Step 8: When to move to the paid platform
Only when several people must answer one number, or order updates must go out automatically. Then:
- When a customer writes, a 24-hour window opens for free-form replies. Outside it only approved templates may be sent (policy page above).
- Template types: marketing, utility, authentication (https://developers.facebook.com/docs/whatsapp/pricing). Prices change: read that page, never quote from memory.
- Compare the provider's monthly fee with the hours saved. Ask what happens to the number if the shop leaves.

## Measure weekly, on paper if needed
New chats, orders from chats, average reply time, "stop" requests, and the question asked most often. Put the answer to that last one on the website and in a quick reply.

## Common mistakes
- Adding customers to a group without asking: everyone sees everyone's number.
- "Good morning" pictures from the business number.
- The number lives on one person's phone with no backup.
- Prices sent as a photo of a handwritten list.
- Replying after a day: by then they have bought elsewhere.

## Output
Profile text, catalogue sheet, quick replies in the customer's language, permission wording, message calendar and tracking sheet. Everything as drafts for the owner to approve.

## Related Skills
`indian-language-content`, `phone-product-shoot`, `india-local-listings`, `label-print-files`, `return-refund-policy`, `human-touch`
