# Freeport: name conflict, NYFW dates, print costs, platform notes

*10 December 2026. Web search excerpts only: the session's network cannot open the trademark
aggregator or USPTO pages, so every trademark line below is an excerpt to be confirmed by a lawyer in
TSDR before anything is printed with the name.*

## 1. The name: a live FREEPORT registration in class 25 (blocker, worse than we thought)

A search excerpt reports a **live USPTO registration for the word mark FREEPORT in class 25 (clothing),
serial 87299013, registration 5237222, registered 4 July 2017, owner ACADEMY, LTD.** Academy, Ltd. is the
operating company of Academy Sports + Outdoors, a 300-store sporting-goods chain. Its known private labels
(Freely, R.O.W., Magellan Outdoors) do not show a Freeport line on its site today, which suggests the mark may
be lightly used or kept in reserve; that does not make it available. An older FREEPORT registration
(serial 74700560, reg. 2082116) shows as cancelled under Section 8 in April 2020, class not shown in the excerpt.

No streetwear or apparel label trading as "Freeport" turned up in search, and no @freeport apparel account
surfaced, so the conflict is a filing, not a competitor in the market. For a lawyer the questions are:
(a) is 5237222 still live after its 2023 Section 8/15 window, (b) what goods does it actually list,
(c) is "Freeport" as a streetwear label likely to be confused with it, (d) would a composite mark
("Freeport Declaration", "Port of Entry by High Tide") clear.

**So what.** The brief's name lanes need a second runner ready. Candidates that keep the customs idea and
are less likely to collide, to be searched the same way before anyone falls in love: *Port of Entry* (the drop
name promoted to label name), *Declared*, *Bonded*, *Entry* , *Form FP-1*. All artwork so far isolates the word
FREEPORT in a single stamp per piece, so a rename is a one-string change in `tools/freeport_artwork.py` and
`tools/freeport_posts.py`. Decision for Leo: book the lawyer's search now, with the two runners, before the
January run-up starts; nothing in the queue is published until the name is cleared.

Sources: [Markinton record 87299013](https://markinton.com/trademark/freeport-87299013),
[Justia record 74700560](https://trademarks.justia.com/747/00/freeport-74700560.html),
[Academy brands page](https://www.academy.com/all-brands),
[Nolo on class 25](https://www.nolo.com/legal-encyclopedia/trademark-class-25-clothing.html).

## 2. NYFW February 2027: 10 to 16 February

The CFDA's calendar lists Fall/Winter 2027 New York Fashion Week as **Wednesday 10 to Tuesday 16 February
2027**; the full lineup was not published as of mid-November 2026 and CFDA schedules move. A separate
Runway 7 event is listed 10 to 14 February.

**So what.** Our drop day, Thursday 11 February 11:00, sits on day two of the week. Keep it. The run-up
queue and launch email already use that date. Re-check the CFDA calendar in the first week of January.

Sources: [Fashion Week Online guide](https://fashionweekonline.com/new-york-fashion-week-2027-shows-travel-guide),
[RetailBoss calendar](https://retailboss.co/new-york-fashion-week-2026-dates-schedule/).

## 3. Print cost, one colour, 100 tees

National 2026 guides put a one-colour front on 100 standard tees at $2.50 to $15 a shirt all-in, with
the shirt the biggest variable; screen setup is charged per colour per design. No New York shop publishes a
2026 price list. Our pieces are heavier than the guides assume (7.5 oz blanks at roughly $8 to $12 wholesale,
14 oz fleece at $25 to $35), two print positions on 001-03 and 001-05, puff on 001-04.

**So what.** Working estimate for the budget line until quotes arrive: tees $18 to $24 landed per unit,
long sleeve $26 to $32, hoodie $45 to $55, plus the woven labels (about $0.60 to $1.20 each at 500) and
the inside-neck print. At our retail that is a 60 to 70 percent gross margin on tees and about 65 percent
on the hoodie, before samples, photography and shipping. Ask three New York shops for itemised quotes
using the spec sheets in `brands/freeport/spec/`; Leo picks whom to contact.

Sources: [ooShirts cost guide](https://www.ooshirts.com/blog/how-much-does-t-shirt-printing-cost/),
[Underground Shirts 100-shirt guide](https://undergroundshirts.com/blog/how-much-does-custom-screen-printing-cost-for-100-company-t-shirts-with-one-color-front),
[Printable Press pricing](https://www.printablepress.com/screen-printing-pricing-guide/).

## 4. Instagram publishing notes

- Carousel images are cropped to the first image's aspect ratio (default 1:1). All our slides are 4:5, so
  the first slide sets 4:5 and nothing is cropped.
- Meta's 2026 changelog adds an `is_ai_generated` parameter for AI-content disclosure at publish time.
  Our artwork is made by a model, and the pieces say so; `tools/instagram_publish.py` now sends the flag
  by default for the Freeport account and reads an `ai_generated:` field on any queue file.
- Limit: 50 API posts per account per day; a carousel counts as one.

Sources: [Meta content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/),
[Instagram platform changelog](https://developers.facebook.com/docs/instagram-platform/changelog).

## 5. Market read (brand blogs, low trust)

Recurring claims across 2026 trend posts: boxy fits, small front hit with a larger back print, heavier
cotton (240 gsm and up as a "premium" marker), washed finishes, and an "anti-AI" aesthetic strand
(collage, distortion, visible hand). Smaller controlled drops are said to outperform collections.

**So what.** Drop 001 already matches the fit, weight and front/back layout. The anti-AI strand is the
one to watch: a label that says "designed by a model" is swimming against it on purpose, which is a
position, not a problem, as long as the declaration label and the person who clears each piece stay
visible in the story. Keep "Cleared by a person" on every post.

Sources: [Printify trends](https://printify.com/blog/streetwear-fashion-trends/),
[Scummy Bears on oversized tees](https://www.scummybears.com/blogs/news/what-oversized-graphic-tees-are-trending-now),
[Easson Apparel tee trends](https://eassonapparel.com/t-shirt-trends-in-2026/).

Serves: Q1 goal "ship Drop 001" (name blocker, budget) and "audience" (publishing mechanics).
