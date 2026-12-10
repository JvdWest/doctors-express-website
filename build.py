"""Generates the site into docs/. Edit the details below, then run: python build.py"""
import datetime
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import quote_plus

# ---- Business details: change them here, then rebuild ----
PHONE = "012 051 3499"
WHATSAPP = "+27 74 336 7117"  # virtual consultations
EMAIL_TO = "jacvdwn@gmail.com"  # or the random alias FormSubmit emails you after activation
DOMAIN = "doctorsexpress.co.za"
STREET, SUBURB, CITY = "Cnr Simon Vermooten Road and Rossouw Street", "Die Wilgers", "Pretoria"
CENTRE = "Willows Crossing Shopping Centre"
OPENING = datetime.date(2027, 2, 1)  # also OPENING in docs/assets/site.js
HOURS = [("Monday to Friday", "9:00 to 17:30"), ("Saturday", "9:00 to 15:00"),
         ("Sunday", "9:00 to 13:00"), ("Public holidays", "9:00 to 13:00")]
# -----------------------------------------------------------

OUT = Path(__file__).parent / "docs"
URL = f"https://{DOMAIN}/"
TEL = "+27" + re.sub(r"\D", "", PHONE)[1:]
WA = "https://wa.me/" + re.sub(r"\D", "", WHATSAPP) + "?text=" + quote_plus("Hi, I'd like a virtual consultation.").replace("+", "%20")
MAPS = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(f"{CENTRE}, {SUBURB}, {CITY}")
PREOPEN = datetime.date.today() < OPENING
CALL = f'<a class="btn" href="tel:{TEL}">Call {PHONE}</a>'
EMERGENCY = ('<p class="note"><strong>Is it an emergency?</strong> For chest pain, trouble breathing, heavy bleeding or a '
             'serious injury, call <a href="tel:10177">10177</a> or <a href="tel:112">112</a>, or go to your nearest emergency unit.</p>')

