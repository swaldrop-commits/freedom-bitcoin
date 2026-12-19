#!/usr/bin/env python3
"""Builds the Freedom Bitcoin static site into ../docs (GitHub Pages serves docs/).
Edit content here and re-run:  python3 src/build.py"""
import json, os, re, csv, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "docs")
SITE = "https://www.freedom-bitcoin.com"
YEAR = datetime.date.today().year
TODAY = datetime.date.today().isoformat()

# Forms post to FormSubmit.co (free). FORM_TO gets each submission; FORM_CC get copies.
# After FormSubmit's activation email is confirmed, replace FORM_TO with the private code it gives (hides the address).
FORM_TO = "swaldrop@gmail.com"
FORM_CC = ""  # testing: Steve only. When he OKs it: "cbrjosh@aol.com,info@polymerbit.com"
USE_CUSTOM_DOMAIN = False  # True once freedom-bitcoin.com DNS points at GitHub Pages (writes docs/CNAME)
GA_ID = ""  # optional Google Analytics 4 id, e.g. "G-XXXXXXX"

BIZ = {"name": "Freedom Bitcoin", "domain": "Freedom-Bitcoin.com"}

# Limited-edition production run (shown on the home page).
MINTAGE = [
    (".01 BTC", "Silver (prototype)", 300),
    (".005 BTC", "Silver", 400),
    (".10 BTC", "Silver", 100),
    (".10 BTC", "1 oz Gold", 25),
    (".25 BTC", "1 oz Gold", 10),
]

# Coin address lists live in src/data/addresses_01.json and addresses_005.json
# (serial, identifier, address). Each page also gets a downloadable CSV.
COIN_LISTS = [
    {"file": "01_addresses.html", "label": ".01", "data": "addresses_01.json", "nav": ".01 Public Addresses"},
    {"file": "005_addresses.html", "label": ".005", "data": "addresses_005.json", "nav": ".005 Public Addresses"},
]
EXPLORER = "https://www.blockchain.com/explorer/addresses/btc/"

