"""Car rental page for rhodestravelers.com (MY WAY Rent a Car, booking on WhatsApp). Used by build_rhodes.py."""
import html, json, os
from urllib.parse import quote
import rhodes_articles as RA

WA_NUMBER = "306996846590"
WA_DISPLAY = "+30 699 684 6590"
esc = lambda s: html.escape(str(s), quote=True)
WA_SVG = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>')


def wa_link(text):
    return "https://wa.me/%s?text=%s" % (WA_NUMBER, quote(text))


CAR_CSS = """
  .cr-top { background: var(--aegean); color: #fff; padding: 44px 0 40px; }
  .cr-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(36px, 6vw, 64px); line-height: 1.02; margin: 0 0 12px; }
  .cr-top p { font-size: 18px; color: rgba(255,255,255,.9); max-width: 58ch; margin: 0 0 22px; }
  .cr-perks { list-style: none; padding: 0; margin: 22px 0 0; display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 10px; }
  .cr-perks li { background: rgba(255,255,255,.1); border-radius: 14px; padding: 12px 14px; font-size: 15px; }
  .cr-perks b { display: block; color: #fff; }
  .btn-wa { background: #157A3D; color: #fff; }
  .btn-wa:hover { background: #11632F; }
  .cr-sec { padding-top: 56px; }
  .cr-sec h2 { font-family: var(--display); font-weight: 400; font-size: clamp(30px, 4vw, 44px); margin: 0 0 6px; }
  .cr-sec .lead { color: var(--muted); margin: 0 0 18px; max-width: 62ch; }
  .cr-filters { display: flex; flex-wrap: wrap; gap: 10px 24px; margin-bottom: 16px; align-items: center; }
  .cr-filters .grp { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .cr-filters .lbl { font-size: 14px; font-weight: 600; color: var(--muted); margin-inline-end: 4px; }
  .show { background: radial-gradient(120% 90% at 50% 25%, var(--surface) 0%, var(--sea-tint) 100%); border-radius: 24px; padding: 18px 20px 20px; box-shadow: inset 0 0 0 1px var(--line); }
  .stage { position: relative; display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 10px; }
  .stage .car-img { width: 100%; max-width: 620px; aspect-ratio: 720 / 454; object-fit: contain; margin: 0 auto; filter: drop-shadow(0 16px 16px rgba(6,27,57,.18)); }
  .nav-btn { width: 46px; height: 46px; border-radius: 50%; border: 0; background: var(--surface); color: var(--ink); box-shadow: 0 4px 14px rgba(8,28,50,.15); cursor: pointer; font-size: 22px; }
  .count { position: absolute; top: 0; inset-inline-end: 0; font-size: 13px; font-weight: 700; color: var(--muted); background: var(--surface); border-radius: 999px; padding: 4px 10px; }
  .info { display: flex; flex-wrap: wrap; align-items: center; gap: 14px 20px; border-top: 1px solid var(--line); padding-top: 14px; margin-top: 6px; }
  .info .name small { display: block; color: var(--sea); font-weight: 700; font-size: 13px; }
  .info .name h3 { margin: 0; font-size: 28px; line-height: 1.1; }
  .info .name span { color: var(--muted); font-size: 14px; }
  .specs { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; padding: 0; margin: 0; flex: 1; }
  .specs li { background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 12px; padding: 8px 12px; font-size: 14px; font-weight: 600; }
  .info .btn { white-space: nowrap; }
  .thumbs { display: grid; grid-auto-flow: column; grid-auto-columns: 132px; gap: 10px; overflow-x: auto; padding: 14px 2px 6px; }
  .thumb { display: flex; flex-direction: column; align-items: center; gap: 2px; background: var(--surface); border: 2px solid var(--line); border-radius: 14px; padding: 6px 6px 8px; cursor: pointer; font: inherit; color: var(--ink); text-align: center; }
  .thumb img { width: 100%; aspect-ratio: 3 / 2; object-fit: contain; }
  .thumb span { font-weight: 700; font-size: 13px; line-height: 1.2; }
  .thumb small { font-size: 12px; color: var(--muted); }
  .thumb[aria-pressed="true"] { border-color: var(--sea); box-shadow: 0 0 0 3px color-mix(in srgb, var(--sea) 25%, transparent); }
  .thumb[hidden] { display: none; }
  .note { font-size: 13px; color: var(--muted); margin: 10px 0 0; }
  .steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
  .step { background: var(--surface); border-radius: 16px; padding: 18px; box-shadow: inset 0 0 0 1px var(--line); }
  .step b { display: block; font-size: 18px; margin-bottom: 4px; }
  .step p { margin: 0; color: var(--muted); }
  .wa-fab { position: fixed; z-index: 59; right: 16px; bottom: 24px; width: 58px; height: 58px; border-radius: 50%; background: #157A3D; color: #fff; display: grid; place-items: center; box-shadow: 0 8px 24px rgba(0,0,0,.35); }
  .wa-fab svg { width: 30px; height: 30px; }

  /* desktop: each part fits one screen */
  @media (min-width: 900px) {
    .cr-top { min-height: calc(100vh - 56px); display: flex; align-items: center; padding: 32px 0; }
    .cr-top .wrap { width: 100%; }
    .cr-sec.fit { min-height: calc(100vh - 56px); display: flex; flex-direction: column; justify-content: center; padding-top: 18px; padding-bottom: 18px; scroll-margin-top: 56px; }
    #cars.fit h2 { font-size: clamp(26px, 3vw, 36px); }
    #cars .lead { margin-bottom: 10px; }
    #cars .cr-filters { margin-bottom: 10px; }
    #cars .show { padding: 10px 18px 12px; }
    #cars .stage .car-img { height: clamp(140px, calc(100vh - 575px), 420px); width: auto; max-width: 100%; aspect-ratio: auto; }
    #cars .info { padding-top: 8px; margin-top: 2px; }
    #cars .info .name h3 { font-size: 24px; }
    #cars .thumbs { grid-auto-columns: 104px; padding-top: 8px; }
    #cars .thumb { padding: 4px 4px 6px; }
    #cars .thumb span { font-size: 12px; }
    #cars .thumb small { font-size: 11px; }
    #cars .note { margin-top: 6px; }
  }
  @media (min-width: 900px) and (max-height: 720px) {
    #cars .lead { display: none; }
    #cars .stage .car-img { height: clamp(130px, calc(100vh - 515px), 420px); }
  }
  @media (max-width: 760px) { .cr-perks { grid-template-columns: 1fr 1fr; } .steps { grid-template-columns: 1fr; } .stage { grid-template-columns: 1fr; } .nav-btn { display: none; } .stage .car-img { max-height: 210px; } .info { flex-direction: column; align-items: stretch; } .specs li { font-size: 13px; padding: 6px 10px; } .info .name h3 { font-size: 24px; } .info .btn { flex: 1 1 100%; justify-content: center; } .wa-fab { bottom: 84px; } }
"""

