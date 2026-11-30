"""Car rental page for rhodestravelers.com (MY WAY Rent a Car, booking on WhatsApp). Used by build_rhodes.py."""
import html, json, os
from urllib.parse import quote
import rhodes_articles as RA

WA_NUMBER = "306996846590"
WA_DISPLAY = "+30 699 684 6590"
MAPS = "https://www.google.com/maps/search/?api=1&query=" + quote("MY WAY Rent a Car, 13th km Rhodes-Kamirou, Kremasti, Rhodes")
esc = lambda s: html.escape(str(s), quote=True)
WA_SVG = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>')
M = "../media/rental/"


def wa_link(text):
    return "https://wa.me/%s?text=%s" % (WA_NUMBER, quote(text))


CAR_CSS = """
  .btn-wa { background: #157A3D; color: #fff; }
  .btn-wa:hover { background: #11632F; }
  .btn-light { background: rgba(255,255,255,.14); color: #fff; box-shadow: inset 0 0 0 1.5px rgba(255,255,255,.6); }
  .cr-top { background: var(--aegean); color: #fff; padding: 40px 0; }
  .cr-hero { display: grid; grid-template-columns: 1fr 1.05fr; gap: 40px; align-items: center; }
  .cr-top .kick { color: #9fd0ff; font-weight: 700; font-size: 15px; margin: 0 0 6px; }
  .cr-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(36px, 5.4vw, 64px); line-height: 1.02; margin: 0 0 12px; }
  .cr-top .sub { font-size: 18px; color: rgba(255,255,255,.9); max-width: 52ch; margin: 0 0 20px; }
  .cr-cta { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
  .cr-meta { display: flex; flex-wrap: wrap; gap: 18px; margin-top: 18px; font-size: 15px; color: rgba(255,255,255,.85); }
  .cr-meta b { color: #fff; font-size: 18px; }
  .stars { color: #FFC83D; letter-spacing: 1px; }
  .vid { position: relative; border-radius: 20px; overflow: hidden; background: #0a3470; }
  .vid video { display: block; width: 100%; height: 100%; object-fit: cover; }
  .vid-ctl { position: absolute; inset-inline-end: 10px; bottom: 10px; width: 40px; height: 40px; border-radius: 50%; border: 0; background: rgba(6,27,57,.82); color: #fff; cursor: pointer; font-size: 14px; }
  .vid figcaption, .ph figcaption { position: absolute; inset-inline-start: 10px; top: 10px; background: rgba(6,27,57,.82); color: #fff; font-size: 13px; font-weight: 700; padding: 5px 10px; border-radius: 9px; }
  .cr-hero .vid { aspect-ratio: 16 / 9; box-shadow: 0 20px 50px rgba(0,0,0,.35); }
  .cr-perks { list-style: none; padding: 0; margin: 26px 0 0; display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 10px; }
  .cr-perks li { background: rgba(255,255,255,.1); border-radius: 14px; padding: 12px 14px; font-size: 15px; }
  .cr-perks b { display: block; color: #fff; }
  .cr-sec { padding-top: 56px; }
  .cr-sec h2 { font-family: var(--display); font-weight: 400; font-size: clamp(30px, 4vw, 44px); margin: 0 0 6px; }
  .cr-sec .lead { color: var(--muted); margin: 0 0 18px; max-width: 62ch; }
  /* quote form */
  .qf { display: grid; grid-template-columns: .8fr 1.2fr; gap: 28px; background: var(--aegean); color: #dbe7f7; border-radius: 24px; padding: 30px; }
  .qf h2 { color: #fff; }
  .qf ul { list-style: none; padding: 0; margin: 16px 0 0; display: grid; gap: 8px; }
  .qf ul li::before { content: "✓"; color: #9fd0ff; font-weight: 800; margin-inline-end: 8px; }
  .qf form { background: var(--surface); color: var(--ink); border-radius: 18px; padding: 20px; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  .qf label { display: grid; gap: 5px; font-size: 14px; font-weight: 600; }
  .qf input, .qf select, .qf textarea { font: 500 15px var(--text); color: var(--ink); background: var(--bg); border: 1.5px solid var(--line); border-radius: 10px; padding: 9px 11px; width: 100%; }
  .qf textarea { min-height: 60px; resize: vertical; }
  .qf .full { grid-column: 1 / -1; }
  .qf .fnote { grid-column: 1 / -1; font-size: 13px; color: var(--muted); margin: 0; }
  .qf .err { grid-column: 1 / -1; color: #B42318; font-size: 14px; font-weight: 600; margin: 0; }
  /* car picker (coverflow, as on rhodesrentalcar.com) */
  .cr-filters { display: flex; flex-wrap: wrap; gap: 10px 22px; margin-bottom: 14px; align-items: center; }
  .cr-filters .grp { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
  .cr-filters .lbl { font-weight: 800; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
  .cr-filters .chips { display: flex; gap: 4px; flex-wrap: wrap; padding: 4px; border: 1px solid var(--line); border-radius: 14px; background: var(--surface); }
  .cr-filters .chips button { border: 0; background: none; padding: 8px 14px; border-radius: 10px; font: 700 14px var(--text); color: var(--ink); cursor: pointer; }
  .cr-filters .chips button[aria-pressed="true"] { background: var(--aegean); color: #fff; }
  .show { border: 1px solid var(--line); border-radius: 28px; padding: 16px 22px 18px; background: radial-gradient(120% 90% at 50% 25%, #fff 0%, #f3f7fd 45%, #e3ecf7 100%); box-shadow: 0 18px 50px rgba(7,35,75,.08); position: relative; color: #0b2347; }
  .show[hidden] { display: none; }
  .stage { position: relative; height: clamp(230px, 23vw, 310px); perspective: 1400px; overflow: hidden; touch-action: pan-y; cursor: grab; }
  .stage.drag { cursor: grabbing; }
  .stage::before { content: ""; position: absolute; left: 30%; right: 30%; bottom: 7%; height: 18%; border-radius: 50%; background: radial-gradient(closest-side, rgba(6,27,57,.22), rgba(6,27,57,.06) 60%, transparent); }
  .stage::after { content: ""; position: absolute; left: 22%; right: 22%; bottom: 2%; height: 28%; border-radius: 50%; border: 2px solid rgba(8,102,214,.10); background: radial-gradient(closest-side, rgba(255,255,255,.9), rgba(255,255,255,0)); }
  .cf-item { position: absolute; left: 50%; top: 50%; width: min(34%, 400px); transform: translate(-50%,-50%); display: flex; flex-direction: column-reverse; align-items: center; gap: 4px; transition: transform .55s cubic-bezier(.2,.75,.2,1), opacity .45s, filter .45s; user-select: none; z-index: 1; }
  .cf-item.side { cursor: pointer; }
  .stage.drag .cf-item { transition: none; }
  .cf-item img { width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: contain; object-position: center bottom; filter: drop-shadow(0 14px 14px rgba(6,27,57,.16)); pointer-events: none; -webkit-user-drag: none; }
  .cf-name { position: relative; z-index: 2; background: rgba(6,27,57,.88); color: #fff; font-weight: 800; font-size: 13px; padding: 5px 12px; border-radius: 999px; white-space: nowrap; box-shadow: 0 6px 16px rgba(6,27,57,.18); }
  .st-nav { position: absolute; top: 50%; transform: translateY(-50%); z-index: 20; width: 46px; height: 46px; border-radius: 50%; border: 1px solid #dce7f3; background: #fff; color: #061b39; display: grid; place-items: center; cursor: pointer; box-shadow: 0 10px 30px rgba(7,35,75,.15); font-size: 24px; line-height: 1; }
  .st-nav.prev { inset-inline-start: 0; } .st-nav.next { inset-inline-end: 0; }
  .st-count { position: absolute; top: 8px; inset-inline-end: 10px; z-index: 21; font-size: 13px; font-weight: 800; color: #5d6d85; background: #fff; border: 1px solid #dce7f3; border-radius: 999px; padding: 3px 10px; }
  .st-info { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; padding-top: 8px; border-top: 1px solid #dce7f3; }
  .st-info .si-a { flex: 0 1 auto; min-width: 0; }
  .st-info .brand { font-size: 12px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; color: #0866d6; margin: 0; }
  .st-info h3 { font-size: clamp(24px, 2.2vw, 32px); margin: 0 0 2px; color: #061b39; white-space: nowrap; }
  .st-cat { display: flex; gap: 8px; align-items: center; color: #5d6d85; font-size: 14px; margin: 0; white-space: nowrap; }
  .pill { background: #e6f1ff; color: #0459b8; font-weight: 800; font-size: 11px; letter-spacing: .08em; text-transform: uppercase; padding: 4px 8px; border-radius: 7px; }
  .st-info .price { margin: 0 0 0 6px; padding-inline-start: 10px; border-inline-start: 1px solid #dce7f3; font-size: 14px; font-weight: 700; color: #0459b8; }
  .st-specs { list-style: none; display: flex; flex: 1 1 auto; gap: 8px; justify-content: center; flex-wrap: wrap; margin: 0; padding: 0; }
  .st-specs li { display: flex; gap: 8px; align-items: center; background: #fff; border: 1px solid #dce7f3; border-radius: 12px; padding: 8px 11px; font-size: 14px; font-weight: 700; color: #061b39; }
  .st-specs svg { width: 18px; height: 18px; flex-shrink: 0; color: #0866d6; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
  .si-c { flex: 0 0 auto; display: flex; gap: 8px; }
  .si-c .btn { padding: 11px 16px; font-size: 15px; white-space: nowrap; }
  .btn-blue { background: linear-gradient(180deg, #0866d6, #0459b8); color: #fff; }
  .thumbs { display: grid; grid-auto-flow: column; grid-auto-columns: 132px; gap: 10px; overflow-x: auto; padding: 14px 2px 6px; scrollbar-width: thin; }
  .thumb { display: flex; flex-direction: column; align-items: center; gap: 2px; background: #fff; border: 2px solid #dce7f3; border-radius: 16px; padding: 8px 8px 10px; cursor: pointer; font: inherit; color: #061b39; text-align: center; }
  .thumb[hidden] { display: none; }
  .thumb img { width: 100%; aspect-ratio: 3 / 2; object-fit: contain; }
  .thumb span { font-weight: 800; font-size: 13px; line-height: 1.2; }
  .thumb small { font-size: 12px; color: #5d6d85; font-weight: 600; }
  .thumb:hover { border-color: #b9c9de; }
  .thumb[aria-pressed="true"] { border-color: #0866d6; box-shadow: 0 0 0 3px rgba(8,102,214,.18); background: #f3f8ff; }
  .note { font-size: 13px; color: var(--muted); margin: 10px 0 0; }
  /* banner + gallery */
  .banner img { width: 100%; height: auto; border-radius: 22px; }
  .gal { display: grid; grid-template-columns: repeat(10, 1fr); gap: 12px; }
  .gal .vid { grid-column: span 5; aspect-ratio: 16 / 9; }
  .gal .ph { position: relative; grid-column: span 2; margin: 0; border-radius: 16px; overflow: hidden; aspect-ratio: 3 / 4; background: var(--sea-tint); }
  .gal .ph img { width: 100%; height: 100%; object-fit: cover; }
  /* airport */
  .air { display: grid; grid-template-columns: 1.3fr .6fr .6fr; gap: 22px; align-items: start; }
  .steps { display: grid; gap: 12px; }
  .step { background: var(--surface); border-radius: 16px; padding: 16px 18px; box-shadow: inset 0 0 0 1px var(--line); display: grid; grid-template-columns: 40px 1fr; gap: 12px; }
  .step .n { width: 36px; height: 36px; border-radius: 10px; background: var(--sea); color: #fff; display: grid; place-items: center; font-weight: 800; }
  .step b { display: block; font-size: 17px; }
  .step p { margin: 2px 0 0; color: var(--muted); font-size: 15px; }
  .delay { background: var(--aegean); color: #dbe7f7; border-radius: 16px; padding: 14px 18px; }
  .delay b { color: #fff; }
  .air .vid { aspect-ratio: 9 / 16; }
  .air .howto img { width: 100%; height: auto; border-radius: 16px; }
  .air .howto small, .air .vidwrap small { display: block; text-align: center; color: var(--muted); font-size: 13px; margin-top: 6px; }
  /* reviews */
  .score { display: inline-flex; align-items: center; gap: 14px; background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 16px; padding: 12px 18px; margin-bottom: 16px; }
  .score .big { font-size: 34px; font-weight: 800; }
  .revs { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
  .rev { background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 16px; padding: 18px; margin: 0; display: flex; flex-direction: column; gap: 10px; }
  .rev blockquote { margin: 0; font-size: 15px; flex: 1; }
  .rev figcaption { font-size: 14px; font-weight: 700; }
  .rev figcaption span { display: block; font-weight: 500; color: var(--muted); font-size: 13px; }
  /* office + final */
  .office { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
  .office .card { background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 18px; padding: 22px; }
  .office h3 { margin: 0 0 6px; font-size: 20px; }
  .office p { margin: 0 0 12px; color: var(--muted); }
  .final { background: var(--aegean); color: #dbe7f7; text-align: center; border-radius: 24px; padding: 48px 20px; }
  .final h2 { color: #fff; } .final p { color: #dbe7f7; }
  .final .cr-cta { justify-content: center; margin-top: 18px; }
  .final a.tel { color: #fff; font-weight: 700; }
  .wa-fab { position: fixed; z-index: 59; right: 16px; bottom: 24px; width: 58px; height: 58px; border-radius: 50%; background: #157A3D; color: #fff; display: grid; place-items: center; box-shadow: 0 8px 24px rgba(0,0,0,.35); }
  .wa-fab svg { width: 30px; height: 30px; }
  @media (max-width: 900px) {
    .cr-hero, .qf, .air, .office { grid-template-columns: 1fr; }
    .revs { grid-template-columns: 1fr; }
    .gal { grid-template-columns: repeat(2, 1fr); }
    .gal .vid { grid-column: span 2; }
    .gal .ph { grid-column: span 1; }
    .air .vid { max-width: 320px; margin: 0 auto; }
    .air .howto { max-width: 360px; margin: 0 auto; }
  }
  @media (max-width: 760px) {
    .cr-perks { grid-template-columns: 1fr 1fr; }
    .qf { padding: 18px 14px; } .qf form { grid-template-columns: 1fr; padding: 16px; }
    .cf-item { width: 62%; } .stage { height: 210px; } .st-nav { width: 40px; height: 40px; }
    .st-info { display: grid; grid-template-columns: 1fr; } .st-cat { flex-wrap: wrap; white-space: normal; } .st-info .price { flex-basis: 100%; margin: 2px 0 0; padding: 0; border: 0; } .st-specs { justify-content: flex-start; } .st-specs li { font-size: 13px; padding: 7px 9px; }
    .si-c { display: grid; grid-template-columns: 1fr 1fr; } .si-c .btn { justify-content: center; } .thumbs { grid-auto-columns: 112px; } .wa-fab { bottom: 84px; }
  }
  /* desktop: each part fits one screen */
  @media (min-width: 1000px) and (min-height: 640px) {
    html { scroll-snap-type: y proximity; }
    .cr-top { min-height: calc(100vh - 56px); display: flex; align-items: center; padding: 28px 0; scroll-snap-align: start; }
    .cr-top .wrap { width: 100%; }
    .cr-hero .vid { max-height: calc(100vh - 330px); }
    .cr-sec.fit { min-height: calc(100vh - 56px); display: flex; flex-direction: column; justify-content: center; padding-top: 18px; padding-bottom: 18px; scroll-margin-top: 56px; scroll-snap-align: start; }
    #cars.fit h2 { font-size: clamp(26px, 3vw, 36px); }
    #cars .lead { margin-bottom: 10px; } #cars .cr-filters { margin-bottom: 10px; }
    #cars .show { padding: 8px 18px 10px; }
    #cars .stage { height: clamp(180px, calc(100vh - 470px), 330px); }
    #cars .cf-item { width: min(34%, 400px, calc((100vh - 470px) * 1.4)); }
    #cars .thumbs { grid-auto-columns: 100px; gap: 8px; padding-top: 8px; } #cars .thumb { padding: 4px 5px 6px; border-radius: 13px; }
    #cars .thumb img { height: 46px; aspect-ratio: auto; } #cars .thumb span { font-size: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 100%; } #cars .thumb small { display: none; }
    #cars .st-info { flex-wrap: nowrap; } #cars .st-info h3 { font-size: 26px; } #cars .st-info .price { margin: 0; } #cars .note { margin-top: 4px; font-size: 12px; }
    .gal .ph { max-height: calc((100vh - 56px - 160px) / 2); aspect-ratio: auto; }
    .gal .vid { max-height: calc((100vh - 56px - 160px) / 2); }
    .gal .ph img { height: 100%; }
    .air .vid, .air .howto img { max-height: calc(100vh - 230px); width: auto; max-width: 100%; margin: 0 auto; display: block; }
    .air .vid video { height: 100%; width: auto; }
    .banner img { max-height: calc(100vh - 140px); object-fit: cover; }
  }
  @media (min-width: 1000px) and (max-height: 820px) {
    #cars .lead, .cr-sec.fit .lead { display: none; }
    .rev blockquote { font-size: 14px; }
  }
"""