BITCOIN_101 = [
    ('Start Here: Understand the Problem', [
        ('U.S. Debt Clock – Live View of National Debt', 'https://www.usdebtclock.org/'),
        ('The Debt Clock and Its Ominous Forecast – James Lavish', 'https://www.jameslavish.com/p/the-debt-clock-and-its-ominous-forecast?r=hnmp0&utm_medium=web'),
        ("What's a Debt Spiral, and is the U.S. Already in One?", 'https://www.jameslavish.com/whats-a-debt-spiral'),
    ]),
    ('The Bitcoin Path: Watch in Order', [
        ("What's the Problem?", 'https://youtu.be/YtFOxNbmD38?si=EDzwCqlNJYfY7QU9'),
        ('Intro to Bitcoin – Jack Mallers', 'https://www.youtube.com/watch?v=d7ID3fKAFQM'),
        ("How Money and Banking Work (and Why They're Broken)", 'https://youtu.be/jk_HWmmwiAs?si=--4MKy24BOcyXGbZ'),
        ('Bitcoin for Beginners (2023)', 'https://youtu.be/IQHLpdWvyK4'),
        ('Introduction to Bitcoin', 'https://www.youtube.com/watch?v=l1si5ZWLgy0&list=TLPQMjQxMTIwMjOEXIyUGSkBmA&index=4'),
        ('Milton Friedman – Money and Inflation', 'https://www.youtube.com/watch?v=B_nGEj8wIP0'),
    ]),
    ('Why Bitcoin?', [
        ('Why Invest in Bitcoin', 'https://www.youtube.com/watch?v=hE-HqcaAJXg'),
        ('Bitcoin in One Lesson – Parker Lewis', 'https://www.youtube.com/watch?v=L3rIEiZRgYA&list=TLPQMDMwMTIwMjRoJxz6lzRKrA&index=5'),
        ('The Bitcoin Journey', 'https://www.youtube.com/watch?v=qVuFX0LkNDQ'),
        ('Bitcoin = Money + Time + Energy + Information', 'https://youtu.be/DLsIcIoLSsI?si=Izf9ku9cQU-ZxkXp'),
        ('The Bitcoin Effect', 'https://www.youtube.com/watch?v=2vrE_PFyHF8'),
        ("Bitcoin Can't Lose", 'https://youtu.be/zSx7TUYdLxc'),
    ]),
    ('How Bitcoin Works', [
        ('But How Does Bitcoin Actually Work?', 'https://youtu.be/bBC-nXj3Ng4'),
        ('Why Does Bitcoin Use Blockchain?', 'https://youtu.be/MvgFRKyRtqs'),
        ('Bitcoin Mining 101', 'https://youtu.be/ACAn_yL-Too?si=FmkeZYNggQMabGVJ'),
        ('Ultimate Bitcoin Use Cases', 'https://www.youtube.com/watch?v=TI3Xcei8d_I&t=1s'),
        ('How Bitcoin Wallets Are Structured', 'https://youtu.be/ZfvKrTlw8TE?si=PdAp3YdQWM9Sj2zt'),
        ("Anyone Can Audit Bitcoin's Supply", 'https://youtu.be/vEWl6sXLpAU?si=_OFLrdncF97CZ_45'),
        ("Auditing Bitcoin's Supply Live", 'https://www.youtube.com/watch?v=zBlrSMIzx6w'),
    ]),
    ('Wallets & Tutorials', [
        ('Sparrow Wallet Tutorial', 'https://www.youtube.com/watch?v=GSHyKTigNQY'),
        ('BTC Sessions (YouTube)', 'https://www.youtube.com/@BTCSessions'),
        ('Southern Bitcoiner', 'https://www.youtube.com/@SouthernBitcoiner'),
        ('Bitcoin University', 'https://www.youtube.com/@Bitcoin_University'),
        ('Ian Major', 'https://www.youtube.com/@IanMajor'),
    ]),
    ('Bitcoin & the Global Economy', [
        ('Bitcoin Is Not a Hedge – Presentation + Q&A', 'https://www.youtube.com/watch?v=Z6qzEYxBYcQ'),
        ('Defending Bitcoin in DC', 'https://youtu.be/PNPENAsx-FY'),
        ('The Fight for the Future of Money', 'https://youtu.be/HljpEfw8M5o'),
        ('Fixed Income Bitcoin Revolution', 'https://youtu.be/FusKoeWmDzY'),
        ('Banking the Unbanked', 'https://youtu.be/rSSnyJpFNZU'),
        ('Making Bitcoin More Accessible', 'https://www.youtube.com/watch?v=pyGfi-3IaXU'),
        ('Bitcoin & the U.S. Debt Problem', 'https://youtu.be/94XKgDwl7H4'),
    ]),
    ('Fiat System & Inflation', [
        ('How Inflation is Stealing Your Wealth', 'https://youtu.be/RuCqFjU9Wi4'),
        ('QE Infinity', 'https://youtu.be/ONSk7DMsxNk'),
        ('How Cheap Debt Distorts Money', 'https://youtu.be/d5VYfTbNGWs'),
        ("Why Bitcoin Is the World's Best ESG Asset", 'https://www.youtube.com/watch?v=HheeouBR-3o'),
    ]),
    ('Bitcoin & The Future', [
        ('Orange Pilling the IMF', 'https://youtu.be/BF0v2MSR0tU'),
        ('What Happens When 1 BTC = $1,000,000', 'https://www.youtube.com/watch?v=OIJOckbxJBo'),
        ('The Future of Bitcoin for Corporations', 'https://youtu.be/faJhNSnqVc8'),
        ('Bitcoin: There Is No Second Best – Saylor', 'https://www.youtube.com/watch?v=S3T4nhtHxOA'),
        ('Michael Saylor – Cantor Conference Keynote', 'https://youtu.be/4LqpGrWGNqE'),
        ('The Future of Warfare', 'https://www.youtube.com/watch?v=spDS7q6uRkY'),
    ]),
    ('Documentaries', [
        ('Who Really Owns the Federal Reserve?', 'https://youtu.be/Zw9rg8PU0W8'),
        ('The Great Reset and the Rise of Bitcoin', 'https://youtu.be/jzwVNHJxgHE'),
        ('Bitcoin: The End of Money as We Know It', 'https://youtu.be/BFKZoq2z39s'),
        ('Cryptopia: Bitcoin, Blockchains, and the Future of the Internet', 'https://youtu.be/IbLNzyM1SDI'),
        ('21 Voices by Swan Bitcoin (Playlist)', 'https://youtube.com/playlist?list=PLoB1eZWSVHVYnXEMptb3ZHUpgWWp-KfZI'),
    ]),
    ('Articles & Thought Leadership', [
        ('Read the Bitcoin Whitepaper', 'https://bitcoin.org/bitcoin.pdf'),
        ('Dear Crypto Fiat Bros – DerGigi', 'https://dergigi.com/2022/11/19/dear-crypto-fiat-bros/'),
        ('Shelling Out: The Origins of Money', 'https://nakamotoinstitute.org/shelling-out/'),
        ('Bitcoin Has Endless Possibilities', 'https://bitcoinmagazine.com/culture/bitcoin-has-endless-possibilities'),
        ('How Bitcoin Might Save Gen Z', 'https://bitcoinmagazine.com/culture/how-bitcoin-might-save-gen-z'),
        ('Why the Yuppie Elite Dismiss Bitcoin', 'https://www.onceinaspecies.com/p/why-the-yuppie-elite-dismiss-bitcoin'),
        ('7 Misconceptions About Bitcoin – Lyn Alden', 'https://www.lynalden.com/misconceptions-about-bitcoin/'),
        ("Bitcoin's Energy Usage Isn't a Problem – Lyn Alden", 'https://www.lynalden.com/bitcoin-energy/'),
        ('Bitcoin Will Adapt to Quantum Computing', 'https://bitcoin.org/bitcoin.pdf'),
        ('Bitcoin Consensus – GitHub BCAP', 'https://github.com/bitcoin-cap/bcap'),
    ]),
]