FAQ = [
    ("Do I need to leave a deposit?", "It depends on the car. Many cars can be rented with no deposit, while some models need one. Your written quote tells you clearly before you book."),
    ("Are kilometres limited?", "No. Kilometres are unlimited, so you can drive from Lindos to Prasonisi and back without counting."),
    ("How does pickup at Rhodes Airport work?", "The driver messages you on WhatsApp when you land and meets you in the airport parking area. A short ride takes you to the office next to the airport, where you sign the agreement and get your car. If your flight is delayed, they wait for you."),
    ("Can the car be delivered to my hotel?", "Yes. Delivery and return at the airport or at your hotel in the Rhodes area is free. Mention your hotel name in your message."),
    ("Do you have child seats?", "Yes, baby seats and boosters are available at no extra charge. Mention the children's ages in your message."),
    ("What about insurance?", "The team explains the insurance options and what each covers on WhatsApp before you book, and the rental agreement lists the coverage and any excess."),
]


def build_cars(css, site, site_dir, templates_dir):
    cars = json.load(open(os.path.join(templates_dir, "cars.json"), encoding="utf-8"))
    for c in cars:
        c["wa"] = wa_link("Hi MY WAY! I found you on Rhodes Travellers. I'm interested in the %s (%s). My dates are: " % (c["name"], c["gear"]))
    general = wa_link("Hi MY WAY! I found you on Rhodes Travellers. I'd like a quote for a rental car in Rhodes. My dates are: ")
    first = cars[0]
    thumbs = "".join(
        '<button type="button" class="thumb" data-i="%d" aria-pressed="%s"><img src="../img/cars/%s" alt="" loading="lazy" width="132" height="88"><span>%s</span><small>%s</small></button>'
        % (i, "true" if i == 0 else "false", esc(c["img"]), esc(c["name"]), esc(c["gear"])) for i, c in enumerate(cars))
    specs = "".join("<li>%s</li>" % esc(s) for s in first["specs"])
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    data = json.dumps([{k: c[k] for k in ("img", "name", "brand", "model", "gear", "tags", "cat", "specs", "wa")} for c in cars], ensure_ascii=False).replace("</", "<\\/")
    body = """<main id="main">
<div class="cr-top"><div class="wrap">
  <h1>Car rental in Rhodes</h1>
  <p>Rent a car with MY WAY Rent a Car, our local rental partner next to Rhodes Airport. Choose a car below and book directly on WhatsApp. A real person replies with availability and a price.</p>
  <a class="btn btn-wa" href="%(general)s" target="_blank" rel="noopener">%(wa_svg)s WhatsApp %(wa_display)s</a>
  <ul class="cr-perks">
    <li><b>No deposit</b>on many cars</li>
    <li><b>Unlimited km</b>drive the whole island</li>
    <li><b>Free delivery</b>to the airport or your hotel</li>
    <li><b>Child seats</b>at no extra charge</li>
  </ul>
</div></div>

<section class="wrap cr-sec fit" id="cars" aria-labelledby="cars-h">
  <h2 id="cars-h">Find your car</h2>
  <p class="lead">City cars, convertibles, hybrid SUVs and 7 to 9 seat vans. More cars are available, so just ask.</p>
  <div class="cr-filters">
    <div class="grp" role="group" aria-label="Type of car"><span class="lbl">Type</span>
      <button class="chip" type="button" data-t="all" aria-pressed="true">All cars</button>
      <button class="chip" type="button" data-t="small" aria-pressed="false">Small cars</button>
      <button class="chip" type="button" data-t="family" aria-pressed="false">Family cars</button>
      <button class="chip" type="button" data-t="suv" aria-pressed="false">SUV &amp; hybrid</button>
      <button class="chip" type="button" data-t="cabrio" aria-pressed="false">Convertible</button>
      <button class="chip" type="button" data-t="seven" aria-pressed="false">7–9 seats</button>
    </div>
    <div class="grp" role="group" aria-label="Gearbox"><span class="lbl">Gearbox</span>
      <button class="chip" type="button" data-g="any" aria-pressed="true">Any</button>
      <button class="chip" type="button" data-g="automatic" aria-pressed="false">Automatic</button>
      <button class="chip" type="button" data-g="manual" aria-pressed="false">Manual</button>
    </div>
  </div>
  <div class="show">
    <div class="stage">
      <button class="nav-btn" type="button" id="prev" aria-label="Previous car">‹</button>
      <img class="car-img" id="car-img" src="../img/cars/%(img)s" alt="%(name)s" width="720" height="454">
      <button class="nav-btn" type="button" id="next" aria-label="Next car">›</button>
      <span class="count" id="count" aria-live="polite">1 / %(n)d</span>
    </div>
    <div class="info" aria-live="polite">
      <div class="name"><small id="c-brand">%(brand)s</small><h3 id="c-model">%(model)s</h3><span id="c-cat">%(gear)s · %(cat)s</span></div>
      <ul class="specs" id="c-specs">%(specs)s</ul>
      <a class="btn btn-wa" id="c-wa" href="%(wa)s" target="_blank" rel="noopener">%(wa_svg)s Book on WhatsApp</a>
    </div>
    <div class="thumbs" id="thumbs">%(thumbs)s</div>
    <p class="none" id="none" hidden>No cars match these filters. Try another type or gearbox, or ask on WhatsApp.</p>
  </div>
  <p class="note">Price on request. Models are examples of each category and are subject to availability. Luggage space is approximate with all seats in use.</p>
</section>

<section class="wrap cr-sec fit" aria-labelledby="how-h">
  <h2 id="how-h">How it works</h2>
  <div class="steps">
    <div class="step"><b>1. Message on WhatsApp</b><p>Tell them the car, your dates and where you're staying.</p></div>
    <div class="step"><b>2. Get a written quote</b><p>Availability, price, deposit and insurance, confirmed in writing before you book.</p></div>
    <div class="step"><b>3. Pick up your car</b><p>At Rhodes Airport or delivered to your hotel, free of charge.</p></div>
  </div>
</section>

<section class="wrap cr-sec faq" aria-labelledby="faq-h">
  <h2 id="faq-h">Car rental questions</h2>
  %(faq)s
  <p class="note">Car rental is provided by MY WAY Rent a Car, Kremasti, Rhodes. Rhodes Travellers doesn't rent cars itself; your rental agreement is with MY WAY. Website: <a href="https://www.rhodesrentalcar.com/" target="_blank" rel="noopener">rhodesrentalcar.com</a></p>
</section>
</main>
<a class="wa-fab" href="%(general)s" target="_blank" rel="noopener" aria-label="Book a car on WhatsApp">%(wa_svg)s</a>
<script>
(function () {
  var CARS = %(data)s, cur = 0, type = "all", gear = "any";
  var img = document.getElementById("car-img"), thumbs = [].slice.call(document.querySelectorAll(".thumb"));
  function visible() { return CARS.map(function (c, i) { return i; }).filter(function (i) {
    var t = CARS[i].tags; return (type === "all" || t.indexOf(type) >= 0) && (gear === "any" || t.indexOf(gear) >= 0); }); }
  function show(i) {
    var c = CARS[i]; cur = i;
    img.src = "../img/cars/" + c.img; img.alt = c.name;
    document.getElementById("c-brand").textContent = c.brand;
    document.getElementById("c-model").textContent = c.model;
    document.getElementById("c-cat").textContent = c.gear + " · " + c.cat;
    var ul = document.getElementById("c-specs"); ul.textContent = "";
    c.specs.forEach(function (s) { var li = document.createElement("li"); li.textContent = s; ul.appendChild(li); });
    document.getElementById("c-wa").href = c.wa;
    thumbs.forEach(function (t) { t.setAttribute("aria-pressed", String(+t.dataset.i === i)); });
    var v = visible(); document.getElementById("count").textContent = (v.indexOf(i) + 1) + " / " + v.length;
  }
  function step(d) { var v = visible(); if (!v.length) return; var p = v.indexOf(cur); show(v[(p + d + v.length) %% v.length]); var t = thumbs[cur]; t.scrollIntoView({ block: "nearest", inline: "center" }); }
  function filter() {
    var v = visible();
    thumbs.forEach(function (t) { t.hidden = v.indexOf(+t.dataset.i) < 0; });
    document.getElementById("none").hidden = v.length > 0;
    document.querySelector(".stage").hidden = !v.length; document.querySelector(".info").hidden = !v.length;
    if (v.length) show(v.indexOf(cur) >= 0 ? cur : v[0]);
  }
  thumbs.forEach(function (t) { t.addEventListener("click", function () { show(+t.dataset.i); }); });
  document.getElementById("prev").addEventListener("click", function () { step(-1); });
  document.getElementById("next").addEventListener("click", function () { step(1); });
  document.querySelectorAll("[data-t]").forEach(function (b) { b.addEventListener("click", function () {
    type = b.dataset.t; document.querySelectorAll("[data-t]").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); filter(); }); });
  document.querySelectorAll("[data-g]").forEach(function (b) { b.addEventListener("click", function () {
    gear = b.dataset.g; document.querySelectorAll("[data-g]").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); filter(); }); });
})();
</script>""" % {"general": esc(general), "wa_svg": WA_SVG, "wa_display": WA_DISPLAY, "img": esc(first["img"]), "name": esc(first["name"]),
               "n": len(cars), "brand": esc(first["brand"]), "model": esc(first["model"]), "gear": esc(first["gear"]), "cat": esc(first["cat"]),
               "specs": specs, "wa": esc(first["wa"]), "thumbs": thumbs, "faq": faq, "data": data}
    url = site + "/car-rental/"
    ld = {"@context": "https://schema.org", "@type": "AutoRental", "name": "MY WAY Rent a Car Rhodes", "url": "https://www.rhodesrentalcar.com/",
          "telephone": "+" + WA_NUMBER, "areaServed": "Rhodes, Greece",
          "address": {"@type": "PostalAddress", "addressLocality": "Kremasti", "addressRegion": "Rhodes", "addressCountry": "GR"}}
    head = '<script type="application/ld+json">%s</script>' % json.dumps(ld)
    page = RA.page_shell(css + CAR_CSS, "Car rental in Rhodes | Rhodes Travellers",
                         "Rent a car in Rhodes: no-deposit cars, unlimited km, free airport and hotel delivery. Choose your car and book on WhatsApp.",
                         url, head, body, "../")
    d = os.path.join(site_dir, "car-rental")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    return [url]
