#!/usr/bin/env python3
"""Generate the static Levo Hotel pages (plain HTML output). Run from the repo root: python3 tools/build_pages.py .
   Edit content here, then re-run; the generated .html files are what gets deployed."""
import html, json, os, subprocess, sys

ROOT = sys.argv[1]
SITE = "https://www.levohotel.com/"
BOOK = "https://live.ipms247.com/booking/book-rooms-levohotel"
VIBER = "viber://chat?number=%2B639193600267"
MESSENGER = "https://m.me/levohotel"
WHATSAPP = "https://wa.me/639193600267"
TEL = "tel:+63756005041"
EMAIL = "mailto:info@levohotel.com?subject=Inquiry"
MAP_EMBED = ("https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3835.6206383981757!2d120.56837621087877"
             "!3d15.981175484621703!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x33913fe92d41d065%3A0x519475ddad842959"
             "!2sLevo%20Hotel!5e0!3m2!1sen!2sus!4v1699483668901!5m2!1sen!2sus")
DIRECTIONS = "https://www.google.com/maps/search/?api=1&query=Levo+Hotel+Urdaneta+Pangasinan"
JIA_MENU = "https://jiamoderncuisine.com/menu"
ELCAZO = "https://elcazocoffee.com/#menu"
CANVA_WED = "https://www.canva.com/design/DAGcfYXQ1pA/0-BP-XrxYQPyXTMwGU1zmA/view?utm_content=DAGcfYXQ1pA&utm_campaign=designshare&utm_medium=embeds&utm_source=link"
CANVA_BDAY = "https://www.canva.com/design/DAGcfaUjDLA/6M7S8WKiCN_WBk5E_063Cg/view?utm_content=DAGcfaUjDLA&utm_campaign=designshare&utm_medium=embeds&utm_source=link"
CANVA_KTV = "https://www.canva.com/design/DAGgNQUskOQ/FUDOhJeh-mhYLL-jwjh_fg/view"
JIA_TEL = "tel:+639812676693"
JIA_VIBER = "viber://chat?number=%2B639812676693"
JIA_MESSENGER = "https://m.me/jiamoderncuisine"
KTV_VIDEO = "Lm0e-k_jvrA"
OLD_KEYWORDS = "Levo hotel urdaneta pangasinan modern luxury wedding venue birthday conference ktv"

e = html.escape
_dims = {}


def dims(src):
    if src not in _dims:
        out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", os.path.join(ROOT, src)],
                             capture_output=True, text=True).stdout.split()
        _dims[src] = (int(out[out.index("pixelWidth:") + 1]), int(out[out.index("pixelHeight:") + 1]))
    return _dims[src]


def img(src, alt, cls="", lazy=True, priority=False):
    w, h = dims(src)
    a = [f'src="{src}"', f'alt="{e(alt)}"', f'width="{w}"', f'height="{h}"']
    if cls:
        a.append(f'class="{cls}"')
    if priority:
        a.append('fetchpriority="high"')
    elif lazy:
        a.append('loading="lazy"')
    a.append('decoding="async"')
    return "<img " + " ".join(a) + ">"


def ext(href, text, cls="cta-link"):
    return f'<a class="{cls}" href="{e(href)}" target="_blank" rel="noopener">{text}</a>'


# ---------------------------------------------------------------- data

ROOMS = [
    dict(id="deluxe-queen", name="Deluxe Queen", bed="1 Queen bed", size="27 sqm", sleeps="2 adults, 1 child", rate="2,800",
         imgs=[("images/deluxe-queen.jpg", "Deluxe Queen room with a queen bed and large window at Levo Hotel Urdaneta"),
               ("images/LevoHotel-51-min.jpg", "Deluxe Queen room seating area and work desk"),
               ("images/bathroom2.jpg", "Modern bathroom in a Levo Hotel room")],
         copy="Our cozy starter room: a plush queen bed, a proper work desk and a big window over Urdaneta. Ideal for couples and solo travelers."),
    dict(id="premier-double", name="Premier Double", bed="2 Double beds", size="29 sqm", sleeps="2 adults, 1 child", rate="3,200",
         imgs=[("images/premierDouble.jpg", "Premier Double room with two double beds at Levo Hotel"),
               ("images/bathroom2.jpg", "Modern bathroom in the Premier Double room")],
         copy="Two double beds for friends, family or colleagues traveling together, with all the comforts of a modern room."),
    dict(id="signature-king", name="Signature King", bed="1 King bed", size="33 sqm", sleeps="2 adults, 1 child", rate="4,000",
         imgs=[("images/deluxeQueen.jpg", "Signature King room with a king bed at Levo Hotel Urdaneta"),
               ("images/bathroom2.jpg", "Modern bathroom in the Signature King room")],
         copy="A roomier layout built around a king-size bed. Made for a proper rest after a long day in Pangasinan."),
    dict(id="junior-suite", name="Junior Suite", bed="1 King bed", size="41 sqm", sleeps="2 adults, 1 child", rate="4,300",
         imgs=[("images/junior-suite.jpg", "Junior Suite with a king bed and lounge area at Levo Hotel"),
               ("images/junio-suite-2.jpg", "Junior Suite lounge with sofa"),
               ("images/bathroom2.jpg", "Modern bathroom in the Junior Suite")],
         copy="More space to spread out: a king bed plus a lounge corner for slow mornings and late-night room service."),
    dict(id="family-suite", name="Family Suite", bed="2 Queen beds", size="33 sqm", sleeps="4 adults, 2 children", rate="4,800",
         imgs=[("images/familySuite.jpg", "Family Suite with two queen beds at Levo Hotel Urdaneta"),
               ("images/bathroom2.jpg", "Modern bathroom in the Family Suite")],
         copy="Two queen beds and room for the whole crew. Sleeps up to four adults and two children."),
    dict(id="presidential-suite", name="Presidential Suite", bed="1 King bed", size="41 sqm", sleeps="2 adults, 1 child", rate="10,500",
         imgs=[("images/executiveRoom.jpg", "Presidential Suite bedroom with king bed and city view at Levo Hotel"),
               ("images/livingRoomExecutive.jpg", "Presidential Suite separate living room"),
               ("images/bathroom.jpg", "Presidential Suite bathroom with bathtub")],
         copy="Our finest stay: a king bedroom, a separate living room and a statement bathroom, high above Urdaneta City."),
]

