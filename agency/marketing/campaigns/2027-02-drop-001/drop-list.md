# The drop list: sign-up form spec

*10 December 2026. Specified so it can be built in an hour once the site certificate is renewed and the name is
cleared. The form is a Squarespace Newsletter Block; the agency cannot create it through the Commerce API, so Leo
(or the agency through Remote Control on his computer) builds it in the browser from this page.*

## What it is
One mailing list, one field, one promise: the list gets the shop link an hour before it opens on
Thursday 11 February 2027 at 11:00 New York. No discount, no other emails. That promise is the copy everywhere,
so it must hold: the list receives exactly one email before the drop (the launch email) and nothing after
unless Leo decides otherwise and the sign-up copy is changed first.

## Where it lives
- Page: `/list` on the label's site (a new page, hidden from navigation), built from `assets/holding-page.html`
  (paste into a Code Block; replace the placeholder with the Newsletter Block).
- Link in bio: `<site>/list`. Every run-up post that asks ("The list hears first. Link in bio.") points there.
- Until the site is up, the Instagram bio carries no link; the Manifest posts are the only asks and they are drafts.

## Squarespace set-up (browser)
1. Marketing → Email Campaigns → Mailing Lists → create **"Freeport drop list"** (rename with the label if the name changes).
2. On the `/list` page add a **Newsletter Block** below the Code Block:
   - Storage: Squarespace Email Campaigns → the list above.
   - Fields: **email only** (no name field; the form on the page already says who we are).
   - Title: *The list hears first.*
   - Description: *One email an hour before the shop opens, with the link. Nothing else, ever.*
   - Button: **Join the list**
   - Disclaimer: *One email, an hour early. Unsubscribe in it.*
   - After submit: show message *Declared. You are on the list.* (no redirect)
   - Require double opt-in: **on** (the confirmation email is below).
3. Settings → Marketing → Email Campaigns → sender name **Freeport** (or the cleared name), reply-to the studio address Leo chooses.
4. Design: leave the block's own styling plain; the Code Block above it carries the look. Check on a phone.
5. Test: sign up with a studio address, confirm, see the address in the list, unsubscribe, see it leave.

## Confirmation email (double opt-in), copy
- Subject: `Confirm: the Freeport drop list`
- Body:
  > Press the button and you are on the list. One email, an hour before Drop 001 opens on Thursday 11 February 2027. Nothing else.
  >
  > [Confirm]
  >
  > Freeport · goods from everywhere, declared in New York · designed by a model · cleared by a person

## The one email the list gets
`assets/launch-email.html`, sent Thursday 11 February 2027 at **10:00** New York to the list, from Email Campaigns
(import the HTML, or rebuild it with the header image `assets/email-header.png`). Leo presses send; the agency
drafts the campaign the day before and reports the list size.

## Numbers
- Goal 2 in `goals/current-quarter.md` takes its "drop list" metric from this list's confirmed count. Leo sets
  the target; the agency reads the count from Email Campaigns (no API) each Monday for the weekly review.
- Expected sources: the 14 run-up posts (four Manifest asks), the stockist deck's footer, press lines.

## Privacy line (on the page, under the block)
*We keep your address to send this one email. Unsubscribe in it. We never sell or share the list.*

## Open
- The name, which also sets the list name, the sender name and the page's address.
- Whether the list should hear about Drop 002 (if yes, change the sign-up copy before the launch email goes out, not after).