# slug, icon, tile title, tile text, <title>, meta description, h1, lead, body, faqs
SERVICES = [
    ("gp-consultations", "consultations", "GP consultations",
     "Feeling sick, a cough that won't go away, a child with a fever, a chronic condition or a sick note. Start here.",
     "Walk-In GP &amp; Sick Notes, Pretoria East",
     "See a GP or get a sick note at Willows Crossing, Pretoria East, without an appointment. Open 7 days. All medical aids, no co-payments.",
     "See a GP without an appointment",
     "Come in when you feel sick, not when the diary has a gap. Our doctors see adults and children at Willows Crossing, seven days a week.",
     """<h2>What you can see a GP for</h2>
<ul><li>Colds, flu, sore throats, coughs and sinus trouble</li><li>Earache, skin rashes and eye infections</li><li>Stomach upsets and bladder infections</li><li>Children's fevers and common childhood illnesses</li><li>Back, joint and muscle pain</li><li>High blood pressure, diabetes, asthma and other ongoing conditions</li></ul>
<p>Not sure if it's something a GP can help with? Come in anyway. If you need a specialist, the doctor will refer you.</p>
<h2>Sick notes</h2><p>Too sick for work or school? Come in while you're ill. If the doctor examines you and finds you're not fit to go, you'll get a sick note (medical certificate) at your visit.</p>
<h2>What to bring</h2>
<ul><li>Your medical aid card, if you have one</li><li>A list of medicines you take, and any recent test results</li></ul>""" + EMERGENCY,
     [("Can I get a sick note without an appointment?", "Yes, walk in and see a doctor. They give a sick note when they find you're not fit for work or school."),
      ("Can I bring my child without an appointment?", "Yes. Children and adults are welcome, and you don't need an appointment for either."),
      ("Can I come in on a Sunday?", "Yes. We're open on Sundays and public holidays from 9:00 to 13:00.")]),
    ("minor-procedures", "minor-injuries", "Stitches and minor procedures",
     "Wound stitching, mole and toenail removal, foreign objects, drips and other minor surgery.",
     "Stitches, Mole &amp; Toenail Removal, Pretoria East",
     "Walk-in stitches, mole, toenail and foreign object removal, drips and minor surgery at Willows Crossing, Pretoria East. Open 7 days, no appointment.",
     "Stitches, moles and toenails, done here",
     "Our practice is equipped for minor surgical procedures, so a small problem doesn't have to mean a long wait in casualty.",
     """<h2>Procedures we do</h2>
<h3>Wound stitching</h3><p>Cuts are best cleaned and closed within hours, so come in as soon as you can. Press a clean cloth firmly on the wound on your way. Tell us when you last had a tetanus injection.</p>
<h3>Mole removal</h3><p>The doctor looks at the mole first and talks through whether to remove it. A removed mole can be sent to a laboratory for testing. If a mole is changing in size, shape or colour, or bleeding, don't wait.</p>
<h3>Toenail removal</h3><p>For ingrown or damaged toenails. The toe is numbed with local anaesthetic first. Wear open shoes, because you'll leave with a bandage.</p>
<h3>Removal of foreign objects</h3><p>For splinters, or something stuck in the skin, eye, ear or nose. Don't dig for it or rub, because that can push it deeper. If someone has swallowed a battery or magnet, or is struggling to breathe, go straight to an emergency unit.</p>
<h3>Drips</h3><p>If the doctor finds that you need fluids or medicine through a vein, for example when you're dehydrated, we can put up a drip at the practice.</p>
<h3>Other minor surgery</h3><p>Ask us about other lumps, bumps and skin problems. The doctor will tell you if it can be done here or needs a referral.</p>
<h2>Before you come</h2><p>Tell the doctor about any allergies, and if you take blood thinners, have diabetes or might be pregnant.</p>""" + EMERGENCY,
     [("Do I need an appointment for stitches?", "No. Walk in, and tell reception when you arrive that you have an open wound."),
      ("Will it be done the same day?", "The doctor examines you first and decides with you. Some procedures may need planning or a referral.")]),
    ("pap-smear-family-planning", "family-care", "Pap smears and family planning",
     "Cervical screening and contraception advice, in private.",
     "Pap Smear &amp; Family Planning, Pretoria East",
     "Walk-in pap smears and family planning at Willows Crossing, Pretoria East. Open 7 days a week, no appointment. All medical aids accepted.",
     "Pap smears and family planning",
     "Private, unhurried care for a check that's easy to put off. No appointment to book, so there's one less reason to.",
     """<h2>Pap smears</h2>
<p>A pap smear checks the cervix for early cell changes, which can be treated before they become cancer. The test takes a few minutes and the sample goes to a laboratory.</p>
<p>How often you need one depends on your age, your history and your HIV status. The doctor will advise you.</p>
<h3>Getting ready</h3><ul><li>Come when you're not having your period</li><li>For two days before, avoid sex, tampons and vaginal creams</li><li>Bring the date of your last pap smear, if you know it</li></ul>
<h2>Family planning</h2><p>Talk to a doctor about the contraceptive options that suit your health and your plans, or about preparing for pregnancy. If you need emergency contraception, come as soon as possible, because it works best early.</p>""",
     [("Does a pap smear hurt?", "Most people feel some pressure or brief discomfort. Tell the doctor if it hurts, and they'll stop."),
      ("Is it confidential?", "Yes. What you discuss with the doctor stays private.")]),
    ("hiv-testing-lab-tests", "health-checks", "HIV, ECG and lab tests",
     "Confidential HIV testing, heart tracings (ECG), blood tests and other laboratory work.",
     "HIV Test, ECG &amp; Blood Tests, Pretoria East",
     "Walk-in HIV testing, ECGs, blood tests and lab tests at Willows Crossing, Pretoria East. Open 7 days a week, no appointment needed.",
     "HIV testing, ECGs and lab tests",
     "Walk in, get tested and talk to a doctor about the result. It's confidential, and nobody here will judge you.",
     """<h2>HIV testing</h2>
<p>Testing is voluntary and confidential. The doctor explains the test, answers your questions, and talks you through the result and any next steps.</p>
<p>It can take some weeks after exposure for a test to become positive, so you may be asked to test again.</p>
<p class="note"><strong>Exposed in the last 72 hours?</strong> Medicine called PEP can prevent HIV, but it must start within 72 hours and the sooner the better. Don't wait for us to open: go to the nearest emergency unit if we're closed.</p>
<h2>ECG</h2><p>An ECG records your heart's electrical activity. It's painless and takes a few minutes: small stickers go on your chest, arms and legs while you lie still. Your doctor may suggest one for palpitations or high blood pressure, or your insurer may ask for it.</p>
<p class="note"><strong>Chest pain right now?</strong> Don't come to us for an ECG. Call <a href="tel:10177">10177</a> or <a href="tel:112">112</a>.</p>
<h2>Blood and other lab tests</h2><p>We arrange laboratory tests such as blood counts, cholesterol, blood sugar, kidney and liver function, and urine tests. The doctor decides with you which ones are useful.</p>
<h3>Getting ready</h3><p>Some blood tests need you to fast, so call us first if you're unsure. Keep taking your usual medicine unless a doctor tells you otherwise.</p>""",
     [("Will anyone find out I had an HIV test?", "Your result is confidential and is given only to you. If your medical aid pays for the test, it receives a claim, so ask us to explain before you test."),
      ("How long do lab results take?", "It depends on the test. The doctor will tell you when to expect yours.")]),
    ("travel-medicine", "vaccinations", "Vaccinations and travel medicine",
     "Vaccinations for adults and children, malaria prevention and advice before your trip.",
     "Vaccinations &amp; Travel Doctor, Pretoria East",
     "Walk-in vaccinations and travel medicine at Willows Crossing, Pretoria East. Malaria prevention and advice before your trip. Open 7 days.",
     "Vaccinations and travel medicine",
     "Stay well at home and away. Walk in for a vaccination, or for advice before you travel.",
     """<h2>Vaccinations</h2><p>Walk in for a vaccination, for yourself or your child. The doctor checks which ones you need and whether they're right for you. Bring your vaccination record, or your child's Road to Health book.</p>
<p>Want a specific vaccine? <a href="tel:{TEL}">Call us first</a> so we can check that it's in stock.</p>
<h2>Before you travel</h2>
<ul><li>Malaria risk, and tablets to prevent it</li><li>Advice on which vaccines your destination calls for</li><li>Travelling with a chronic condition, while pregnant or with children</li><li>Letters for medicine you carry with you</li></ul>
<h2>When to come before a trip</h2><p>Four to six weeks before you leave is best, because some vaccines need time to work. Leaving sooner? Come anyway, as there's often still something useful to do.</p>
<h2>Yellow fever</h2><p>Some countries won't let you in without a yellow fever certificate, which only becomes valid 10 days after the vaccine. Only licensed centres may give it, so <a href="tel:{TEL}">call us first</a> to check where you can get it.</p>
<h2>What to bring for travel advice</h2><ul><li>Your itinerary, with any stopovers</li><li>Your vaccination record</li><li>A list of the medicines you take</li></ul>""".replace("{TEL}", TEL),
     [("Do I need an appointment for a vaccination?", "No. Walk in any day of the week during opening hours."),
      ("Do I need malaria tablets for the Kruger Park?", "It depends on the season, your health and where you'll stay. The doctor will advise you.")]),
    ("pdp-insurance-medicals", "sick-notes", "PDP and insurance medicals",
     "Medical examinations and forms for your driving permit or your insurer.",
     "PDP Medical &amp; Insurance Medicals, Pretoria East",
     "Walk-in PDP (PrDP) medicals and insurance medical examinations at Willows Crossing, Pretoria East. Open 7 days a week, no appointment needed.",
     "PDP and insurance medicals",
     "Need a doctor to examine you and complete a form? Come before work, at lunch or on Saturday.",
     """<h2>PDP medicals</h2>
<p>You need a medical certificate to apply for or renew a professional driving permit (PDP or PrDP). The doctor checks your general health and eyesight, and completes the form.</p>
<h3>Bring with you</h3><ul><li>Your ID and driver's licence</li><li>The medical certificate form from your licensing centre</li><li>Your glasses or contact lenses</li><li>A list of any medicines you take</li></ul>
<p>The certificate is only accepted for a limited time, so have the medical shortly before you apply.</p>
<h2>Insurance medicals</h2><p>For life cover, disability cover and other policies. Bring your ID and the insurer's forms, and check with your insurer or broker whether you need to fast and who pays.</p>""",
     [("Can a doctor refuse to sign my PDP form?", "Yes. The doctor has to report honestly. If something is found, they'll explain it and what you can do about it."),
      ("Does medical aid pay for a PDP medical?", "Medical aids often don't cover medicals for licences or insurance. Call us for the fee.")]),
    ("virtual-consultations", "virtual", "Virtual consultations",
     "Talk to one of our doctors online when you can't come in.",
     "Virtual Doctor Consultation, Online GP",
     "Talk to a DoctorsExpress GP online. Virtual consultations for advice, follow-ups and results, from our walk-in practice in Pretoria East.",
     "See a doctor from where you are",
     "Can't get to Willows Crossing? Talk to one of our doctors in a virtual consultation.",
     """<h2>When a virtual consultation works well</h2>
<ul><li>Follow-ups and test results</li><li>Reviewing medicine you take for an ongoing condition</li><li>Coughs, colds and other mild illness</li><li>Advice on whether you need to be seen in person</li></ul>
<h2>When to come in instead</h2><p>Some problems need hands, not a screen: wounds, severe pain, lumps, breathing trouble, a very sick child, or anything that needs a test. If the doctor can't safely help you online, they'll ask you to come in.</p>
<h2>How to arrange one</h2><p>WhatsApp us on {WHATSAPP} and we'll set it up. Have your medical aid details and a list of your medicines ready, and find a private spot with good signal.</p>
<div class="btns"><a class="btn" href="{WA}">WhatsApp us</a></div>""".replace("{WHATSAPP}", WHATSAPP.replace(" ", "&nbsp;")).replace("{WA}", WA) + EMERGENCY,
     [("Can I get a prescription in a virtual consultation?", "If the doctor decides it's safe and suitable. Some medicines need you to be examined first."),
      ("Is it private?", "Yes. It's as confidential as a visit to the practice.")]),
]