HOTEL_AMENITIES = ["Free WiFi", "Restaurant", "Coffee shop", "Shuttle service", "Laundry service",
                   "Alfresco patio", "24/7 front desk", "KTV rooms"]
ROOM_AMENITIES = ["Smart TV", "Mini fridge", "Toiletries", "Coffee maker", "Mini bar", "Desk", "Sofa", "Bathrobes"]

VIDEOS_EVENTS = ["JFp4LLA4rf8", "0ih4zhwuf-Y", "HyVWoch17k8", "ZsscNkhxvNs", "dqQsPrWUcrQ"]
VIDEOS_WEDDING = ["0ih4zhwuf-Y", "6rjMPpBRSiY", "dqQsPrWUcrQ", "ZsscNkhxvNs"]
VIDEOS_BDAY = ["HyVWoch17k8", "JFp4LLA4rf8", "0ih4zhwuf-Y"]

WEDDING_PHOTOS = [
    ("images/IMG_9471-Edit-2-min.jpg", "Wedding reception setup in the Levo Hotel ballroom"),
    ("images/IMG_9611-min.jpg", "Floral wedding aisle at Levo Hotel"),
    ("images/IMG_2054-min.jpg", "Wedding ballroom with chandeliers and draped ceiling"),
    ("images/IMG_9488-Edit-min.jpg", "Wedding stage and head table at Levo Hotel"),
    ("images/IMG_9619-min.jpg", "Guest tables set for a wedding reception"),
    ("images/IMG_82461-min.jpg", "Garden-themed wedding decor at Levo Hotel ballroom"),
    ("images/IMG_8247-min.jpg", "Wedding reception tables with white florals"),
    ("images/IMG_8473-min.jpg", "Evening wedding reception with purple lighting"),
    ("images/Screenshot2024-01-30at1.32.21PM.png.jpg", "Bride with bridesmaids at Levo Hotel Urdaneta"),
]
EV_WEDDING_PHOTOS = [
    ("images/napateg-wedding-1.jpg", "Wedding reception in the Napateg hall at Levo Hotel with chandeliers, a red aisle and a floral stage"),
    ("images/napateg-3.jpg", "Napateg hall at Levo Hotel dressed in white florals with a Levo Hotel stage screen"),
    ("images/napateg-2.jpg", "Napateg hall at Levo Hotel set with gold chairs and round tables under an arched ceiling"),
]
EV_BDAY_PHOTOS = [
    ("images/akasha-birthday-1.jpg", "Akasha hall at Levo Hotel decorated with purple floral installations for a birthday party"),
    ("images/akasha-birthday-2.jpg", "Akasha ballroom at Levo Hotel with a garden-themed birthday stage and Levo Hotel backdrop"),
    ("images/birthday-1.jpg", "Pink and red rose birthday entrance with a Happy Birthday neon sign at Levo Hotel"),
    ("images/natasha-birthday-1.jpg", "Birthday party at Levo Hotel with pastel pink and blue balloons and a red aisle"),
]
BDAY_PHOTOS = [
    ("images/Screenshot2024-01-30at1.22.35PM.png.jpg", "Themed kids birthday party setup at Levo Hotel"),
    ("images/Screenshot2024-01-30at1.23.43PM.png.jpg", "Birthday party candy and dessert station"),
    ("images/Screenshot2024-01-30at1.25.27PM.png.jpg", "Pastel birthday party decorations"),
    ("images/Screenshot2024-01-30at1.22.14PM.png.jpg", "Birthday celebration stage with balloons"),
    ("images/Screenshot2024-01-30at1.23.51PM.png.jpg", "Birthday party at Elcazo Bistro and Cafe"),
    ("images/Screenshot2024-01-30at1.24.01PM.png.jpg", "Birthday cake table with themed backdrop"),
]
EVENT_PHOTOS = [
    ("images/LevoHotel-73-min.jpg", "Levo Hotel ballroom set for a banquet"),
    ("images/LevoHotel-75-min.jpg", "Ballroom round tables and stage at Levo Hotel"),
    ("images/LevoHotel-78-min.jpg", "Event hall with red table linens"),
    ("images/IMG_4671-min.jpg", "Corporate event setup with projector screen"),
    ("images/LevoHotel-102-min.jpg", "Meeting room at Levo Hotel Urdaneta"),
    ("images/LevoHotel-89-min.jpg", "Event hall prepared for a social gathering"),
]
FUNCTION_ROOMS = [
    ("napateg", "Napateg", "images/napateg-1.jpg",
     "Napateg function room at Levo Hotel set for a wedding reception, with a sculpted ceiling, chandeliers and a red aisle",
     "Reception hall", ""),
    ("akasha", "Akasha", "images/akasha-1.jpg",
     "Akasha function room at Levo Hotel with round banquet tables in red linens and a lit stage backdrop",
     "Grand ballroom", ""),
    ("tangerine", "Tangerine", "images/tangerine-1.jpg",
     "Tangerine function room at Levo Hotel, a bright hall with round tables, gold chairs and floor-to-ceiling windows",
     "Function room", ""),
]
KTV_PHOTOS = [
    ("images/ktv-room-2.jpg", "Large private KTV room with red-linen round tables and a projector screen"),
    ("images/ktv-room-3.jpg", "Private room set for a group dinner with karaoke projector"),
    ("images/ktv-room-4.jpg", "Private KTV room with lazy Susan table and karaoke on the big screen"),
    ("images/ktv-room-5.jpg", "Private dining room with projector screen and karaoke sound system"),
    ("images/ktv-room-6.jpg", "Cozy private KTV room with acoustic panels and speakers"),
    ("images/ktv-room-7.jpg", "Intimate private room with a TV, round table and lounge seating"),
]
KTV_INCLUDES = ["Private room", "Projector", "Sound system", "Karaoke", "Non-smoking", "Private bathroom"]
KTV_RATES = [("10–12", "6,000"), ("12–20", "8,000"), ("20–30", "12,000"), ("30–40", "15,000"), ("40–60", "40,000")]
ROOM_PHOTOS = [
    ("images/executiveRoom.jpg", "Presidential Suite bedroom with city view"),
    ("images/livingRoomExecutive.jpg", "Presidential Suite living room"),
    ("images/premierDouble.jpg", "Premier Double room with two double beds"),
    ("images/junior-suite.jpg", "Junior Suite with king bed"),
    ("images/familySuite.jpg", "Family Suite with two queen beds"),
    ("images/deluxe-queen.jpg", "Deluxe Queen room"),
    ("images/livingRoom.jpg", "Suite living area"),
    ("images/bathroom.jpg", "Bathroom with bathtub"),
    ("images/bathroom2.jpg", "Modern hotel bathroom"),
]
DINING_PHOTOS = [
    ("images/LevoHotel-1-min.jpg", "Entrance to Elcazo Bistro and Cafe at Levo Hotel"),
    ("images/LevoHotel-48-min.jpg", "Jia Modern Cuisine restaurant entrance"),
    ("images/LevoHotel-50-min.jpg", "Jia Modern Cuisine sign on a green wall"),
    ("images/playRoom.jpg", "Game room with billiards table"),
    ("images/levoFront.jpeg", "Levo Hotel building facade in Urdaneta City"),
]