NAV = [("index.html", "About"), ("01_addresses.html", ".01 Addresses"), ("005_addresses.html", ".005 Addresses"),
       ("what_is_bitcoin.html", "Bitcoin 101"), ("contact.html", "Contact")]

e = html.escape

def pic(name, alt, sizes="100vw", eager=False, w=1600, h=1067, cls=""):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img src="img/{name}-1600.webp" srcset="img/{name}-800.webp 800w, img/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" alt="{e(alt)}" width="{w}" height="{h}" {load}{c}>')

def header(current):
    cur = ' aria-current="page"'
    items = "".join(f'<li><a href="{h}"{cur if h == current else ""}>{l}</a></li>' for h, l in NAV)
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="container">
  <a class="brand" href="index.html"><img src="img/logo.webp" alt="" width="76" height="76"><span>FREEDOM BITCOIN</span></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main"><ul>{items}</ul></nav>
</div></header>"""

def footer():
    return f"""<footer class="site-footer"><div class="container">
  <p class="footer-links"><a href="privacy_policy.html">Privacy Policy</a> · <a href="terms_of_use.html">Terms of Use</a> · <a href="contact.html">Contact</a> · <a href="order_today.html">Reserve a Coin</a></p>
  <p class="disclaimer">The information provided on this website is for educational and informational purposes only and should not be considered financial, legal, or investment advice. Bitcoin and other cryptocurrencies are volatile and carry risk. Always conduct your own research and consult with a qualified financial advisor before making any investment decisions.</p>
  <p>&copy; {YEAR} Freedom Bitcoin. All rights reserved.</p>
</div></footer>"""

PAGES = []

def page(file, title, desc, body, current=None, noindex=False, schema=None):
    PAGES.append((file, noindex))
    url = SITE + "/" + ("" if file == "index.html" else file.replace(".html", ""))
    ga = ""
    if GA_ID:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>'
              f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA_ID}');</script>")
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    doc = f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/og-image.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="img/favicon-192.png"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta name="theme-color" content="#0b0d10">
<link rel="stylesheet" href="css/styles.css">{ga}{ld}
</head><body>
{header(current)}
<main id="main">{body}</main>
{footer()}
<script src="js/main.js" defer></script>
</body></html>
"""
    # No one-word last lines: glue the last two words of every paragraph, list item and heading.
    doc = re.sub(r"(?<=[^\s>]) ([^\s<>]+)((?:</a>|</strong>)?</(?:p|li|h1|h2|h3|legend)>)", r"&nbsp;\1\2", doc)
    open(os.path.join(OUT, file), "w", encoding="utf-8").write(doc)

def hero(h1, sub=""):
    s = f'<p class="lead">{sub}</p>' if sub else ""
    return f'<section class="page-hero"><div class="container"><h1>{h1}</h1>{s}</div></section>'