FAQS = [
    ("Do I need an appointment?", "No. Any patient can walk in, seven days a week, including public holidays."),
    ("Do you accept my medical aid?", "Yes. We accept all medical aids and claim directly from yours."),
    ("What does no co-payment mean?", "We charge medical aid rates and don't ask you to pay anything on top. If your medical aid savings have run out, you pay the medical aid rate yourself."),
    ("Do you charge more on weekends?", "No. The fees are the same on weekends and public holidays as they are during the week."),
    ("I don't have medical aid. Can I still come?", f"Yes, every patient is welcome. Call {PHONE} to ask about fees."),
    ("Can I see a doctor online?", f"Yes. We do virtual consultations. WhatsApp {WHATSAPP} to arrange one."),
    ("Where are you?", f"In {CENTRE}, {STREET}, {SUBURB}, in the east of {CITY}."),
]


def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs) + "</div>"


def icon(name):
    svg = (OUT / f"assets/icons/{name}.svg").read_text(encoding="utf-8")
    return re.sub(r"<title>.*?</title>", "", svg).replace("#0B4D3B", "currentColor").replace('role="img"', 'aria-hidden="true"')


def hours_table():
    return '<table class="hours">' + "".join(f'<tr><th scope="row">{d}</th><td>{h}</td></tr>' for d, h in HOURS) + "</table>"