# ---------------------------------------------------------------- shared chunks

GTM_HEAD = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-5XHTSV7C');</script>
<!-- End Google Tag Manager -->
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-JBP6R0MDQT"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-JBP6R0MDQT');
</script>"""

GTM_BODY = """<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-5XHTSV7C" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->"""

FONTS = ("https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,600;0,700;0,800;1,700"
         "&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&display=swap")

ORG_LD = {"@context": "http://schema.org", "@type": "Organization", "name": "Levo Hotel",
          "logo": "images/levo-hotel-logo.png"}

HOTEL_LD = {
    "@context": "https://schema.org",
    "@type": "Hotel",
    "name": "Levo Hotel",
    "description": "Modern and luxury hotel in Urdaneta City, Pangasinan, and the tallest building in the city. Rooms and suites, event venues, KTV, restaurant and coffee shop.",
    "url": SITE,
    "logo": SITE + "images/levo-hotel-logo.png",
    "image": [SITE + "images/premier-double.jpg", SITE + "images/levoFront.jpeg", SITE + "images/executiveRoom.jpg"],
    "telephone": "+63 75 600 5041",
    "email": "info@levohotel.com",
    "priceRange": "₱2,800 – ₱10,500",
    "address": {"@type": "PostalAddress", "streetAddress": "Brgy. San Vicente Rd", "addressLocality": "Urdaneta",
                "addressRegion": "Pangasinan", "postalCode": "2428", "addressCountry": "PH"},
    "hasMap": "https://www.google.com/maps/search/?api=1&query=Levo+Hotel+Urdaneta",
    "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True}
                       for a in ["Free WiFi", "Restaurant", "Coffee shop", "Shuttle service", "Laundry service",
                                 "Alfresco patio", "24/7 front desk", "KTV rooms", "Game room", "Spa services"]],
}

NAV = [("./", "Home"), ("rooms.html", "Rooms"), ("./#dining", "Eat &amp; Drink"),
       ("event-venues.html", "Event Venues"), ("private-rooms.html", "Private Rooms/KTV"),
       ("gallery.html", "Gallery"), ("contact.html", "Contact")]


def head(p):
    # Netlify serves pages at clean URLs (/rooms); canonical must match what Google indexed.
    url = SITE if p["file"] == "index.html" else SITE + p["file"].removesuffix(".html")
    og_img = SITE + p.get("og_image", "images/premier-double.jpg")
    lds = [ORG_LD] + p.get("ld", [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False, indent=1)}</script>' for x in lds)
    pre = ""
    if p.get("preload"):
        pre = f'<link rel="preload" as="image" href="{p["preload"]}" fetchpriority="high">\n'
    return f"""<!DOCTYPE html>
<html lang="en-PH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<meta name="keywords" content="{e(p.get("keywords", OLD_KEYWORDS))}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#ff5f11">
<meta property="og:site_name" content="Levo Hotel">
<meta property="og:title" content="{e(p.get("og_title", p["title"]))}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="facebook-domain-verification" content="neemty6r4txbbxll69r0yxziaib48k">
<link rel="icon" href="images/favicon.png">
<link rel="apple-touch-icon" href="images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/levo.css?v=20261129l">
{pre}<script>document.documentElement.classList.add('js');setTimeout(function(){{var d=document.documentElement;if(!d.classList.contains('js-ready'))d.classList.remove('js')}},2500);</script>
<script src="assets/levo.js?v=20261129l" defer></script>
{ld_html}
{GTM_HEAD}
</head>"""


def header(active):
    links = "\n".join(
        f'      <a href="{h}"' + (' aria-current="page"' if h == active or (h == "./" and active == "index.html") else "") + f">{t}</a>" for h, t in NAV)
    return f"""<body>
{GTM_BODY}
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap-wide bar">
    <a class="brand" href="./" aria-label="Levo Hotel home">{img("images/levo-hotel-logo.png", "Levo Hotel", lazy=False)}</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menu"><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
{links}
    </nav>
    <a class="btn header-book" href="{BOOK}" target="_blank" rel="noopener">Book now</a>
  </div>
</header>
<aside class="book-rail" aria-label="Book or chat with us">
  <a class="book-tab" href="{BOOK}" target="_blank" rel="noopener">Book a room</a>
  <div class="chat-links">
    <a href="{MESSENGER}" target="_blank" rel="noopener" aria-label="Chat on Messenger">{img("images/3670232.png", "", lazy=False)}</a>
    <a href="{VIBER}" aria-label="Chat on Viber">{img("images/3955059.png", "", lazy=False)}</a>
    <a href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{img("images/3670051.png", "", lazy=False)}</a>
  </div>
</aside>
<div class="mobile-bar">
  <a class="book-now" href="{BOOK}" target="_blank" rel="noopener">Book a room</a>
  <a class="chat-icon" href="{MESSENGER}" target="_blank" rel="noopener" aria-label="Chat on Messenger">{img("images/3670232.png", "", lazy=False)}</a>
  <a class="chat-icon" href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{img("images/3670051.png", "", lazy=False)}</a>
</div>
<main id="main">"""