def form(fields, subject, button="Submit"):
    cc = f'  <input type="hidden" name="_cc" value="{FORM_CC}">\n' if FORM_CC else ""
    return f"""<form class="form" action="https://formsubmit.co/{FORM_TO}" method="POST">
  <input type="hidden" name="_subject" value="{e(subject)}">
{cc}  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_next" value="{SITE}/thank-you.html">
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  {fields}
  <button class="btn btn--gold" type="submit">{button}</button>
</form>"""

def field(name, label, kind="text", required=False, ac=""):
    r = " required" if required else ""
    a = f' autocomplete="{ac}"' if ac else ""
    if kind == "textarea":
        inp = f'<textarea id="{name}" name="{name}" rows="6"{r}></textarea>'
    else:
        inp = f'<input id="{name}" name="{name}" type="{kind}"{r}{a}>'
    star = ' <span aria-hidden="true">*</span>' if required else ""
    return f'<div class="field"><label for="{name}">{label}{star}</label>{inp}</div>'

# ---------------------------------------------------------------- pages
def build_home():
    gallery = [
        ("graded-01-btc-freedom-coin-serial-001", "ICG MS69 PL graded .01 BTC Freedom Bitcoin coin, serial 001", 1067),
        ("four-freedom-coins-lady-liberty", "Four silver Freedom Bitcoin coins showing Lady Liberty and the hologram back", 1067),
        ("six-freedom-coins-hologram-backs", "Six Freedom Bitcoin coins, fronts and tamper-proof hologram backs", 1067),
        ("graded-freedom-coin-collection", "A collection of ICG graded .01 BTC Freedom Bitcoin coins", 1066),
        ("icg-graded-freedom-coins", "ICG graded Freedom Bitcoin coins with serial labels", 1067),
        ("graded-freedom-coins-row", "A row of slabbed Freedom Bitcoin coins", 1033),
    ]
    g = "".join(f'<figure><a class="lb" href="img/{n}-1600.webp" aria-label="View larger: {e(a)}">{pic(n, a, "(max-width: 700px) 100vw, 33vw", h=h)}</a></figure>' for n, a, h in gallery)
    rows = "".join(f"<tr><td>{d}</td><td>{m}</td><td>{q}</td></tr>" for d, m, q in MINTAGE)
    body = f"""
<section class="home-hero"><div class="container hero-grid">
  <div>
    <h1>FREEDOM MEETS BITCOIN</h1>
    <p class="tagline">A Physical Symbol of Digital Sovereignty</p>
    <p>Welcome to Freedom-Bitcoin.com, home of our limited edition physical Bitcoin coins, designed to represent more than just value. Each coin is a symbol of financial freedom, decentralization, and individual ownership.</p>
    <p>Whether you're a Bitcoin enthusiast, a collector, or someone just beginning to explore this revolutionary technology, these coins offer a tangible way to connect with the digital asset that’s changing the world.</p>
    <p>Our coins are available in unloaded and self funded options, with unique serial numbers and corresponding public Bitcoin addresses for verification and transparency.</p>
    <p class="actions"><a class="btn btn--gold" href="order_today.html">Reserve a Coin</a> <a class="btn btn--ghost" href="01_addresses.html">Verify a Coin</a></p>
  </div>
  <img class="hero-coin" src="img/freedom-coin-01-btc-lady-liberty.webp" alt=".01 Bitcoin Freedom coin with Lady Liberty and the words Bitcoin Is Freedom" width="1000" height="999" fetchpriority="high">
</div></section>

<section class="section"><div class="container story">
  <h2>Where Value Meets Meaning...</h2>
  <p>I’ve been into coin collecting ever since I was a kid. It was something I did with my dad, bonding over wheat pennies, nickels, dimes, and quarters. That love for coins never really went away. I still enjoy the craftsmanship and history behind beautiful American currency, especially the ones featuring Lady Liberty.</p>
  <p>Years later I discovered Bitcoin, and it completely changed how I think about money, value, and the world around me. As I tried to explain it to friends, family, and coworkers, I realized that people often need something tangible to help them understand digital currency.</p>
  <p>That’s when the idea hit me. What if I could merge the old with the new? A physical coin that represents a fraction of a Bitcoin. The concept wasn’t entirely new, but I wanted to do it differently. I wanted to create something meaningful, high-quality, and beautifully designed.</p>
  <p>After three years and eight iterations of the coin and hologram, we finally landed on something I’m truly proud of. The private keys are securely generated by Mopar Mining and sealed under a tamper-proof, multi-layered hologram, designed and produced in collaboration with Polymerbit Ltd.</p>
  <p>If you’re curious about Bitcoin’s long-term potential, try the <a href="https://bitcoincompounding.com/" target="_blank" rel="noopener">Bitcoin Compounding Calculator</a> to see projections based on different growth models.</p>
  <p>I hope you find these coins as beautiful and meaningful as I do. Maybe they’ll bring back a little of that childhood nostalgia, just like they did for me.</p>
</div></section>

<section class="section section--alt"><div class="container">
  <h2>Limited Production</h2>
  <table class="mintage"><thead><tr><th>Denomination</th><th>Metal</th><th>Produced</th></tr></thead><tbody>{rows}</tbody></table>
</div></section>

<section class="section"><div class="container">
  <h2>The Coins</h2>
  <div class="gallery">{g}</div>
</div></section>"""
    schema = {"@context": "https://schema.org", "@type": "Organization", "name": BIZ["name"], "url": SITE, "logo": SITE + "/img/icon-512.png"}
    page("index.html", "Freedom Bitcoin | Limited Edition Physical Bitcoin Coins",
         "Limited edition physical Bitcoin coins with unique serial numbers and public Bitcoin addresses you can verify. A physical symbol of digital sovereignty.",
         body, "index.html", schema=schema)