def soon():
    if not PREOPEN:
        return ""
    return '<p class="soon" data-preopen>Opening soon: 1 February 2027 <span data-days></span></p>'


def clinic_ld():
    week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    spec = [(week, "17:30"), (["Saturday"], "15:00"), (["Sunday", "PublicHolidays"], "13:00")]
    return {
        "@type": "MedicalClinic", "@id": URL + "#clinic", "name": "DoctorsExpress", "url": URL, "telephone": TEL,
        "description": f"Walk-in GP practice at {CENTRE}, {CITY} East. No appointment needed, open seven days a week.",
        "logo": URL + "assets/apple-touch-icon.png", "image": URL + "assets/social-share.png",
        "medicalSpecialty": "https://schema.org/PrimaryCare", "isAcceptingNewPatients": True, "hasMap": MAPS,
        "address": {"@type": "PostalAddress", "streetAddress": f"{CENTRE}, {STREET}", "addressLocality": f"{SUBURB}, {CITY}",
                    "addressRegion": "Gauteng", "addressCountry": "ZA"},
        "areaServed": ["Pretoria East", "Die Wilgers", "The Willows", "Equestria", "Silver Lakes", "Lynnwood"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": [f"https://schema.org/{d}" for d in days],
             "opens": "09:00", "closes": c, "validFrom": OPENING.isoformat()} for days, c in spec],
        "availableService": [{"@type": "MedicalProcedure" if s[0] == "minor-procedures" else "MedicalTherapy" if s[0] == "gp-consultations" else "MedicalTest" if "test" in s[0] else "MedicalProcedure",
                              "name": s[2], "url": f"{URL}{s[0]}/"} for s in SERVICES],
    }