FOOTER = f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="footer-logo" href="./" aria-label="Levo Hotel home">{img("images/levo-hotel-logo.png", "Levo Hotel")}</a>
        <p>Modern and luxury hotel in Urdaneta City, Pangasinan. Where heights meet hospitality.</p>
      </div>
      <div>
        <h2>Visit</h2>
        <p>Brgy. San Vicente Rd,<br>Urdaneta, 2428 Pangasinan,<br>Philippines</p>
        <p><a href="{DIRECTIONS}" target="_blank" rel="noopener">Get directions →</a></p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{TEL}">Front desk: 075 600 5041</a></li>
          <li><a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp: +63 919 360 0267</a></li>
          <li><a href="{VIBER}">Viber: +63 919 360 0267</a></li>
          <li><a href="{MESSENGER}" target="_blank" rel="noopener">Messenger: m.me/levohotel</a></li>
          <li><a href="{EMAIL}">info@levohotel.com</a></li>
        </ul>
      </div>
      <div>
        <h2>Explore</h2>
        <ul>
          <li><a href="{BOOK}" target="_blank" rel="noopener">Book now</a></li>
          <li><a href="rooms.html">Rooms &amp; suites</a></li>
          <li><a href="amenities.html">Amenities</a></li>
          <li><a href="event-venues.html">Event venues</a></li>
          <li><a href="event-venues.html#weddings">Weddings</a></li>
          <li><a href="event-venues.html#birthdays">Birthdays</a></li>
          <li><a href="private-rooms.html">Private rooms/KTV</a></li>
          <li><a href="gallery.html">Gallery</a></li>
          <li><a href="contact.html">Contact us</a></li>
          <li><a href="review.html">Leave a review</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-base">
      <span>© 2026 Levo Hotel Incorporated. All rights reserved.</span>
      <span>Book direct for guaranteed lowest rates.</span>
    </div>
  </div>
</footer>
</body>
</html>
"""

# ---------------------------------------------------------------- components


def collage(main, sub=None):
    s = img(main[0], main[1], "c-main")
    if sub:
        s += img(sub[0], sub[1], "c-sub")
    return f'<div class="collage">{s}</div>'


def feature(title, inner_left, copy, flip=False, extra_cls="", hid="", tag="h2"):
    idattr = f' id="{hid}"' if hid else ""
    return f"""
<section class="feature{' feature--flip' if flip else ''} {extra_cls}"{idattr}>
  <{tag} class="mega reveal">{title}</{tag}>
  <div class="feature-panel reveal">
    {inner_left}
    <div class="feature-copy">
{copy}
    </div>
  </div>
</section>"""


def gallery(photos):
    rows = [[8, 4], [4, 4, 4], [4, 8], [6, 6]]
    cls = {8: "wide", 4: "", 6: "half", 12: "full"}
    spans, i, r = [], 0, 0
    n = len(photos)
    while i < n:
        row = rows[r % len(rows)]
        left = n - i
        if left < len(row):
            row = {1: [12], 2: [6, 6], 3: [4, 4, 4]}[left]
        spans += row
        i += len(row)
        r += 1
    out = []
    for (src, alt), sp in zip(photos, spans):
        c = cls[sp]
        out.append(f'  <a{" class=" + chr(34) + c + chr(34) if c else ""} href="{src}">{img(src, alt)}</a>')
    return '<div class="gallery-grid reveal" data-lightbox>\n' + "\n".join(out) + "\n</div>"


def videos(ids, label):
    out = []
    for n, vid in enumerate(ids, 1):
        out.append(
            f'  <button class="yt" type="button" data-id="{vid}" aria-label="Play {e(label)} video {n}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="{e(label)} video {n} at Levo Hotel" width="480" height="360" loading="lazy" decoding="async">'
            f'<span class="play" aria-hidden="true"></span></button>')
    links = " · ".join(f'<a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener">Video {n}</a>'
                       for n, v in enumerate(ids, 1))
    return (f'<div class="video-grid reveal">\n' + "\n".join(out) + "\n</div>\n"
            f'<p class="muted mt-2" style="font-size:.9rem">Watch on YouTube: {links}</p>')


def amenity_cols(hotel_title="Hotel Amenities", room_title="All Rooms Include", room_list=ROOM_AMENITIES):
    li = lambda xs: "\n".join(f"        <li>{x}</li>" for x in xs)
    return f"""<div class="amenity-cols reveal">
      <div>
        <h3>{hotel_title}</h3>
        <ul class="amenity-list">
{li(HOTEL_AMENITIES)}
        </ul>
      </div>
      <div>
        <h3>{room_title}</h3>
        <ul class="amenity-list">
{li(room_list)}
        </ul>
      </div>
    </div>"""


def cta_strip(title, text, primary=("Book now", BOOK), ghost=("Message us", MESSENGER)):
    return f"""
<section class="cta-strip">
  <div class="wrap">
    <h2 class="mega reveal">{title}</h2>
    <p>{text}</p>
    <div class="actions">
      <a class="btn" href="{primary[1]}"{' target="_blank" rel="noopener"' if primary[1].startswith('http') else ''}>{primary[0]}</a>
      <a class="btn btn--ghost" href="{ghost[1]}"{' target="_blank" rel="noopener"' if ghost[1].startswith('http') else ''}>{ghost[0]}</a>
    </div>
  </div>
</section>"""


def contact_block(heading_tag="h2", heading="Contact Us"):
    return f"""
<section class="section" id="contact">
  <div class="wrap">
    <div class="section-head">
      <{heading_tag} class="mega reveal">{heading}</{heading_tag}>
      <p>Questions, group bookings or event inquiries? Our front desk is open 24/7.</p>
    </div>
    <div class="contact-grid">
      <div class="reveal">
        <span class="eyebrow">Location</span>
        <p class="address">Brgy. San Vicente Rd, Urdaneta, 2428 Pangasinan, Philippines</p>
        <a class="cta-link" href="{DIRECTIONS}" target="_blank" rel="noopener">Get directions</a>
        <ul class="contact-list mt-2">
          <li><a href="{TEL}">{img("images/1959251.png", "")}<span class="label">Call</span><span class="value">075 600 5041</span></a></li>
          <li><a href="{WHATSAPP}" target="_blank" rel="noopener">{img("images/3670051.png", "")}<span class="label">WhatsApp</span><span class="value">+63 919 360 0267</span></a></li>
          <li><a href="{VIBER}">{img("images/3955059.png", "")}<span class="label">Viber</span><span class="value">+63 919 360 0267</span></a></li>
          <li><a href="{MESSENGER}" target="_blank" rel="noopener">{img("images/3670232.png", "")}<span class="label">Messenger</span><span class="value">m.me/levohotel</span></a></li>
          <li><a href="{EMAIL}">{img("images/482138-87434c1c.png", "")}<span class="label">Email</span><span class="value">info@levohotel.com</span></a></li>
        </ul>
      </div>
      <div class="map-frame reveal">
        <iframe src="{MAP_EMBED}" title="Map showing Levo Hotel in Urdaneta City, Pangasinan" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      </div>
    </div>
  </div>
