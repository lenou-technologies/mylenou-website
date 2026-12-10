#!/usr/bin/env python3
"""Builds my.lenouai.com (plain HTML) from content/legal.json and the pages below.

Run from the repo root: python3 tools/build.py
The Terms and Privacy text is the same as in the MyLeNou app
(lenoupos repo: customer-app/src/features/legal/texts.ts). When that text
changes, update content/legal.json and run this again.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEGAL = json.loads((ROOT / "content" / "legal.json").read_text(encoding="utf-8"))
EMAIL = "contact@lenouai.com"
COMPANY = "LeNou Technologies LLC"
DESC = "MyLeNou: book your salon visits, check in with one scan, pay from your balance, and keep your points and membership in one app."
APP_STORE = "https://apps.apple.com/app/id6837877881"
PHONE = "(855) 536-6824"
PHONE_TEL = "+18555366824"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def page(name: str, title: str, body: str, active: str = "") -> None:
    def nav(href: str, label: str) -> str:
        cur = ' aria-current="page"' if active == href else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(DESC)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:image" content="https://my.lenouai.com/assets/app-icon.png">
<meta name="theme-color" content="#F8E8E3">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap row">
<a class="brand" href="/" aria-label="MyLeNou home"><img src="/assets/mark.png" alt="" width="30" height="35"><span>MyLeNou</span></a>
<span class="grow"></span>
<nav aria-label="Main">{nav('/support.html', 'Support')}{nav('/privacy.html', 'Privacy')}{nav('/terms.html', 'Terms')}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="row wrapline">
<div class="brand small"><img src="/assets/mark.png" alt="" width="22" height="26"><span>MyLeNou</span></div>
<span class="grow"></span>
<a href="/support.html">Support</a><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Use</a>
</div>
<p class="muted">© 2026 {COMPANY} · Edmond, Oklahoma, USA · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></footer>
</body>
</html>
"""
    (ROOT / name).write_text(doc, encoding="utf-8")


def legal(name: str, key: str, title: str) -> None:
    doc = LEGAL[key]
    toc = "".join(f'<li><a href="#s{i}">{esc(s["h"])}</a></li>' for i, s in enumerate(doc["sections"], 1))
    secs = "".join(
        f'<section id="s{i}"><h2>{i}. {esc(s["h"])}</h2>' + "".join(f"<p>{esc(p)}</p>" for p in s["p"]) + "</section>"
        for i, s in enumerate(doc["sections"], 1)
    )
    body = f"""<section class="wrap legal">
<h1>{esc(doc["title"])}</h1>
<p class="muted">Last updated: {esc(LEGAL["updated"])}</p>
<div class="cols">
<nav class="toc card" aria-label="On this page"><span class="eyebrow">ON THIS PAGE</span><ol>{toc}</ol></nav>
<div class="text">{secs}
<p class="muted note">Each salon you visit also has its own Terms &amp; Policy, shown in the app before you book or check in.</p>
</div>
</div>
</section>"""
    page(name, f"{title} · MyLeNou", body, "/" + name)


FEATURES = [
    ("Book a visit", "Pick a service, a technician or Any Tech, and a time. Change or cancel up to 2 hours before."),
    ("Scan to check in", "At the salon, scan the code on the check-in iPad with your phone. No typing your phone number."),
    ("Call the front desk", "Have a question during your visit? Call the front desk from your seat."),
    ("Pay in the app", "When your service is done, pay and tip from your balance with Face ID, at salons that offer it."),
    ("Points and balance", "See your points, rewards and account balance at each salon, and add money to your balance."),
    ("Membership", "Show your membership card, see your level and share your referral code with friends."),
    ("Shop", "Buy your salon's products in the app and pick them up at the salon."),
    ("Send an e-Gift", "Send a gift to a friend's mobile number. It goes into their balance at the salon."),
    ("Your language", "English, Español, 中文 (简体), 中文 (繁體), Tiếng Việt, 한국어, 日本語, हिन्दी and Tagalog."),
]

home = f"""<section class="hero"><div class="wrap row hero-row">
<div class="hero-text">
<span class="eyebrow">THE APP FOR YOUR SALON VISITS</span>
<h1>Your salon, in your pocket.</h1>
<p class="lead">Book, check in with one scan, pay from your balance, and keep your points and membership in one place, at every salon that uses LeNouPOS.</p>
<div class="row get"><a class="btn" href="{APP_STORE}">Download on the App Store</a><span class="muted">Google Play coming soon</span></div>
</div>
<img class="hero-icon" src="/assets/app-icon.png" alt="MyLeNou app icon" width="220" height="220">
</div></section>
<section class="wrap grid">
{''.join(f'<div class="card"><h2>{esc(t)}</h2><p>{esc(d)}</p></div>' for t, d in FEATURES)}
</section>
<section class="wrap band"><div class="card">
<h2>For salons</h2>
<p>MyLeNou works with salons that use LeNouPOS. Salon owners can learn more at <a href="https://pos.lenouai.com">pos.lenouai.com</a>.</p>
</div></section>"""
page("index.html", "MyLeNou · Your salon, in your pocket", home, "/")

FAQ = [
    ("How do I sign in?", "Type your mobile number. We text you a 6-digit code. There is no password."),
    ("How do I add my salon?", "Tap Add a Salon on the Home tab and type the salon's name or city."),
    ("How do I change or cancel a booking?", "Open Bookings, tap the visit, then Change or Cancel. This works up to 2 hours before the visit; after that, please call the salon."),
    ("How do I check in at the salon?", "On the Home tab tap Scan to Check In, then point your phone at the code on the check-in iPad. The code changes every few seconds, so a photo of it will not work."),
    ("How do I pay in the app?", "When your service is done, MyLeNou shows Ready to pay. Pick a tip and confirm with Face ID or your phone's passcode. If your balance is not enough, the rest is paid at the front desk. Not every salon offers this."),
    ("How do I use my membership?", "Open your salon in MyLeNou and show your membership card at the front desk, or pay in the app. Each salon sets its own membership levels and rules."),
    ("My points or balance look wrong.", "Points, balances, gift cards and memberships are kept by each salon. Please ask the salon's front desk; they can see your history."),
    ("How do I stop notifications or offers?", "Profile › turn off Visit reminders and updates, or Offers from my salons. For text messages, reply STOP."),
    ("How do I delete my account?", "Profile › Delete Account. Your MyLeNou account and app settings are removed. Each salon keeps its own visit and payment records for its business and tax duties; ask the salon if you want those removed."),
    ("Who runs MyLeNou?", f"{COMPANY}, Edmond, Oklahoma. Each salon provides its own services and sets its own prices and policies."),
]
support = f"""<section class="wrap legal">
<h1>Support</h1>
<p class="lead">Questions about a booking, a service or your points? The quickest help is the salon itself: please call or visit the salon.</p>
<div class="card contact"><h2>Contact us</h2><p>For the app itself (sign-in, a bug, your account): call or text LeNou Support at <a href="tel:{PHONE_TEL}">{PHONE}</a>, or email <a href="mailto:{EMAIL}?subject=MyLeNou%20support">{EMAIL}</a>.</p></div>
<div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)}</div>
</section>"""
page("support.html", "Support · MyLeNou", support, "/support.html")

legal("privacy.html", "privacy", "Privacy Policy")
legal("terms.html", "terms", "Terms of Use")

page("404.html", "Page not found · MyLeNou", """<section class="wrap legal"><h1>Page not found</h1>
<p class="lead">This page does not exist. <a href="/">Go to the home page</a>.</p></section>""")
print("built")