PAGES = []


def page(slug, title, desc, hero, main, faqs=(), crumb=None, index=True):
    """Write one page. slug '' is home; '404.html' is the error page."""
    home, err = slug == "", slug == "404.html"
    r = "/" if err else "" if home else "../"
    hr = r or "./"
    canon = URL if home else f"{URL}{slug}/"
    graph = [clinic_ld()]
    if home:
        graph.append({"@type": "WebSite", "name": "DoctorsExpress", "url": URL})
    if crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": URL},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": canon}]})
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    nav = [(f"{hr}#services", "Services", False), (f"{r}medical-aid-fees/", "Medical aid and fees", slug == "medical-aid-fees"),
           (f"{r}contact/", "Contact", slug == "contact")]
    nav_html = "".join(f'<a href="{h}"{" aria-current=page" if c else ""}>{t}</a>' for h, t, c in nav)
    title = f"{title} | DoctorsExpress"
    svc = "".join(f'<a href="{r}{s[0]}/">{s[2]}</a>' for s in SERVICES)
    robots = "" if index else '<meta name="robots" content="noindex">'
    canon_tag = "" if err else f'<link rel="canonical" href="{canon}">'
    html = f"""<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(desc)}">
{canon_tag}{robots}
<meta name="theme-color" content="#0B4D3B">
<meta property="og:type" content="website"><meta property="og:site_name" content="DoctorsExpress"><meta property="og:locale" content="en_ZA">
<meta property="og:title" content="{title}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{URL}assets/social-share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="DoctorsExpress walk-in practice. See a doctor today, no appointment needed.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.ico" sizes="32x32"><link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="preload" href="{r}assets/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="hero{" home" if home else ""}"><div class="wrap">
<header><a class="logo" href="{hr}"><img src="{r}assets/logo-reversed.svg" width="1180" height="235" alt="DoctorsExpress walk-in practice, home"></a>
<nav aria-label="Main">{nav_html}</nav><a class="btn light" href="tel:{TEL}">{PHONE}</a>
<button class="burger" popovertarget="menu" aria-label="Open menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
<div class="drawer" id="menu" popover><div class="drawer-top"><img src="{r}assets/logo-primary.svg" width="1180" height="235" alt="DoctorsExpress walk-in practice" loading="lazy"><button class="burger" popovertarget="menu" popovertargetaction="hide" aria-label="Close menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg></button></div>
<nav aria-label="Mobile">{nav_html}</nav><div class="btns"><a class="btn" href="tel:{TEL}">Call {PHONE}</a><a href="{MAPS}">Get directions</a></div></div></header>
{hero}
</div></div>
<main id="main">
{main}
</main>
<footer><div class="wrap"><div class="foot">
<div><img src="{r}assets/logo-reversed.svg" width="230" height="46" alt="DoctorsExpress" loading="lazy"><p style="margin-top:1rem">No appointment. No shortcuts.</p></div>
<div><h2>Visit us</h2><p>{CENTRE}<br>{STREET}<br>{SUBURB}, {CITY}</p><p><a href="{MAPS}">Get directions</a><br><a href="tel:{TEL}">{PHONE}</a></p></div>
<nav aria-label="Services"><h2>Services</h2>{svc}</nav>
<div><h2>Hours</h2>{hours_table()}</div>
</div><p class="fine">In an emergency call 10177 or 112. <a href="{r}privacy/">Privacy</a></p></div></footer>
<script src="{r}assets/site.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "1022096a74704cafb6ad338088578802"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    f = OUT / (slug if err else f"{slug}/index.html".lstrip("/"))
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8", newline="\n")
    if index:
        PAGES.append(canon)


def sub_hero(crumb, h1, lead):
    return f'<div class="sub">{soon()}<nav class="crumb" aria-label="Breadcrumb"><a href="../">Home</a> / {crumb}</nav><h1>{h1}</h1><p class="lead">{lead}</p></div>'


ASIDE = f"""<aside class="aside"><h2 style="font-size:1.5rem">Just walk in</h2><p>{CENTRE}, {STREET}, {SUBURB}, {CITY}</p>{hours_table()}
<p>All medical aids. No co-payments. Same fees every day.</p><div class="btns">{CALL}<a href="{MAPS}">Get directions</a></div></aside>"""

# ---- Home ----
# data-day holds JS weekday numbers (h = public holiday) so site.js can highlight today
week = "".join(f'<div data-day="{k}"><dt>{d}</dt><dd>{h}</dd></div>' for (d, h), k in zip(HOURS, ("1 2 3 4 5", "6", "0", "h")))
hero = f"""<div class="hero-copy"><h1>See a doctor today. <span>No appointment needed.</span></h1>
<p class="lead"><strong>DoctorsExpress</strong> is a walk-in GP practice at Willows Crossing<span class="wide"> Shopping Centre</span> in {CITY} East.<span class="wide"> Every patient is welcome for GP care, minor injuries, vaccinations, sick notes and more, seven days a week.</span></p>
{soon()}<p class="soon" data-status data-open-only hidden></p>
<div class="btns"><a class="btn light" href="{MAPS}">Get directions</a><a href="contact/">Send us a message</a></div></div>
<img class="hero-photo" src="assets/family-hug-1386.webp" srcset="assets/family-hug-760.webp 760w, assets/family-hug-1386.webp 1386w" sizes="(max-width: 60rem) 100vw, 56vw" width="1386" height="1450" fetchpriority="high" alt="A mother smiling down at her daughter, who hugs her with her eyes closed">
<svg class="wave" viewBox="0 0 1440 320" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="w1" x2="0" y2="1"><stop stop-color="#D7F0E7"/><stop offset="1" stop-color="#fff"/></linearGradient><linearGradient id="w2" x2="0" y2="1"><stop stop-color="#33A976"/><stop offset=".45" stop-color="#70C097"/><stop offset="1" stop-color="#fff"/></linearGradient></defs><path d="M0 256C440 256 810 14 1440 0V320H0Z" fill="url(#w1)"/><path d="M0 320C610 291 970 92 1440 50V320Z" fill="url(#w2)"/></svg>"""
tiles = "".join(f'<a class="tile" href="{s[0]}/">{icon(s[1])}<h3>{s[2]}</h3><p>{s[3]}</p></a>' for s in SERVICES)
main = f"""<section class="wrap" id="services" style="margin-top:1rem"><h2>What we can help with</h2><div class="tiles">{tiles}</div></section>
<section class="promise"><div class="wrap"><h2><span>No appointment.</span><span>No co-payment.</span><span>No shortcuts.</span></h2>
<div class="cols"><div><h3>Come as you are</h3><p>Any patient, any day. Walk in during opening hours and we'll see you.</p></div>
<div><h3>All medical aids accepted</h3><p>We charge medical aid rates, with nothing added on top, and claim directly. The fees stay the same on weekends and public holidays.</p></div>
<div><h3>Proper care, every time</h3><p>Not booking doesn't mean being rushed. A doctor listens, examines you and explains what comes next.</p></div></div></div></section>
<section class="wrap split"><div><h2>How a visit works</h2><img class="photo" src="assets/family-laugh.webp" width="1000" height="770" loading="lazy" alt="A mother and her young daughter laughing together"></div><ol class="steps">
<li><div><h3>Walk in</h3><p>Come to {CENTRE}. Bring your medical aid card if you have one.</p></div></li>
<li><div><h3>See a doctor</h3><p>Tell the doctor what's wrong. Many tests and small procedures can be done at the practice.</p></div></li>
<li><div><h3>Leave the claim to us</h3><p>We send it straight to your medical aid, with no co-payment for you.</p></div></li></ol></section>
<section class="wrap split find" id="find-us"><div><h2>Find us at Willows Crossing</h2><p class="lead">{STREET}, {SUBURB}, {CITY}. Close to The Willows, Equestria, Lynnwood and Silver Lakes.</p>
<div class="btns"><a class="btn" href="{MAPS}">Get directions</a><a href="tel:{TEL}">Call {PHONE}</a></div></div>
<div class="week"><h3 data-status>Open 7 days a week</h3><dl>{week}</dl></div></section>
<section class="wrap split"><div><h2>Questions people ask</h2></div>{faq_html(FAQS)}</section>"""
page("", "Walk-In Doctor Pretoria East, Open 7 Days",
     "Walk-in GP at Willows Crossing, Pretoria East. No appointment, open 7 days a week. All medical aids accepted, no co-payments. Opening 1 February 2027."
     if PREOPEN else "Walk-in GP at Willows Crossing, Pretoria East. No appointment, open 7 days a week. All medical aids accepted, no co-payments, same fees on weekends.",
     hero, main, FAQS)

# ---- Services ----
for slug, _, name, _, title, desc, h1, lead, body, faqs in SERVICES:
    others = "".join(f'<li><a href="../{s[0]}/">{s[2]}</a></li>' for s in SERVICES if s[0] != slug)
    page(slug, title, desc, sub_hero(name, h1, lead),
         f'<section class="wrap page"><div class="prose">{body}<h2>Common questions</h2>{faq_html(faqs)}<h2>Other services</h2><ul>{others}</ul></div>{ASIDE}</section>',
         faqs, name)

# ---- Medical aid and fees ----
fee_faqs = FAQS[1:5]
page("medical-aid-fees", "All Medical Aids, No Co-Payments, Pretoria East",
     "DoctorsExpress at Willows Crossing, Pretoria East accepts all medical aids with no co-payments. We claim directly. Same fees on weekends and public holidays.",
     sub_hero("Medical aid and fees", "All medical aids. No co-payments.", "Show your card and see the doctor. We handle the claim."),
     f"""<section class="wrap page"><div class="prose"><h2>If you have medical aid</h2><p>We accept all medical aids and claim from yours directly, so you don't pay first and wait for a refund. </p>