</section>"""


def page_hero(h1, intro, side="", media=None):
    m = ""
    if media:
        m = f'\n  <div class="wrap-wide page-hero-media">{img(media[0], media[1], lazy=False, priority=True)}</div>'
    grid = ""
    if intro or side:
        grid = f"""
    <div class="intro-grid">
      <div>{intro}</div>
      <div>{side}</div>
    </div>"""
    return f"""
<section class="page-hero">
  <div class="wrap">
    <h1 class="mega">{h1}</h1>{grid}
  </div>{m}
</section>"""


def write(p, body):
    out = head(p) + "\n" + header(p["file"]) + body + "\n" + FOOTER
    with open(os.path.join(ROOT, p["file"]), "w") as f:
        f.write(out)
    print("wrote", p["file"], len(out))


# ---------------------------------------------------------------- pages

def page_index():
    p = dict(file="index.html",
             title="Levo Hotel - Book Direct for Guaranteed Lowest Rates - Tallest building in Urdaneta, Pangasinan",
             desc="Levo Hotel in Urdaneta City, Pangasinan - Hotel, Events venue, Conference hall,  KTV/karaoke, Coffee shop,",
             keywords="Best hotel in Urdaneta, Luxury hotel in Pangasinan, Urdaneta business hotel, hotel near philippine urdaneta temple, hotel near SM City Urdaneta Central",
             ld=[HOTEL_LD], preload="images/levo-exterior-compress.jpg")
    cards = "\n".join(f"""      <a class="room-card reveal" href="rooms.html#{r['id']}">
        <div class="media">{img(r['imgs'][0][0], r['imgs'][0][1])}</div>
        <h3>{r['name']}</h3>
        <p class="spec">{r['bed']} · {r['size']} · Sleeps {r['sleeps']}</p>
      </a>""" for r in ROOMS)
    attractions = [
        ("images/Screenshot2023-11-07at5.41.54PM.jpg", "SM City Urdaneta Central mall at night", "SM City Urdaneta Central", "5 minutes"),
        ("images/Screenshot2023-11-08at10.27.28PM.jpg", "Manaoag Church, Minor Basilica of Our Lady of Manaoag", "Manaoag Church", "20 minutes"),
        ("images/urdaneta-philippines-temple-45874-main-min.jpg", "Urdaneta Philippines Temple at dusk", "Urdaneta Philippines Temple", "5 minutes"),
    ]
    att = "\n".join(f"""      <article class="attraction reveal">
        {img(s, a)}
        <div class="txt"><h3>{t}</h3><p><strong>{d}</strong> drive from Levo Hotel</p></div>
      </article>""" for s, a, t, d in attractions)

    body = f"""

<section class="hero hero--overlay">
  <div class="hero-media">
    {img("images/levo-exterior-compress.jpg", "Levo Hotel building at dusk with lit windows, the tallest building in Urdaneta City, Pangasinan", lazy=False, priority=True)}
  </div>
  <div class="hero-content">
    <div class="wrap-wide">
      <h1 class="mega">Modern &amp; luxury hotel in <em>Urdaneta City, Pangasinan</em></h1>
      <div class="actions">
        <a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book now</a>
      </div>
    </div>
  </div>
</section>

<section class="section panel-bg" id="rooms">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Our Rooms</h2>
    </div>
    <div class="room-grid">
{cards}
    </div>
    <p class="center mt-2"><a class="cta-link" href="rooms.html">View all rooms &amp; rates</a></p>
  </div>
</section>

<section class="section eat-drink" id="dining">
  <div class="wrap-wide">
    <div class="section-head">
      <h2 class="mega reveal">Eat &amp; <em>Drink</em></h2>
      <p class="reveal">Two places to eat under one roof: modern Chinese at Jia, and coffee and all-day bites at Elcazo. Open to guests and locals, with delivery straight to your room.</p>
    </div>
    <div class="dine-grid">
      <article class="dine-card reveal">
        <div class="dine-media">{img("images/LevoHotel-48-min.jpg", "Jia Modern Cuisine restaurant entrance with orange sign and green wall at Levo Hotel")}</div>
        <div class="dine-txt">
          <span class="eyebrow">Restaurant · Modern Chinese</span>
          <h3>Jia Modern Cuisine</h3>
          <p class="lede">Authentic Chinese with a modern twist.</p>
          <p>Generous plates made to share, perfect for family lunches, business dinners and everything in between.</p>
          {ext(JIA_MENU, "See the Jia menu")}
        </div>
      </article>
      <article class="dine-card reveal">
        <div class="dine-media">{img("images/LevoHotel-1-min.jpg", "Elcazo Bistro and Cafe entrance with wood slat wall at Levo Hotel")}</div>
        <div class="dine-txt">
          <span class="eyebrow">Bistro &amp; cafe · All day</span>
          <h3>Elcazo Bistro &amp; Cafe</h3>
          <p class="lede">Handcrafted coffee &amp; artisan pastries.</p>
          <p>Grab a latte on your way out, linger over pastries on the alfresco patio, or have coffee brought up to your door.</p>
          {ext(ELCAZO, "See the Elcazo menu")}
        </div>
      </article>
    </div>
  </div>
</section>
{feature("Events &amp; Celebrations",
         collage(("images/napateg-1.jpg", "Napateg reception hall at Levo Hotel set for a wedding reception, with a sculpted ceiling, chandeliers and a red aisle")),
         f'''      <span class="eyebrow">Weddings · Birthdays · Meetings · KTV</span>
      <p class="lede">Big days deserve a big room.</p>
      <p>Our ballroom brings timeless elegance and modern luxury to weddings, debuts, birthdays and corporate gatherings, with private KTV rooms and meeting spaces for the smaller moments.</p>
      <a class="cta-link" href="event-venues.html">Explore event venues</a>''', hid="events")}

<section class="section" id="amenities">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Amenities</h2>
      <p class="reveal">Everything you need for a comfortable stay, whether you're in town for business, a celebration or a pilgrimage.</p>
    </div>
    {amenity_cols()}
    <p class="cta-row mt-3 reveal"><a class="btn" href="amenities.html">See all amenities</a></p>
  </div>
</section>