FAQ = [
    ("Do I need to leave a deposit?", "It depends on the car. Many cars can be rented with no deposit, while some models need one. Your written quote tells you clearly before you book."),
    ("What about insurance?", "The team explains the insurance options and what each one covers on WhatsApp before you book. The rental agreement then lists the coverage and any excess, so there are no surprises at the counter."),
    ("Are kilometres limited?", "No. Kilometres are unlimited, so you can drive from Lindos to Prasonisi and back without counting."),
    ("How does pickup at Rhodes Airport work?", "The driver messages you on WhatsApp when you land and meets you in the airport parking area. A 3-minute ride takes you to the office next to the airport, where you sign the agreement and get your car. If your flight is delayed, they simply wait for you."),
    ("Can the car be delivered to my hotel?", "Yes. Delivery and return at the airport or at your hotel anywhere in the Rhodes area is free. Mention the hotel name in your request."),
    ("Do you have child seats and automatic cars?", "Yes. Baby seats and boosters are available at no extra charge; mention the children's ages in your request. Most of the fleet is automatic."),
    ("When do I pay?", "You pay in Rhodes, when you collect the car. Your booking is confirmed in writing on WhatsApp first."),
    ("How do I book?", "Fill in the quote form or choose a car and tap WhatsApp. The local team replies personally with availability and a price, and confirms everything in writing."),
]