<h2>What no co-payment means</h2><p>We charge medical aid rates. When your medical aid pays, we don't ask you for anything on top.</p><p>If your savings have run out, you pay the medical aid rate yourself.</p>
<h2>The same fees every day</h2><p>Illness doesn't check the calendar. You pay the same fees on Saturdays, Sundays and public holidays as you do on a Tuesday morning.</p>
<h2>If you're paying yourself</h2><p>You're just as welcome. <a href="tel:{TEL}">Call {PHONE}</a> and we'll tell you the fee before you come.</p>
<h2>Common questions</h2>{faq_html(fee_faqs)}</div>{ASIDE}</section>""", fee_faqs, "Medical aid and fees")

# ---- Contact ----
form = f"""<form id="contact-form" data-phone="{PHONE}" action="https://formsubmit.co/{EMAIL_TO}" method="post">
<h2 style="margin:0">Send us a message</h2><p class="hint">For anything urgent, please call or walk in. Leave out private medical details.</p>
<input type="hidden" name="_subject" value="New message from doctorsexpress.co.za"><input type="hidden" name="_template" value="table">
<div class="trap" aria-hidden="true"><label>Leave empty <input name="_honey" tabindex="-1" autocomplete="off"></label></div>
<label>Your name <input name="name" autocomplete="name" maxlength="100" required></label>
<label>Email <input type="email" name="email" autocomplete="email" maxlength="150" required></label>
<label>Phone number <input type="tel" name="phone" autocomplete="tel" maxlength="20" pattern="[0-9+\\(\\)\\- ]{{9,20}}" title="Enter a phone number with at least 9 digits" required></label>
<label>How should we reply? <select name="preferred_contact"><option>Phone call</option><option>Email</option><option>WhatsApp</option></select></label>
<label>Message <textarea name="message" maxlength="3000" required></textarea></label>
<label class="check"><input type="checkbox" name="consent" value="Yes" required><span>DoctorsExpress may use these details to reply to me, as explained in the <a href="../privacy/">privacy notice</a>.</span></label>
<button class="btn">Send message</button><p role="status"></p></form>"""
page("contact", "Contact Us, Willows Crossing, Pretoria East",
     f"Call {PHONE}, send a message or walk in to DoctorsExpress at Willows Crossing Shopping Centre, Die Wilgers, Pretoria East. Open 7 days a week.",
     sub_hero("Contact", "Get in touch", "To see a doctor, just walk in. For everything else, call or send a message."),
     f'<section class="wrap page"><div class="prose">{form}</div>{ASIDE}</section>', crumb="Contact")

# ---- Privacy ----
page("privacy", "Privacy Notice", "How DoctorsExpress uses the details you send through this website.",
     sub_hero("Privacy", "Privacy notice", "What happens to the details you send us through this website."),
     f"""<section class="wrap page"><div class="prose"><h2>What we collect</h2><p>When you use the contact form we receive your name, email address, phone number and message. We use them only to reply to you.</p>