<section class="section panel-bg" id="nearby">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Nearby Attractions</h2>
      <p class="reveal">Stay central. Shopping, faith landmarks and the best of Pangasinan are minutes away.</p>
    </div>
    <div class="attractions">
{att}
    </div>
  </div>
</section>

<section class="band" aria-labelledby="why-levo">
  <div class="wrap">
    <h2 id="why-levo" class="visually-hidden">Why stay at Levo Hotel</h2>
    <div class="band-grid">
      <div class="band-item reveal"><span class="num">01</span><h3>Brand new hotel</h3><p>Enjoy our brand new hotel inspired with youthful and hip design.</p></div>
      <div class="band-item reveal"><span class="num">02</span><h3>Luxury</h3><p>Affordable luxury and modern accommodation.</p></div>
      <div class="band-item reveal"><span class="num">03</span><h3>Elegant</h3><p>Where heights meet hospitality.</p></div>
      <div class="band-item reveal"><span class="num">04</span><h3>Breathtaking view</h3><p>Experience breathtaking views from the tallest building in Urdaneta City!</p></div>
    </div>
  </div>
</section>
{contact_block()}"""
    write(p, body)


def page_rooms():
    p = dict(file="rooms.html", title="Rooms & Suites | Levo Hotel Urdaneta, Pangasinan",
             og_title="Rooms & Suites at Levo Hotel, Urdaneta City",
             desc="Rooms and suites at Levo Hotel, Urdaneta City, Pangasinan: Deluxe Queen to Presidential Suite, from ₱2,800. Book direct for guaranteed lowest rates.",
             og_image="images/executiveRoom.jpg")
    pills = "".join(f'<a href="#{r["id"]}">{r["name"]}</a>' for r in ROOMS)
    blocks = []
    for i, r in enumerate(ROOMS):
        slides = "".join(img(s, a) for s, a in r["imgs"])
        car = f"""<div class="carousel" aria-roledescription="carousel" aria-label="{r['name']} photos">
      <div class="carousel-track" tabindex="0">{slides}</div>
      <button class="carousel-btn prev" type="button" aria-label="Previous photo">←</button>
      <button class="carousel-btn next" type="button" aria-label="Next photo">→</button>
      <span class="carousel-count" aria-hidden="true">1 / {len(r['imgs'])}</span>
    </div>"""
        copy = f"""      <dl class="room-facts">
        <div><dt>Bed</dt><dd>{r['bed']}</dd></div>
        <div><dt>Size</dt><dd>{r['size']}</dd></div>
        <div><dt>Sleeps</dt><dd>{r['sleeps']}</dd></div>
      </dl>
      <p>{r['copy']}</p>
      <p class="rate">Rate starts at <strong>₱{r['rate']}</strong></p>
      <p style="display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center;margin:0">
        <a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book now</a>
      </p>"""
        blocks.append(feature(r["name"], car, copy, flip=bool(i % 2), extra_cls="room-detail", hid=r["id"]))
    body = page_hero("Rooms &amp; Suites",
                     "<p class=\"lede\">Six ways to stay high above Urdaneta.</p><p>Every room at Levo Hotel pairs youthful, modern design with the comforts you actually use: a smart TV, mini bar, coffee maker, plush bathrobes and fast, free WiFi. Book direct for guaranteed lowest rates.</p>",
                     f'<nav class="room-index" aria-label="Room types">{pills}</nav>') + "".join(blocks) + f"""

<section class="section panel-bg" id="amenities">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Hotel Amenities</h2>
      <p class="reveal">Included with every stay at Levo Hotel.</p>
    </div>
    {amenity_cols()}
    <p class="cta-row mt-3 reveal"><a class="btn" href="amenities.html">See all amenities</a></p>
  </div>
</section>
""" + cta_strip("Ready to <em>stay?</em>", "Book direct on our website for guaranteed lowest rates, or message our front desk for group and long-stay inquiries.")
    write(p, body)


def page_amenities():
    p = dict(file="amenities.html", title="Amenities | Levo Hotel Urdaneta, Pangasinan",
             desc="Levo Hotel amenities in Urdaneta City: free WiFi, restaurant, coffee shop, room service, spa, game room, KTV rooms, shuttle and laundry service.",
             og_image="images/playRoom.jpg")
    room_list = ["Smart TV", "Mini fridge", "Toiletries", "Coffee maker", "Mini bar", "Slippers", "Desk", "Sofa", "Bathrobes"]
    body = page_hero("Amenities",
                     "<p class=\"lede\">Stay in, eat well, play hard, rest easy.</p><p>From room service and spa treatments to billiards and karaoke, Levo Hotel has everything you need without ever leaving the building.</p>") + f"""

<section class="section--tight">
  <div class="wrap">
    <h2 class="visually-hidden">Hotel and room amenities</h2>
    {amenity_cols("Hotel Amenities", "Room Amenities", room_list)}
  </div>
</section>
{feature("Room Service",
         collage(("images/LevoHotel-48-min.jpg", "Jia Modern Cuisine restaurant at Levo Hotel"),
                 ("images/LevoHotel-1-min.jpg", "Elcazo Bistro and Cafe at Levo Hotel")),
         f'''      <span class="eyebrow">Delivered to your door</span>
      <p class="lede">Dinner in bed? Say less.</p>
      <p>Our room service offers a wide range of selections, from authentic Chinese dishes by Jia Modern Cuisine to handcrafted coffee and pastries from El Cazo Bistro &amp; Café, delivered right to your door.</p>
      <p style="display:flex;flex-wrap:wrap;gap:10px 28px;margin:0">{ext(JIA_MENU, "Jia menu")} {ext(ELCAZO, "Elcazo menu")}</p>''')}
{feature("Spa Service",
         collage(("images/spa-room.jpg", "Spa treatment room at Levo Hotel with a massage bed, orange accent wall and warm lighting")),
         '''      <span class="eyebrow">Rest &amp; recharge</span>
      <p class="lede">Rejuvenate body and mind.</p>
      <p>Rejuvenate your body and mind with our relaxing spa services. From soothing massages to revitalizing treatments, our skilled therapists are here to help you unwind and restore your energy in complete comfort.</p>''', flip=True)}
{feature("Play &amp; Unwind",
         collage(("images/playRoom.jpg", "Levo Hotel game room with billiards and table tennis")),
         '''      <span class="eyebrow">Game room · KTV · Spa</span>
      <p class="lede">Billiards, karaoke and a little pampering.</p>
      <p>Rack up a game of billiards, belt out your favorite song in a private karaoke room, then unwind with a soothing massage from our spa therapists. Our game room also has board games for guests of all ages.</p>''', hid="play")}
