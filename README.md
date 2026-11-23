# my.lenouai.com

The public website of **MyLeNou**, the customer app of LeNouPOS salons (LeNou Technologies LLC): home page, Support, Privacy Policy and Terms of Use (the links Apple needs for the App Store).

- Plain HTML, no build server, no trackers, no secrets. Hosted on GitHub Pages; DNS for `my` stays at Porkbun (CNAME to `lenou-technologies.github.io`).
- The pages are made by `python3 tools/build.py`. Edit the page text in `tools/build.py`, the look in `assets/site.css`.
- **Privacy Policy and Terms** come from `content/legal.json`, which is a copy of the text inside the app (`lenoupos` repo: `customer-app/src/features/legal/texts.ts`). Keep both the same: change the app text, copy it into `content/legal.json`, run the build.