def build_lists():
    for c in COIN_LISTS:
        rows = json.load(open(os.path.join(ROOT, "data", c["data"])))
        csvname = c["data"].replace(".json", ".csv")
        with open(os.path.join(OUT, "data", csvname), "w", newline="") as f:
            w = csv.writer(f); w.writerow(["Serial Number", "Identifier", "Public Address"])
            for r in rows: w.writerow([r["serial"], r["identifier"], r["address"]])
        tr = []
        for r in rows:
            a = r["address"]
            if a.startswith("1") or a.startswith("3") or a.startswith("bc1"):
                cell = f'<a href="{EXPLORER}{a}" target="_blank" rel="noopener" class="mono">{a}</a>'
            else:
                cell = '<span class="muted">Not issued</span>'
            tr.append(f'<tr><td>{e(r["serial"])}</td><td class="mono">{e(r["identifier"]) if r["identifier"] not in ("NA","N/A") else ""}</td><td>{cell}</td></tr>')
        body = hero(f'VERIFIED {c["label"]} BTC FREEDOM COIN ADDRESSES') + f"""
<section class="section"><div class="container">
  <div class="intro">
  <p>Each coin we create is uniquely identified by a serial number and a corresponding Bitcoin public address.</p>
  <p>Verify your {c["label"]} BTC Freedom coin below, or click any address to confirm it and its amount on <a href="https://www.blockchain.com/explorer" target="_blank" rel="noopener">Blockchain.com</a>.</p>
  </div>
  <div class="table-tools">
    <div class="search"><label for="q">Find your coin</label><input id="q" type="search" placeholder="Serial number, identifier, or address" data-filter="addr-table"></div>
    <a class="btn btn--ghost btn--sm" href="data/{csvname}" download>Download spreadsheet</a>
  </div>
  <p class="muted small">All {len(rows)} coin serial numbers and their public addresses.</p>
  <div class="table-wrap"><table class="addr" id="addr-table"><thead><tr><th>Serial Number</th><th>Identifier</th><th>Public Address</th></tr></thead><tbody>
  {''.join(tr)}
  </tbody></table></div>
  <p class="no-results muted" hidden>No coins match that search.</p>
  <p class="actions"><a class="btn btn--gold" href="order_today.html">Reserve a Coin</a></p>
</div></section>"""
        page(c["file"], f'{c["label"]} BTC Freedom Coin Addresses | Freedom Bitcoin',
             f'Serial numbers and public Bitcoin addresses for all {c["label"]} BTC Freedom coins. Verify your coin and check its balance on the blockchain.',
             body, c["file"])