""" + cta_strip("Your stay, <em>sorted.</em>", "Book direct for guaranteed lowest rates. Have a question about our amenities? Message us anytime.")
    write(p, body)


def page_event_venues():
    p = dict(file="event-venues.html", title="Event Venues & Function Rooms in Urdaneta, Pangasinan | Levo Hotel",
             og_title="Event Venues, Weddings & KTV at Levo Hotel, Urdaneta City",
             desc="Function rooms for weddings, birthdays, seminars and conferences at Levo Hotel, Urdaneta City, Pangasinan, plus private KTV rooms.",
             og_image="images/napateg-1.jpg")
    rooms = "\n".join(f"""      <article class="venue-card fn-room reveal" id="{rid}">
        <a href="{src}" class="fn-media">{img(src, alt)}</a>
        <div class="txt"><span class="eyebrow">{kind}</span><h3>{name}</h3></div>
      </article>""" for rid, name, src, alt, kind, d in FUNCTION_ROOMS)
    includes = "\n".join(f"          <li>{x}</li>" for x in KTV_INCLUDES)
    body = page_hero("Event Venues",
                     "<p>We host weddings, birthdays, seminars, conferences and private KTV parties. Our events team helps with setup, catering from our in-house restaurants, and rooms for your guests.</p>") + f"""

<section class="ticker-band">
  <div class="wrap">
    <h2 class="visually-hidden">Events we host</h2>
    <ul class="ticker reveal"><li>Wedding</li><li>Birthday party</li><li>Seminar</li><li>Conference</li><li>KTV/karaoke</li><li>Social events</li></ul>
  </div>
</section>

<section class="section section--compact" id="function-rooms">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Function Rooms</h2>
      <p class="reveal">Three spaces for every size of celebration, from grand weddings to focused seminars.</p>
    </div>
    <div class="fn-grid" data-lightbox>
{rooms}
    </div>
  </div>
</section>
{feature("Private Rooms/KTV",
         collage(("images/ktv-room-1.jpg", "Private KTV room at Levo Hotel with round tables and a projector screen")),
         f'''      <p class="lede lede--orange">Celebrate your special moments in style.</p>
      <p>Get exclusive use of a private room with karaoke for 4 hours. Your rate is consumable, so it goes straight to food and drinks from Jia Modern Cuisine.</p>
      <ul class="amenity-list ktv-includes">
{includes}
      </ul>
      <a class="btn" href="private-rooms.html">Explore private rooms/KTV</a>''', hid="ktv", extra_cls="feature--compact")}

<section class="section section--compact" id="gallery">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Gallery</h2>
    </div>
    <div class="gallery-block" id="weddings">
      {gallery(EV_WEDDING_PHOTOS)}
    </div>
    <div class="gallery-block" id="birthdays">
      {gallery(EV_BDAY_PHOTOS)}
    </div>
  </div>
</section>
""" + cta_strip("Let's plan your <em>event</em>", "Tell us your date, guest count and the kind of celebration you have in mind, from weddings to seminars. We'll take it from there.",
                primary=("Message us", MESSENGER), ghost=("Call 075 600 5041", TEL))
    write(p, body)


def page_private_rooms():
    p = dict(file="private-rooms.html", title="Private Rooms & KTV in Urdaneta, Pangasinan | Levo Hotel",
             og_title="Private Rooms & KTV at Levo Hotel, Urdaneta City",
             desc="Private KTV rooms at Levo Hotel, Urdaneta City for 10 to 60 guests: 4 hours with projector, sound system and karaoke. Consumable rates from ₱6,000.",
             og_image="images/ktv-room-1.jpg", preload="images/ktv-room-1.jpg")
    includes = "\n".join(f"          <li>{x}</li>" for x in KTV_INCLUDES)
    rates = "\n".join(f"""        <div class="rate-card reveal"><span class="pax">{pax} pax</span><span class="amt">₱{amt}</span></div>""" for pax, amt in KTV_RATES)
    body = page_hero("Private Rooms/KTV",
                     "<p class=\"lede lede--big\">Celebrate your special moments in style.</p><p>Birthdays, anniversaries, baptisms, team meetings or a karaoke night with friends: whatever the occasion, our private rooms are yours. Food and drinks come from <a href=\"https://jiamoderncuisine.com/menu\" target=\"_blank\" rel=\"noopener\">Jia Modern Cuisine's Chinese menu</a>.</p>"
                     f'<p class="hero-cta"><a class="btn" href="{JIA_MESSENGER}" target="_blank" rel="noopener">Reserve your spot</a></p>', "",
                     ("images/ktv-room-1.jpg", "Private KTV room at Levo Hotel in Urdaneta City with round tables and a projector screen")) + f"""

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Gallery</h2>
      <p class="reveal">Rooms for small groups and big parties. Tap any photo to view it larger.</p>
    </div>
    {gallery(KTV_PHOTOS)}
    <p class="cta-row mt-2"><a class="btn" href="{JIA_MESSENGER}" target="_blank" rel="noopener">Reserve your spot</a> {ext(CANVA_KTV, "View full KTV gallery")}</p>
  </div>
</section>

<section class="section panel-bg" id="video">
  <div class="wrap">
    <div class="section-head">
      <h2 class="mega reveal">Inside the <em>Rooms</em></h2>
    </div>
    <div class="video-feature reveal">
      <button class="yt" type="button" data-id="{KTV_VIDEO}" aria-label="Play video tour of the Levo Hotel private KTV rooms"><img src="https://i.ytimg.com/vi/{KTV_VIDEO}/maxresdefault.jpg" alt="Video tour of the private KTV rooms at Levo Hotel" width="1280" height="720" loading="lazy" decoding="async"><span class="play" aria-hidden="true"></span></button>
    </div>
    <p class="cta-row mt-2"><a class="btn" href="{JIA_MESSENGER}" target="_blank" rel="noopener">Reserve your spot</a></p>
  </div>
</section>

<section class="section--tight" id="menu">
  <div class="wrap">
    <p class="menu-link reveal">Your consumable rate goes to food and drinks from Jia Modern Cuisine. {ext(JIA_MENU, "View the Jia menu")}</p>
  </div>
