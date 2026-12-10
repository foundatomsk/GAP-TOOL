# Instagram credentials and hosting: what the first post needs

*10 December 2026. For Leo, before 6 January 2027. The publisher (`tools/instagram_publish.py`) needs two values
and one place to host images; this page says where each comes from. Confirm the Meta pages live before doing it:
the platform brief (`research/2026-12-10-platform-changes.md`) notes that Meta moves these settings between
releases. Nothing here is typed into chat; the two values go through the session's secure credential form.*

## The two values

| Value | What it is | Where it comes from |
|---|---|---|
| `IG_USER_ID` | the numeric ID of the Instagram professional account | Meta Business Suite or the Graph API Explorer once the account is linked; it is not the handle |
| `META_ACCESS_TOKEN` | a long-lived user token with the Instagram publishing permissions (the content-publishing and basic-read scopes Meta names at the time) | generated in the Meta app for the studio, then exchanged for the long-lived kind (about 60 days; it is refreshed before it expires, which the agency reminds you of in `today.py` once the date is written here) |

## Before the values exist (Leo, in the browser)

1. The Instagram account is a **professional** account (Business or Creator), with the cleared name and handle
   (`profile.md`), avatar and bio set.
2. It is **linked to a Facebook Page** the studio owns (Meta's publishing API goes through the Page link, per the
   publisher's design; confirm live whether Meta's newer Instagram-login route removes this step for our case).
3. A **Meta app** exists for the studio in the Meta developers portal, in the studio's name, with Instagram
   publishing added; the app stays in whatever mode lets the studio's own account publish (development mode
   is enough for an account that is an app tester or admin; going live needs Meta's app review).
4. Generate the token for the studio's account with the publishing permissions, exchange it for a long-lived
   token, and read the account's numeric ID.
5. Enter the two values in the secure form when the session asks; write the **token expiry date** below.
6. A dry run: `python3 tools/instagram_publish.py <approved queue file> --dry-run` shows what would be sent.

The agency cannot do steps 1 to 4: they need your login and your identity on the app. It can sit with you
through them by Remote Control from your computer.

## Hosting the images

The API fetches each image or video from a **public URL** at publish time (`asset_url` in the queue file is
empty until then). Options, in the order the agency would pick:

| Option | How | Trade |
|---|---|---|
| The studio's own site | upload the PNG or MP4 to a hidden page's file storage, copy the URL | nothing new to pay; needs the certificate renewed; files stay public |
| A bucket (S3, R2 or similar) | one bucket, public read, a folder per month | a credential and a small bill; the cleanest for reels |
| A GitHub Pages branch of this repository | the `assets/` PNGs are already in git | public repository needed; not for a private repo |

The publisher fills `asset_url` from wherever you choose; the URL must be reachable without a login and stay up
until Instagram has fetched it (minutes). Reels need the MP4 and the cover both hosted.

## Written here when done

- Token generated: _(date)_ · expires: _(date)_ · refreshed: _(date)_
- Hosting chosen: _(which)_ · base URL: _(not the files, only where)_
- First dry run passed: _(date)_