def build_101():
    secs = "".join(
        f'<div class="res-group"><h2>{e(h)}</h2><ul>' +
        "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in links) +
        "</ul></div>" for h, links in BITCOIN_101)
    body = hero("WHAT IS BITCOIN?", "Explore the Why, What, and How of Bitcoin") + f"""
<section class="section"><div class="container">
  <p class="intro">Bitcoin isn’t just money. It’s a revolution in financial sovereignty, individual liberty, and truth in economics. Below you’ll find a curated path to understanding Bitcoin through articles, videos, and documentaries. Whether you're brand new or looking to go deeper, these resources are here to guide you.</p>
  <div class="res-grid">{secs}</div>
  <p class="actions"><a class="btn btn--gold" href="order_today.html">Reserve a Coin</a></p>
</div></section>"""
    page("what_is_bitcoin.html", "Bitcoin 101: Videos, Articles & Documentaries | Freedom Bitcoin",
         "A curated path to understanding Bitcoin: the problem it solves, how it works, wallets, documentaries, and articles.",
         body, "what_is_bitcoin.html")

def legal(file, title, sections):
    s = "".join(f"<h2>{h}</h2>{b}" for h, b in sections)
    body = hero(title.upper()) + f'<section class="section"><div class="container legal"><p class="muted">Effective Date: January 1st, 2025<br>Last Updated: April 10th, 2025</p>{s}</div></section>'
    page(file, f"{title} | Freedom Bitcoin", f"{title} for Freedom-Bitcoin.com.", body)

def build_legal():
    legal("privacy_policy.html", "Privacy Policy", [
        ("", '<p>Freedom-Bitcoin.com ("we," "our," or "us") is committed to protecting your privacy. This Privacy Policy outlines how we collect, use, and safeguard your personal information when you visit our website.</p>'),
        ("1. Information We Collect", "<p>We may collect the following types of information:</p><ul><li><strong>Personal Information:</strong> Name, email address, or other details you provide through our contact or order forms.</li><li><strong>Usage Data:</strong> Information automatically collected when you browse the site (e.g., IP address, browser type, pages visited). This may occur via cookies or analytics tools.</li><li><strong>Order Data:</strong> If you request to purchase a product, we may retain your contact information and order preferences.</li></ul>"),
        ("2. How We Use Your Information", "<p>We use the information collected to:</p><ul><li>Respond to inquiries or order requests</li><li>Improve website performance and user experience</li><li>Communicate important updates or relevant content</li><li>Ensure security and prevent misuse</li></ul>"),
        ("3. How We Store and Protect Your Data", "<p>We take reasonable measures to protect your data from unauthorized access, alteration, or destruction. Information submitted through forms may be stored in secure email systems or third-party services used for form handling.</p><p>We do not sell, trade, or rent your personal information to third parties.</p>"),
        ("4. Use of Cookies", "<p>We may use cookies or similar tracking technologies to enhance your experience. You can disable cookies in your browser settings, but this may affect certain site features.</p>"),
        ("5. Third-Party Services", "<p>We may use third-party services like form processors, analytics platforms, or hosting providers that may collect or process data on our behalf. These services are required to follow applicable data protection laws.</p>"),
        ("6. Your Rights", '<p>You may request to review, correct, or delete your personal information at any time by contacting us using the contact form <a href="contact.html">here</a>.</p>'),
        ("7. Changes to This Policy", "<p>We reserve the right to update this Privacy Policy. Changes will be posted to this page with a new effective date.</p>"),
    ])
    legal("terms_of_use.html", "Terms of Use", [
        ("", "<p>By accessing or using Freedom-Bitcoin.com, you agree to be bound by these Terms of Use. If you do not agree, please do not use this website.</p>"),
        ("1. Site Content", "<p>All content on this site is for informational and educational purposes only. We do not provide financial, legal, or investment advice. Any reliance on information from this website is at your own risk.</p>"),
        ("2. Intellectual Property", "<p>All content, including logos, text, images, and layout, is the property of Freedom-Bitcoin.com or used with permission. You may not copy, distribute, or modify any content without prior written consent.</p>"),
        ("3. Product Disclaimer", "<p>Physical Bitcoin coins offered are collectible items and may or may not contain digital Bitcoin. We do not guarantee their value, usability, or future availability. All purchases are subject to availability and verification.</p>"),
        ("4. Limitation of Liability", "<p>We are not liable for any direct, indirect, incidental, or consequential damages resulting from your use of this website, including errors in content, service disruptions, or any actions taken based on site information.</p>"),
        ("5. User Conduct", "<p>You agree not to use the site for any unlawful purpose or in a way that may damage, disable, or interfere with the site or its functionality.</p>"),
        ("6. Links to Other Sites", "<p>This site may include links to third-party websites for educational purposes. We are not responsible for the content, accuracy, or privacy practices of those sites.</p>"),
        ("7. Modifications", "<p>We may update these Terms of Use at any time. Continued use of the site after changes implies acceptance of the updated terms.</p>"),
    ])