</section>

<section class="section" id="rates">
  <div class="wrap">
    <div class="ktv-info">
      <div class="reveal">
        <h2 class="h-display">All rooms include</h2>
        <ul class="amenity-list">
{includes}
        </ul>
      </div>
      <div class="reveal">
        <h2 class="h-display">Terms of use</h2>
        <dl class="room-facts ktv-terms">
          <div><dt>Use of venue</dt><dd>4 hours</dd></div>
          <div><dt>Service charge</dt><dd>10%</dd></div>
        </dl>
      </div>
    </div>
    <div class="section-head mt-3">
      <h2 class="mega reveal">Rates</h2>
      <p class="reveal">Exclusive use of a private room with KTV for 4 hours. The rate is consumable: use it to order food and drinks.</p>
    </div>
    <div class="rate-grid">
{rates}
    </div>
    <p class="cta-row mt-2"><a class="btn" href="{JIA_MESSENGER}" target="_blank" rel="noopener">Reserve your spot</a></p>
  </div>
</section>

<section class="cta-strip">
  <div class="wrap">
    <h2 class="mega reveal">Reserve your <em>spot</em></h2>
    <p>Message Jia Modern Cuisine to check availability, or call 0981 267 6693.</p>
    <div class="actions">
      <a class="btn" href="{JIA_MESSENGER}" target="_blank" rel="noopener">Messenger</a>
      <a class="btn btn--ghost" href="{JIA_VIBER}">Viber</a>
      <a class="btn btn--ghost" href="{JIA_TEL}">Call 0981 267 6693</a>
    </div>
  </div>
</section>"""
    write(p, body)


def redirect_page(fname, title, target, canonical, msg):
    """Old URL merged into another page: keep it working (and pass its Google
    ranking on) with an instant redirect + canonical."""
    out = f"""<!DOCTYPE html>
<html lang="en-PH">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="canonical" href="{SITE}{canonical.removesuffix('.html')}">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="icon" href="images/favicon.png">
<script>location.replace("{target.split('#')[0]}" + location.search + "#{target.split('#')[1]}");</script>
</head>
<body>
<p>{msg} <a href="{target}">Event Venues page</a>.</p>
</body>
</html>
"""
    with open(os.path.join(ROOT, fname), "w") as f:
        f.write(out)
    print("wrote", fname, "(redirect)")


def page_weddings_redirect():
    redirect_page("weddings.html", "Weddings | Levo Hotel Urdaneta, Pangasinan", "event-venues.html#weddings",
                  "event-venues.html", "Weddings at Levo Hotel have moved to our")


def page_birthdays_redirect():
    redirect_page("birthdays.html", "Birthdays | Levo Hotel Urdaneta, Pangasinan", "event-venues.html#birthdays",
                  "event-venues.html", "Birthdays at Levo Hotel have moved to our")


def page_gallery():
    p = dict(file="gallery.html", title="Gallery | Levo Hotel Urdaneta, Pangasinan",
             desc="Photos of Levo Hotel in Urdaneta City, Pangasinan: rooms and suites, weddings and birthday celebrations.",
             og_image="images/executiveRoom.jpg")
    sec = lambda hid, t, d, photos, link="", bg="": f"""
<section class="section{bg}" id="{hid}">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h-display reveal">{t}</h2>
      <p class="reveal">{d}</p>
    </div>
    {gallery(photos)}{('<p class="mt-2">' + link + '</p>') if link else ''}
  </div>
</section>"""
    canva_sec = lambda hid, t, d, url, label, bg="": f"""
<section class="section{bg}" id="{hid}">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h-display reveal">{t}</h2>
      <p class="reveal">{d}</p>
    </div>
    <div class="canva-embed reveal">
      <iframe src="{e(url.split('?')[0] + '?embed')}" title="{label}" loading="lazy" allowfullscreen allow="fullscreen"></iframe>
    </div>
    <p class="mt-2">{ext(url, "View full screen")}</p>
  </div>
</section>"""
    body = page_hero("Gallery",
                     "<p class=\"lede\">A look around Levo Hotel.</p><p>Rooms, food, celebrations and views from the tallest building in Urdaneta City. Tap any photo to view it larger.</p>",
                     '<nav class="room-index" aria-label="Gallery sections"><a href="#rooms">Rooms</a><a href="#weddings">Weddings</a><a href="#birthdays">Birthdays</a></nav>') + \
        sec("rooms", "Rooms &amp; Suites", "Modern rooms with warm wood, crisp linens and big windows.", ROOM_PHOTOS, '<a class="cta-link" href="rooms.html">View rooms &amp; rates</a>') + \
        canva_sec("weddings", "Wedding Gallery", "Timeless celebrations in our ballroom.", CANVA_WED, "Levo Hotel wedding photo gallery slideshow", " panel-bg") + \
        canva_sec("birthdays", "Birthday Gallery", "Themed parties for every age.", CANVA_BDAY, "Levo Hotel birthday party photo gallery slideshow") + \
        cta_strip("See it in <em>person</em>", "Book direct for guaranteed lowest rates.")
    write(p, body)


def page_contact():
    p = dict(file="contact.html", title="Contact Us | Levo Hotel Urdaneta, Pangasinan",
             desc="Contact Levo Hotel, Urdaneta City, Pangasinan. Front desk 075 600 5041, WhatsApp/Viber +63 919 360 0267, info@levohotel.com.",
             keywords="Contact Us", og_image="images/levoFront.jpeg", ld=[HOTEL_LD])
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <div class="split">
      <div>
        <h1 class="mega">Contact Us</h1>
        <p class="lede">We'd love to hear from you.</p>
        <p>Reservations, group bookings, events or just a quick question: reach our front desk 24/7 by phone, chat or email.</p>
        <p style="display:flex;flex-wrap:wrap;gap:12px;margin-top:20px">
          <a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book now</a>
          <a class="btn btn--ghost" href="{TEL}">Call front desk</a>
        </p>
      </div>
      <div>{img("images/levoFront.jpeg", "Levo Hotel building in Urdaneta City, Pangasinan", lazy=False, priority=True)}</div>
    </div>
  </div>
</section>
{contact_block(heading="Find Us")}"""
    write(p, body)


for fn in [page_index, page_rooms, page_amenities, page_event_venues, page_private_rooms, page_weddings_redirect, page_birthdays_redirect, page_gallery, page_contact]:
    fn()