REVIEWS = [
    ("We booked a car a week before our vacation. Yanis was super nice. They picked us up from the airport at the exact time we scheduled and drove us to their nearby office.", "Din Shalom", "Google review"),
    ("No deposit, no extra charge for baby seats and boosters, unlimited kilometres and full insurance. Amazing service — just book & go!", "Google reviewer", "Google review"),
    ("VIP service. Always available, helpful with every question and a fair price. It was truly beyond what I expected. Highly recommended!", "Lior Zarzitski", "Local Guide · Google review · Translated from Hebrew"),
    ("This is already the third time we've rented a car through My Way, and we've never been disappointed. Their prices are very reasonable, but what truly stands out is the personal service.", "Google reviewer", "Google review"),
    ("Excellent service! The rental process was fast, efficient and transparent, with no unnecessary surprises. The car was clean, well maintained and very comfortable.", "Eli Korila", "Google review · Translated from Hebrew"),
    ("Everything was great — they were willing to bring the car to where I needed it. The procedure took minutes and the cars are clean and well maintained.", "Google reviewer", "Google review"),
]

LOCATIONS = ["Rhodes Airport (RHO)", "My hotel", "Rhodes port", "MY WAY office (airport, Kremasti)"]


def video(src, poster, caption, label, cls="vid"):
    cap = '<figcaption>%s</figcaption>' % esc(caption) if caption else ""
    return ('<figure class="%s"><video muted loop playsinline preload="none" poster="%s" data-src="%s" aria-label="%s"></video>%s'
            '<button type="button" class="vid-ctl" aria-label="Pause video">❚❚</button></figure>') % (cls, M + poster, M + src, esc(label), cap)