<h2>How it reaches us</h2><p>The form is delivered to our email inbox by FormSubmit, a service that may process your message outside South Africa. Please don't include private medical details.</p>
<h2>Cookies and visitor statistics</h2><p>This website sets no cookies and has no advertising. We use Cloudflare Web Analytics to count visits and see which pages are read. It records details such as the page, the site you came from, your country, and your browser and device type. It doesn't use cookies or follow you to other websites. Cloudflare may process this information outside South Africa.</p><p>The website is hosted on GitHub Pages, which may log visitors' IP addresses for security.</p>
<h2>Your rights</h2><p>Under the Protection of Personal Information Act (POPIA) you can ask to see, correct or delete your details. <a href="tel:{TEL}">Call {PHONE}</a> or use the <a href="../contact/">contact form</a>. You can also complain to the Information Regulator.</p></div>{ASIDE}</section>""",
     crumb="Privacy", index=False)

page("404.html", "Page not found", "This page does not exist.",
     '<div class="sub"><h1>This page doesn\'t exist</h1><p class="lead">The link may be old or mistyped.</p><div class="btns"><a class="btn light" href="/">Go to the home page</a></div></div>', "", index=False)

(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"<url><loc>{u}</loc></url>\n" for u in PAGES) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n")
(OUT / "CNAME").write_text(DOMAIN + "\n")
(OUT / ".nojekyll").touch()
print(f"Built {len(PAGES)} indexable pages into {OUT}")