def build_forms():
    f = form(field("name", "Name", required=True, ac="name") + field("email", "Email Address", "email", True, "email")
             + field("message", "Question or comment", "textarea", True), "New question from Freedom-Bitcoin.com")
    body = hero("CONTACT US", "Have a question about our collectible coins?") + f"""
<section class="section"><div class="container"><div class="intro">
  <p>Fill out the form below and we’ll get back to you as soon as possible. We aim to respond within 1–2 business days.</p>
  <p>If you're interested in placing an order, please visit the <a href="order_today.html">Place Order</a> page so we can better assist you.</p>
  <p>We look forward to hearing from you.</p></div>
  {f}
</div></section>"""
    page("contact.html", "Contact Us | Freedom Bitcoin", "Questions about Freedom Bitcoin collectible coins? Send us a message and we'll reply within 1–2 business days.", body, "contact.html")

    radios = "".join(f'<label class="radio"><input type="radio" name="coin_choice" value="{v}"{" required" if i == 0 else ""}> {v}</label>'
                     for i, v in enumerate(["Loaded Coin. Buyer To Load Coin", "Unloaded Coin", "Either One"]))
    f = form(field("name", "Full Name", required=True, ac="name") + field("email", "Email Address", "email", True, "email")
             + field("phone", "Phone Number", "tel", ac="tel")
             + field("quantity", "How many coins would you like?", "number", True)
             + f'<fieldset class="field"><legend>Which Coin Would You Like To Purchase? <span aria-hidden="true">*</span></legend>{radios}</fieldset>'
             + field("details", "Additional Details or Questions", "textarea"),
             "New coin reservation from Freedom-Bitcoin.com", "Reserve My Coin")
    body = hero("RESERVE YOUR COIN") + f"""
<section class="section"><div class="container"><div class="intro">
  <p>We’re currently accepting orders through the form below. Each coin is part of a limited run and may be available loaded or unloaded. To reserve yours, please complete the form and we’ll get back to you promptly with confirmation and payment details.</p>
  <p class="note">Note: Payments are handled manually at this time. BTC preferred; other options available upon request.</p></div>
  {f}
</div></section>"""
    page("order_today.html", "Reserve Your Coin | Freedom Bitcoin", "Reserve a limited edition Freedom Bitcoin coin, loaded or unloaded. We'll follow up with confirmation and payment details.", body, "order_today.html")

    page("thank-you.html", "Thank You | Freedom Bitcoin", "Thanks for reaching out.",
         hero("THANK YOU", "We received your message and will get back to you within 1–2 business days.") +
         '<section class="section"><div class="container"><a class="btn btn--gold" href="index.html">Back to home</a></div></section>', noindex=True)
    page("404.html", "Page Not Found | Freedom Bitcoin", "Page not found.",
         hero("PAGE NOT FOUND", "That page doesn't exist.") +
         '<section class="section"><div class="container"><a class="btn btn--gold" href="index.html">Go to the home page</a></div></section>', noindex=True)

def build_meta():
    sm = "".join(f"<url><loc>{SITE}/{'' if f == 'index.html' else f.replace('.html', '')}</loc><lastmod>{TODAY}</lastmod></url>"
                 for f, n in PAGES if not n)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you\n\nSitemap: {SITE}/sitemap.xml\n")
    cname = os.path.join(OUT, "CNAME")
    if USE_CUSTOM_DOMAIN:
        open(cname, "w").write("www.freedom-bitcoin.com\n")
    elif os.path.exists(cname):
        os.remove(cname)
    open(os.path.join(OUT, ".nojekyll"), "w").write("")

if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "data"), exist_ok=True)
    build_home(); build_lists(); build_101(); build_legal(); build_forms(); build_meta()
    print("Built", len(PAGES), "pages into", os.path.abspath(OUT))