def build_cars(css, site, site_dir, templates_dir):
    cars = json.load(open(os.path.join(templates_dir, "cars.json"), encoding="utf-8"))
    for c in cars:
        c["wa"] = wa_link("Hi MY WAY! I found you on Rhodes Travellers. I'm interested in the %s (%s). My dates are: " % (c["name"], c["gear"]))
    general = wa_link("Hi MY WAY! I found you on Rhodes Travellers. I'd like a quote for a rental car in Rhodes. My dates are: ")
    first = cars[0]
    thumbs = "".join(
        '<button type="button" class="thumb" aria-pressed="%s" tabindex="%d"><img src="../img/cars/%s" alt="" loading="lazy" width="132" height="88"><span>%s</span><small>%s</small></button>'
        % ("true" if i == 0 else "false", 0 if i == 0 else -1, esc(c["img"]), esc(c["name"]), esc(c["gear"])) for i, c in enumerate(cars))
    cf_items = "".join('<div class="cf-item"%s><span class="cf-name" aria-hidden="true">%s</span><img %s="../img/cars/%s" alt="%s" width="720" height="454" draggable="false"></div>'
                       % ("" if i == 0 else ' aria-hidden="true"', esc(c["name"]), "src" if i < 4 or i > len(cars) - 4 else "data-src", esc(c["img"]),
                          esc(c["name"] + " rental car in Rhodes") if i == 0 else "") for i, c in enumerate(cars))
    specs = "".join("<li>%s</li>" % esc(s) for s in first["specs"])
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    revs = "".join('<figure class="rev"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><blockquote>“%s”</blockquote><figcaption>%s<span>%s</span></figcaption></figure>'
                   % (esc(t), esc(n), esc(s)) for t, n, s in REVIEWS)
    locs = "".join("<option>%s</option>" % esc(l) for l in LOCATIONS)
    car_opts = '<option value="">Any suitable car</option>' + "".join("<option>%s</option>" % esc(c["name"]) for c in cars)
    data = json.dumps([{k: c[k] for k in ("img", "name", "brand", "model", "gear", "tags", "cat", "specs", "wa")} for c in cars], ensure_ascii=False).replace("</", "<\\/")
    gallery = (video("office-clean-optimized.mp4", "office-clean-poster.webp", "Our office by the airport", "MY WAY office next to Rhodes Airport") +
               video("ford-ecosport-optimized.mp4", "ford-poster.webp", "Ford EcoSport", "Ford EcoSport rental car on a Rhodes road") +
               "".join('<figure class="ph"><img src="%s%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (M, f, esc(a), esc(c)) for f, a, c in [
                   ("real-airport-service.webp", "MY WAY driver meeting customers at Rhodes Airport", "Airport pickup"),
                   ("real-yaris-cross-office.webp", "Toyota Yaris Cross at the MY WAY office", "Our fleet"),
                   ("real-hotel-delivery.webp", "Rental car delivered to a hotel in Rhodes", "Hotel delivery"),
                   ("real-cabrio-rhodes.webp", "Fiat 500 Cabrio on a Rhodes road", "Discover Rhodes"),
                   ("real-vito-office.webp", "Mercedes Vito van at the MY WAY office", "Vans for groups")]))
    body = """<main id="main">
<div class="cr-top"><div class="wrap">
  <div class="cr-hero">
    <div>
      <p class="kick">Car rental · Rhodes, Greece</p>
      <h1>Discover Rhodes. Your way.</h1>
      <p class="sub">Local cars and personal service from MY WAY Rent a Car, delivered free to Rhodes Airport or your hotel. Many cars with no deposit, plus unlimited kilometres.</p>
      <div class="cr-cta">
        <a class="btn btn-wa" href="%(general)s" target="_blank" rel="noopener">%(wa_svg)s WhatsApp %(wa_display)s</a>
        <a class="btn btn-light" href="#quote">Get my quote</a>
      </div>
      <div class="cr-meta"><span>Cars from <b>€35</b>/day</span><span><b>4.8</b> <span class="stars" aria-hidden="true">★★★★★</span> 70+ Google reviews</span></div>
    </div>
    %(hero_video)s
  </div>
  <ul class="cr-perks">
    <li><b>No-deposit cars</b>many models with nothing blocked on your card</li>
    <li><b>Insurance, explained</b>options explained on WhatsApp before you book</li>
    <li><b>Unlimited km</b>drive the whole island</li>
    <li><b>Free delivery</b>airport or hotel, pickup and return</li>
  </ul>
</div></div>

<section class="wrap cr-sec fit" id="quote" aria-labelledby="quote-h">
  <div class="qf">
    <div>
      <h2 id="quote-h">Your Rhodes car in a few details</h2>
      <p>Tell us what you need. Your request opens as a ready-to-send WhatsApp message, and the local team replies personally with availability and price.</p>
      <ul>
        <li>A real person replies, not a booking robot</li>
        <li>Free child seats and boosters on request</li>
        <li>Automatic, manual and hybrid cars, 4 to 9 seats</li>
        <li>Pay in Rhodes, on arrival</li>
      </ul>
    </div>
    <form id="qform" novalidate>
      <label>Pickup date and time <input type="datetime-local" name="pick" required></label>
      <label>Return date and time <input type="datetime-local" name="ret" required></label>
      <label>Pickup location <select name="ploc">%(locs)s</select></label>
      <label>Return location <select name="rloc">%(locs)s</select></label>
      <label>Passengers <select name="pax"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option></select></label>
      <label>Gearbox <select name="gear"><option>No preference</option><option>Automatic</option><option>Manual</option></select></label>
      <label class="full">Preferred car (optional) <select name="car">%(car_opts)s</select></label>
      <label class="full">Hotel, child seats or anything else (optional) <textarea name="notes"></textarea></label>
      <p class="err" id="qerr" role="alert" hidden>Please add your pickup and return dates.</p>
      <button class="btn btn-wa full" type="submit">%(wa_svg)s Send request on WhatsApp</button>
      <p class="fnote">WhatsApp opens with your request. Review it, then tap Send. Nothing is sent to this website.</p>
    </form>
  </div>
</section>

<section class="wrap cr-sec fit" id="cars" aria-labelledby="cars-h">
  <h2 id="cars-h">Find your car</h2>
  <p class="lead">City cars, convertibles, hybrid SUVs and 7 to 9 seat vans. More cars are available, so just ask.</p>
  <div class="cr-filters">
    <div class="grp" role="group" aria-labelledby="pkType"><span class="lbl" id="pkType">Type of car</span>
      <div class="chips" data-g="type">
        <button type="button" data-f="all" aria-pressed="true">All cars</button>
        <button type="button" data-f="small" aria-pressed="false">Small cars</button>
        <button type="button" data-f="family" aria-pressed="false">Family cars</button>
        <button type="button" data-f="suv" aria-pressed="false">SUV &amp; Hybrid</button>
        <button type="button" data-f="cabrio" aria-pressed="false">Convertible</button>
        <button type="button" data-f="seven" aria-pressed="false">7–9 seats</button>
      </div></div>
    <div class="grp" role="group" aria-labelledby="pkGear"><span class="lbl" id="pkGear">Gearbox</span>
      <div class="chips" data-g="gear">
        <button type="button" data-f="any" aria-pressed="true">Any</button>
        <button type="button" data-f="automatic" aria-pressed="false">Automatic</button>
        <button type="button" data-f="manual" aria-pressed="false">Manual</button>
      </div></div>
  </div>
  <div class="show" id="show">
    <div class="stage" id="stage">
      <button class="st-nav prev" type="button" aria-label="Previous car">&#8249;</button>
      %(cf_items)s
      <button class="st-nav next" type="button" aria-label="Next car">&#8250;</button>
      <span class="st-count" id="stCount">1 / %(n)d</span>
    </div>
    <div class="st-info" id="stInfo"></div>
    <span class="sr" id="stLive" aria-live="polite"></span>
    <div class="thumbs" id="thumbs">%(thumbs)s</div>
  </div>
  <p id="none" hidden>No cars match these filters. Try another type or gearbox, or ask on WhatsApp.</p>
  <p class="note">Price on request. Models are examples of each category and are subject to availability. Luggage space is approximate with all seats in use.</p>
</section>

<section class="wrap cr-sec fit banner" aria-label="Drive your way">
  <img src="%(m)sdrive-your-way-banner.webp" alt="Drive your way. We make it easy. A MY WAY convertible at Rhodes harbour" loading="lazy" width="1916" height="821">
</section>

<section class="wrap cr-sec fit" aria-labelledby="gal-h">
  <h2 id="gal-h">Real cars. Real Rhodes.</h2>
  <p class="lead">Meet the local team, see the cars and picture yourself on the road.</p>
  <div class="gal">%(gallery)s</div>
</section>

<section class="wrap cr-sec fit" id="airport" aria-labelledby="air-h">
  <h2 id="air-h">Rhodes Airport pickup, made simple</h2>
  <div class="air">
    <div>
      <div class="steps">
        <div class="step"><span class="n">1</span><div><b>Meet at the parking area</b><p>When you land, your driver messages you on WhatsApp and meets you at the airport parking lot.</p></div></div>
        <div class="step"><span class="n">2</span><div><b>3-minute ride to the office</b><p>A short drive takes you to the office right next to the airport.</p></div></div>
        <div class="step"><span class="n">3</span><div><b>Get your car</b><p>Sign the agreement, get the insurance details and a quick tour of the car, then hit the road.</p></div></div>
      </div>
      <p class="delay"><b>Flight delayed? No problem.</b> They stay in touch with you and hand over the car whenever you land.</p>
    </div>
    <div class="vidwrap">%(air_video)s<small>See the pickup process</small></div>
    <div class="howto"><img src="%(m)show-to-book-car.webp" alt="How to book your car in 5 steps: 1. Send a WhatsApp with your dates, place and times. 2. Choose dates and car. 3. Get your confirmation on WhatsApp; pay in Rhodes, on arrival. 4. The driver meets you at the terminal exit. 5. Ride 3 minutes to the office and get your car." loading="lazy" width="1080" height="1820"><small>How to book in 5 steps</small></div>
  </div>
</section>

<section class="wrap cr-sec fit" id="reviews" aria-labelledby="rev-h">
  <h2 id="rev-h">Loved by travellers</h2>
  <div class="score"><span class="big">4.8</span><span><span class="stars" aria-label="4.8 out of 5 stars">★★★★★</span><br>70+ reviews on Google</span></div>
  <div class="revs">%(revs)s</div>
</section>

<section class="wrap cr-sec fit faq" aria-labelledby="faq-h">
  <h2 id="faq-h">Renting a car in Rhodes: your questions</h2>
  %(faq)s
</section>

<section class="wrap cr-sec fit" aria-labelledby="office-h">
  <h2 id="office-h">Find the office</h2>
  <div class="office">
    <div class="card">
      <h3>Airport office, Kremasti</h3>
      <p>13th km Rhodes–Kamirou, Kremasti · 3 minutes from Rhodes Airport (RHO)<br>Open daily 08:00–22:00 · WhatsApp %(wa_display)s</p>
      <a class="btn btn-line" href="%(maps)s" target="_blank" rel="noopener">Open in Google Maps</a>
    </div>
    <div class="final">
      <h2>Your car is one message away</h2>
      <div class="cr-cta"><a class="btn btn-wa" href="%(general)s" target="_blank" rel="noopener">%(wa_svg)s Plan my Rhodes drive</a></div>
      <p>or call <a class="tel" href="tel:+%(wa_num)s">%(wa_display)s</a></p>
    </div>
  </div>
  <p class="note">Car rental is provided by MY WAY Rent a Car, Kremasti, Rhodes. Rhodes Travellers doesn't rent cars itself; your rental agreement is with MY WAY. Prices, deposits and insurance are confirmed by MY WAY in writing before you book. Reviews are from MY WAY's Google profile. Website: <a href="https://www.rhodesrentalcar.com/" target="_blank" rel="noopener">rhodesrentalcar.com</a></p>
</section>
</main>
<a class="wa-fab" href="%(general)s" target="_blank" rel="noopener" aria-label="Book a car on WhatsApp">%(wa_svg)s</a>
<script>
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* videos: load when visible, autoplay muted unless reduced motion, always pausable */
  var vids = [].slice.call(document.querySelectorAll("figure.vid"));
  function setBtn(f, playing) { var b = f.querySelector(".vid-ctl"); b.textContent = playing ? "❚❚" : "▶"; b.setAttribute("aria-label", playing ? "Pause video" : "Play video"); }
  vids.forEach(function (f) {
    var v = f.querySelector("video"), b = f.querySelector(".vid-ctl");
    setBtn(f, false); f.dataset.user = "";
    b.addEventListener("click", function () {
      if (!v.src) v.src = v.dataset.src;
      if (v.paused) { v.play(); setBtn(f, true); f.dataset.user = "play"; } else { v.pause(); setBtn(f, false); f.dataset.user = "pause"; }
    });
  });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) {
      var f = e.target, v = f.querySelector("video");
      if (e.isIntersecting) { if (!v.src) v.src = v.dataset.src; if (!reduce && f.dataset.user !== "pause") { var p = v.play(); if (p && p.catch) p.catch(function () {}); setBtn(f, true); } }
      else if (!v.paused) { v.pause(); setBtn(f, false); }
    }); }, { threshold: 0.35 });
    vids.forEach(function (f) { io.observe(f); });
  }
  /* quote form -> WhatsApp */
  var form = document.getElementById("qform");
  function fmt(v) { if (!v) return ""; var d = new Date(v); return isNaN(d) ? v : d.toLocaleString("en-GB", { day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" }); }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements;
    if (!f.pick.value || !f.ret.value) { document.getElementById("qerr").hidden = false; (f.pick.value ? f.ret : f.pick).focus(); return; }
    document.getElementById("qerr").hidden = true;
    var lines = ["Hi MY WAY! I found you on Rhodes Travellers. I'd like a quote:",
      "Pickup: " + fmt(f.pick.value) + ", " + f.ploc.value,
      "Return: " + fmt(f.ret.value) + ", " + f.rloc.value,
      "Passengers: " + f.pax.value, "Gearbox: " + f.gear.value];
    if (f.car.value) lines.push("Preferred car: " + f.car.value);
    if (f.notes.value.trim()) lines.push("Notes: " + f.notes.value.trim());
    window.open("https://wa.me/%(wa_num)s?text=" + encodeURIComponent(lines.join("\\n")), "_blank", "noopener");
  });
  /* car picker: coverflow (as on rhodesrentalcar.com) */
  var CARS = %(data)s, RTL = document.documentElement.dir === "rtl";
  var ICON = { seats: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/></svg>',
    gear: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 7v10M16 7v10M8 12h8"/></svg>',
    fuel: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16M3 21h14M5 10h10M15 8l3 2v8a1.5 1.5 0 0 0 3 0V9l-3-3"/></svg>',
    bag: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="7" width="14" height="13" rx="2"/><path d="M9 7V4h6v3M9 20v1M15 20v1"/></svg>' };
  var ICONS = [ICON.seats, ICON.gear, ICON.fuel, ICON.bag];
  var thumbs = [].slice.call(document.querySelectorAll("#thumbs .thumb")), items = [].slice.call(document.querySelectorAll("#stage .cf-item"));
  var stage = document.getElementById("stage"), stInfo = document.getElementById("stInfo"), stCount = document.getElementById("stCount"), stLive = document.getElementById("stLive");
  var cur = 0, ft = "all", fg = "any", drag = 0, moved = false;
  function vis() { return CARS.map(function (d, i) { return i; }).filter(function (i) { var t = CARS[i].tags; return (ft === "all" || t.indexOf(ft) > -1) && (fg === "any" || t.indexOf(fg) > -1); }); }
  function layout() {
    var v = vis(), p = v.indexOf(cur), n = v.length, mob = window.innerWidth < 700, gap = mob ? 80 : 82, dir = RTL ? -1 : 1;
    items.forEach(function (im, k) {
      var q = v.indexOf(k);
      if (q < 0) { im.style.opacity = 0; im.style.pointerEvents = "none"; im.style.transform = "translate(-50%%,-50%%) scale(.5)"; return; }
      var o = q - p; if (n > 2) { if (o > n / 2) o -= n; if (o < -n / 2) o += n; } o += drag;
      var ig = im.querySelector("img"); if (Math.abs(o) < 3.5 && ig.dataset.src) { ig.src = ig.dataset.src; ig.removeAttribute("data-src"); }
      var a = Math.abs(o), sc = Math.max(.4, 1 - a * .36), op = a > 2.6 ? 0 : (a <= 1 ? 1 - a * .15 : Math.max(0, .85 - (a - 1) * .5));
      im.style.transform = "translate(-50%%,-50%%) translateX(" + (dir * o * gap) + "%%) scale(" + sc + ") rotateY(" + (-dir * Math.max(-1, Math.min(1, o)) * 28) + "deg)";
      im.style.opacity = op; im.style.zIndex = 10 - Math.round(a * 2); im.style.filter = (a > .5 && !reduce) ? "saturate(.85) blur(" + Math.min(1.6, a * .7) + "px)" : "none";
      im.style.pointerEvents = op > 0 ? "auto" : "none"; im.classList.toggle("side", Math.round(o) !== 0);
      if (Math.round(o) === 0) { ig.alt = CARS[k].name + " rental car in Rhodes"; im.removeAttribute("aria-hidden"); } else { ig.alt = ""; im.setAttribute("aria-hidden", "true"); }
    });
  }
  function info(d) {
    var parts = d.name.split(" "), brand = d.brand, model = d.model;
    var specs = d.specs.map(function (s, i) { return "<li>" + (ICONS[i] || "") + esc(s) + "</li>"; }).join("");
    return '<div class="si-a"><p class="brand">' + esc(brand) + '</p><h3>' + esc(model) + '</h3><p class="st-cat"><span class="pill">' + esc(d.gear) + '</span>' + esc(d.cat) + '<span class="price">Price on request</span></p></div>' +
      '<ul class="st-specs">' + specs + '</ul>' +
      '<div class="si-c"><button type="button" class="btn btn-blue choose">Get a quote</button><a class="btn btn-wa" href="' + d.wa + '" target="_blank" rel="noopener">' + WA + ' WhatsApp</a></div>';
  }
  function esc(t) { var e = document.createElement("span"); e.textContent = t; return e.innerHTML; }
  var WA = %(wa_svg_js)s;
  function show(i, announce) {
    cur = i; var d = CARS[i], v = vis(), pos = v.indexOf(i) + 1;
    layout(); stInfo.innerHTML = info(d); stCount.textContent = pos + " / " + v.length;
    thumbs.forEach(function (t, k) { var on = k === i; t.setAttribute("aria-pressed", on ? "true" : "false"); t.tabIndex = on ? 0 : -1; });
    var th = thumbs[i], box = th.parentNode, l = th.offsetLeft - box.offsetLeft, w = th.offsetWidth;
    if (l < box.scrollLeft || l + w > box.scrollLeft + box.clientWidth) box.scrollTo({ left: l - box.clientWidth / 2 + w / 2, behavior: reduce ? "auto" : "smooth" });
    if (announce) stLive.textContent = d.name + " – " + pos + " / " + v.length;
  }
  function step(dir) { var v = vis(); if (!v.length) return; var p = v.indexOf(cur); p = (p + dir + v.length) %% v.length; show(v[p], true); return v[p]; }
  function apply() {
    var v = vis();
    thumbs.forEach(function (t, k) { t.hidden = v.indexOf(k) < 0; });
    document.getElementById("show").hidden = !v.length; document.getElementById("none").hidden = !!v.length;
    if (v.length) show(v.indexOf(cur) > -1 ? cur : v[0], true);
  }
  document.querySelectorAll("#cars .chips").forEach(function (g) {
    g.addEventListener("click", function (ev) { var b = ev.target.closest("button"); if (!b) return;
      g.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      if (g.dataset.g === "type") ft = b.dataset.f; else fg = b.dataset.f; apply(); });
  });
  document.querySelector(".st-nav.prev").addEventListener("click", function () { step(RTL ? 1 : -1); });
  document.querySelector(".st-nav.next").addEventListener("click", function () { step(RTL ? -1 : 1); });
  items.forEach(function (im, k) { im.addEventListener("click", function () { if (moved) return; if (k !== cur) show(k, true); }); });
  thumbs.forEach(function (t, k) { t.addEventListener("click", function () { show(k, true); }); });
  document.getElementById("thumbs").addEventListener("keydown", function (ev) {
    var k = ev.key, d = 0; if (k === "ArrowRight") d = RTL ? -1 : 1; else if (k === "ArrowLeft") d = RTL ? 1 : -1; else return;
    ev.preventDefault(); var n = step(d); if (n != null) thumbs[n].focus();
  });
  var sx = null;
  stage.addEventListener("pointerdown", function (e) { if (e.button > 0 || e.target.closest(".st-nav")) return; sx = e.clientX; moved = false; });
  window.addEventListener("pointermove", function (e) { if (sx == null) return; var dx = e.clientX - sx; if (Math.abs(dx) > 6) { moved = true; stage.classList.add("drag"); }
    if (moved) { var w = stage.clientWidth * (window.innerWidth < 700 ? .62 : .48); drag = Math.max(-1.5, Math.min(1.5, (RTL ? -1 : 1) * dx / w)); layout(); } });
  window.addEventListener("pointerup", function () { if (sx == null) return; sx = null; stage.classList.remove("drag");
    if (moved) { var st = Math.round(-drag); drag = 0; if (st) { var v = vis(), p = v.indexOf(cur), n = v.length; show(v[((p + st) %% n + n) %% n], true); } else layout(); setTimeout(function () { moved = false; }, 50); } });
  window.addEventListener("resize", layout);
  stInfo.addEventListener("click", function (ev) {
    if (!ev.target.closest(".choose")) return; var d = CARS[cur], f = document.getElementById("qform").elements;
    f.car.value = d.name; f.gear.value = d.gear;
    document.getElementById("quote").scrollIntoView({ behavior: reduce ? "auto" : "smooth" });
    setTimeout(function () { f.pick.focus({ preventScroll: true }); }, 600);
  });
  show(0, false);
})();
</script>""" % {"general": esc(general), "wa_svg": WA_SVG, "wa_display": WA_DISPLAY, "wa_num": WA_NUMBER, "img": esc(first["img"]), "name": esc(first["name"]),
               "n": len(cars), "brand": esc(first["brand"]), "model": esc(first["model"]), "gear": esc(first["gear"]), "cat": esc(first["cat"]),
               "specs": specs, "wa": esc(first["wa"]), "thumbs": thumbs, "faq": faq, "data": data, "revs": revs, "locs": locs, "car_opts": car_opts,
               "gallery": gallery, "cf_items": cf_items, "wa_svg_js": json.dumps(WA_SVG), "m": M, "maps": esc(MAPS),
               "hero_video": video("office-hero-16s-optimized.mp4", "office-clean-poster.webp", "", "MY WAY Rent a Car office and cars in Rhodes"),
               "air_video": video("how-it-works.mp4", "how-it-works-poster.jpg", "", "How airport pickup works with MY WAY")}
    url = site + "/car-rental/"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AutoRental", "name": "MY WAY Rent a Car Rhodes", "url": "https://www.rhodesrentalcar.com/", "telephone": "+" + WA_NUMBER,
         "priceRange": "€€", "areaServed": "Rhodes, Greece",
         "address": {"@type": "PostalAddress", "streetAddress": "13th km Rhodes–Kamirou", "addressLocality": "Kremasti", "postalCode": "85104", "addressRegion": "Rhodes", "addressCountry": "GR"},
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "08:00", "closes": "22:00"}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    head = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False)
    page = RA.page_shell(css + CAR_CSS, "Car rental in Rhodes | Rhodes Travellers",
                         "Rent a car in Rhodes with MY WAY: no-deposit cars, unlimited km, free airport and hotel delivery, pay on arrival. Choose your car and book on WhatsApp.",
                         url, head, body, "../")
    d = os.path.join(site_dir, "car-rental")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    return [url]
