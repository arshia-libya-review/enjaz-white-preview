# Enjaz white SaaS — design spec + copy map

Reference studied: https://nacre-nextjs-template.vercel.app/ (desktop 1440x900, mobile 390x844).
What we borrowed: whitespace, calm type scale, 1px-border cards, 01/02/03 numbered steps, organised header/footer.
What we did NOT borrow: photos, faces, bag/cart, ratings, serif display, cream palette.

## 1. Tokens (as built)
| Token | Value | Use |
|---|---|---|
| page | #FFFFFF | body |
| surface | #F8FAFC | alt sections, chat header, switch track |
| surface-2 | #F1F5F9 | icon squares, incoming bubble |
| border | #E2E8F0 | every card/section rule, 1px |
| navy | #0F172A | headings, body, dark rental card, brand mark |
| muted | #475569 | secondary text, labels |
| olive (CTA) | #3F5E45 (hover #324B37) | primary buttons only |
| gold | #C5A059 | best-plan frame + badge, rental note only |
| radius | card 16 / button 12 / icon 12 | |
| wrap | 1160px, gutter 24px (16px at 390) | |

## 2. Type (Readex Pro + IBM Plex Sans Arabic, dir=rtl)
| Role | Desktop | Mobile 390 | Weight / line |
|---|---|---|---|
| H1 hero | clamp 31–52px (≈52 at 1440) | 31px | 600 / 1.2 |
| H2 section | clamp 23–33px (≈33) | 23px | 600 / 1.32 |
| H3 card / step | 18–19px | 18px | 600 / 1.5 |
| price | 33px (site 27) | 33px | 600, tabular-nums |
| body / lead | 17px | 17px | 400 / 1.85 |
| card body | 15px | 15px | 400 / 1.8 |
| step number | 13px, ls .08em | same | 400, muted |
| FAQ question | 17px | 17px | 500 |

Nacre's rhythm we matched: section padding 96px desktop / 56px mobile; hero 72px top; card padding 24–26px; grid gaps 18–20px (Nacre 16px); steps column gap 34px with a 1px top rule per step.

## 3. Section blueprint (6, in order)
1. **Hero** — 2 columns desktop (1.05fr / .95fr), stacked at ≤900px. Right: eyebrow pill, H1, lead, two CTAs (olive + ghost). Left: chat card, max 420px, header #F8FAFC with 7px olive dot + "متصل الآن", 4 bubbles (in = surface-2, start-aligned; out = white + border, end-aligned), confirmation row with check icon.
2. **Services** — alt background. H2 + sub, 3 equal cards, icon square 44px.
3. **How it works** — 3 numbered steps, 1px top rule, number above title.
4. **Pricing** — alt background. 4 bot plans (grid 4 → 2 → 1). Best plan: 1px gold border + gold badge (navy text on gold). Then "websites (buy)" row of 3, then the navy rental card (2 columns → 1) with gold note.
5. **FAQ** — native `<details>` accordion, 1px bottom rules, chevron rotates.
6. **Closing** — centred band, WhatsApp CTA + trial CTA, phone under in LTR isolate.

Header: sticky 68px (62px at 390), brand mark (SVG) + wordmark, 4 nav links (hidden ≤900px), country switch, olive CTA. Footer: 4 columns (1.5fr + 3×1fr) → 2 → 1, bottom bar with copyright + switch.

## 4. Regions
| | /ly/ | /eg/ |
|---|---|---|
| currency | د.ل | ج |
| WhatsApp | +218 93 177 3632 | +20 109 488 3632 |
| H1 | زبونك يبعث.. وإحنا نردّوا | زبونك بيبعت.. وإحنا بنرد |
| rental line | مش لازم تشري.. أجّر موقعك | مش لازم تشتري.. أجّر موقعك |
| bot chat | ليبية (شوز، حجزهولي، طرابلس) | مصرية (كوتشي، احجزهولي، القاهرة) |

Bot plans (LY / EG): انطلاقة 799 / 3,000 — نمو 999 / 3,900 — احتراف 1,350 / 5,000 (badge الأنسب) — أعمال 2,500 / 10,000.
Websites (buy): تعريفي 599 / 2,699 — تفاعلي 1,799 / 7,999 — مخصص "حسب احتياج مشروعك".
Rental: تعريفي 99 / 449 شهريًا — تفاعلي 299 / 1,299 شهريًا — note: أول دفعة 3 شهور مقدم.

## 5. Copy lives in code
All strings for both dialects sit in `build.py` as `C["ly"]` and `C["eg"]`. Change a string there and run `python3 build.py`.

## 6. Hard rules kept
0 gradients, 0 photos/AI images, 0 marquees, 0 horizontal scroll, 0 tech jargon (API/Webhook/n8n/Chatwoot/Next.js/Postgres/RLS/Evolution/AI models), 0 invented sales numbers.
