"""/flights/ - Flights to Rhodes: recently found prices, direct routes, the airport and what to book next."""
import html
import json
import os
import rhodes_articles as RA
import rhodes_flights_content as C
import rhodes_flights_he as HE

esc = lambda s: html.escape(str(s), quote=True)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

CSS = """
  .fl { max-width: 1080px; margin: 0 auto; padding: 0 20px; }
  .fl-hero { padding: 48px 0 18px; }
  .fl-hero h1 { font-family: var(--display); font-weight: 400; font-size: clamp(38px, 5.6vw, 64px); line-height: 1.02; margin: 0 0 12px; }
  .fl-hero p { font-size: 19px; color: var(--muted); max-width: 62ch; margin: 0 0 20px; }
  .fl-btn { display: inline-flex; align-items: center; gap: 8px; background: var(--bloom); color: #fff; text-decoration: none; font-weight: 700; padding: 13px 24px; border-radius: 999px; border: 0; }
  .fl-btn:hover { filter: brightness(1.08); }
  .fl h2 { font-family: var(--display); font-weight: 400; font-size: clamp(28px, 3.4vw, 40px); margin: 48px 0 10px; }
  .fl .sub { color: var(--muted); margin: 0 0 16px; max-width: 70ch; }
  .fl-deals { background: var(--aegean); color: #fff; border-radius: 24px; padding: 24px; }
  .fl-deals h2 { color: #fff; margin-top: 0; }
  .fl-deals .sub { color: #DCE9F4; }
  .fl-filters { display: flex; flex-wrap: wrap; gap: 10px 18px; align-items: center; margin: 4px 0 16px; }
  .fl-chips { display: flex; gap: 4px; background: rgba(255,255,255,.1); border-radius: 999px; padding: 4px; }
  .fl-chips button { border: 0; background: none; color: #fff; font: 600 14.5px var(--text); padding: 7px 13px; border-radius: 999px; cursor: pointer; }
  .fl-chips button[aria-pressed="true"] { background: #fff; color: var(--aegean); }
  .fl-check { display: inline-flex; align-items: center; gap: 8px; font-weight: 600; cursor: pointer; }
  .fl-check input { width: 18px; height: 18px; accent-color: var(--bloom); }
  .fl-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 10px; }
  .fl-item { display: grid; gap: 2px; background: #fff; color: var(--ink, #13202F); border-radius: 16px; padding: 14px 16px; text-decoration: none; }
  .fl-item[hidden] { display: none; }
  .fl-item b { font-size: 17px; }
  .fl-item .p { font-family: var(--display); font-size: 30px; color: #0B2A4A; line-height: 1.1; }
  .fl-item small { color: #556372; font-size: 13.5px; }
  .fl-item .tag { justify-self: start; background: #E3EFF6; color: #0B2A4A; border-radius: 999px; padding: 2px 9px; font-size: 12.5px; font-weight: 700; margin-top: 4px; }
  .fl-item .go { color: #B8326A; font-weight: 700; font-size: 14.5px; margin-top: 6px; }
  .fl-item:hover { box-shadow: 0 0 0 3px #B8326A inset; }
  .fl-none { color: #DCE9F4; }
  .fl-note { font-size: 13.5px; color: #BFDBEC; margin: 14px 0 0; }
  .fl-chg { background: rgba(255,255,255,.1); border-radius: 12px; padding: 10px 14px; margin: 0 0 16px; font-size: 15px; color: #fff; }
  .fl-item small.age { font-size: 12.5px; opacity: .8; }
  .fl-routes { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 14px; }
  .fl-country { background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 18px; padding: 18px 20px; }
  .fl-country h3 { margin: 0 0 8px; font-size: 19px; }
  .fl-country ul { margin: 0; padding-inline-start: 18px; font-size: 15.5px; }
  .fl-country li { margin-bottom: 4px; }
  .fl-country small { color: var(--muted); }
  .fl-next { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; }
  .fl-next a { display: block; background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 18px; padding: 18px 20px; text-decoration: none; color: inherit; }
  .fl-next a:hover { box-shadow: inset 0 0 0 2px var(--sea); }
  .fl-next b { display: block; font-size: 18px; margin-bottom: 4px; }
  .fl-next span { color: var(--muted); font-size: 15px; }
  .fl-next .car { background: var(--aegean); color: #fff; box-shadow: none; }
  .fl-next .car span { color: #DCE9F4; }
  .fl .prose { max-width: 760px; font-size: 17px; line-height: 1.7; }
  .fl details { border-top: 1px solid var(--line); padding: 12px 0; max-width: 820px; }
  .fl summary { font-weight: 700; cursor: pointer; }
  @media (max-width: 560px) { .fl-deals { padding: 18px 14px; } .fl-list { grid-template-columns: 1fr 1fr; gap: 8px; } .fl-item { padding: 11px 12px; } .fl-item b { font-size: 15px; } .fl-item .p { font-size: 24px; } .fl-item small { font-size: 12.5px; } .fl-chips button { padding: 7px 10px; font-size: 13.5px; } }
  .fl a:focus-visible, .fl button:focus-visible, .fl input:focus-visible { outline: 3px solid var(--bloom); outline-offset: 3px; }
"""


def deals_block(prices):
    rows = (prices or {}).get("rows") or []
    if not rows:
        return ""
    # cheapest per origin and trip type
    seen, items = set(), []
    for r in rows:
        k = (r["origin"], r["one_way"])
        if k in seen:
            continue
        seen.add(k)
        items.append(r)
    from datetime import datetime, timezone
    today = datetime.now(timezone.utc).date()

    def found(r):
        try:
            n = (today - datetime.strptime(r.get("found", ""), "%Y-%m-%d").date()).days
        except ValueError:
            return ""
        txt = "today" if n <= 0 else "yesterday" if n == 1 else "%d days ago" % n
        return '<small class="age">Price found %s</small>' % txt

    cards = []
    for r in items[:60]:
        y, m = r["month"].split("-")
        when = "%s %s" % (MONTHS[int(m) - 1], y)
        cards.append(
            '<a class="fl-item" href="%s" target="_blank" rel="sponsored noopener" data-p="%d" data-ow="%d" data-d="%d">'
            '<b>From %s</b><span class="p">€%d</span><small>%s · %s</small>%s%s<span class="go">See this flight</span></a>'
            % (esc(r["url"]), r["price"], 1 if r["one_way"] else 0, 1 if r["direct"] else 0, esc(r["city"]), r["price"],
               "One way" if r["one_way"] else "Return", when, found(r), '<span class="tag">Direct</span>' if r["direct"] else ""))
    return """
  <section class="fl-deals" aria-labelledby="fl-deals-h">
    <h2 id="fl-deals-h">Cheap flights to Rhodes found recently</h2>
    <p class="sub">The lowest prices other travellers found in the last 7 days, by departure city.</p>
    <p class="fl-chg"><b>Prices change often</b>, especially on low-cost airlines, and the price on the booking site may be different. You'll see the final price there before you pay.</p>
    <div class="fl-filters">
      <div class="fl-chips" role="group" aria-label="Trip type" id="fl-type"><button type="button" aria-pressed="true" data-v="0">Return</button><button type="button" aria-pressed="false" data-v="1">One way</button></div>
      <div class="fl-chips" role="group" aria-label="Budget" id="fl-budget"><button type="button" aria-pressed="true" data-v="99">Under €99</button><button type="button" aria-pressed="false" data-v="149">Under €149</button><button type="button" aria-pressed="false" data-v="199">Under €199</button><button type="button" aria-pressed="false" data-v="9999">Any price</button></div>
      <label class="fl-check"><input type="checkbox" id="fl-direct" checked> Direct flights only</label>
    </div>
    <div class="fl-list" id="fl-list">%s</div>
    <p class="fl-none" id="fl-none" hidden>Nothing matches these filters right now. Try another budget, or search your own airport and dates below.</p>
    <p class="fl-note">Prices in euros, from searches on Aviasales in the last 7 days (updated %s), not live fares. Low-cost fares often include only a small bag. We may earn a commission if you book, at no extra cost to you.</p>
  </section>
<script>
(function () {
  var type = 0, budget = 99, items = [].slice.call(document.querySelectorAll("#fl-list .fl-item")), dir = document.getElementById("fl-direct");
  function apply() {
    var n = 0;
    items.forEach(function (a) { var ok = +a.dataset.ow === type && +a.dataset.p <= budget && (!dir.checked || a.dataset.d === "1"); a.hidden = !ok; if (ok) n++; });
    document.getElementById("fl-none").hidden = n > 0;
  }
  function chips(id, set) {
    document.getElementById(id).addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      [].forEach.call(this.children, function (c) { c.setAttribute("aria-pressed", String(c === b)); });
      set(+b.dataset.v); apply();
    });
  }
  chips("fl-type", function (v) { type = v; });
  chips("fl-budget", function (v) { budget = v; });
  dir.addEventListener("change", apply);
  apply();
})();
</script>""" % ("".join(cards), esc(prices.get("updated", "")))


def routes_block():
    out = []
    for country, lines in C.ROUTES:
        lis = "".join("<li><b>%s</b>: %s%s</li>" % (esc(a), esc(al), (' <small>(%s)</small>' % esc(note)) if note else "") for a, al, note in lines)
        out.append('<div class="fl-country"><h3>%s</h3><ul>%s</ul></div>' % (esc(country), lis))
    return '<div class="fl-routes">%s</div>' % "".join(out)


def build_flights(css, site, site_dir, cache_dir):
    url = site + "/flights/"
    try:
        prices = json.load(open(os.path.join(cache_dir, "flight_prices.json"), encoding="utf-8"))
    except Exception:
        prices = None
    faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in C.FAQ)
    body = """<main id="main" class="fl">
  <section class="fl-hero">
    <h1>Flights to Rhodes</h1>
    <p>%(lead)s</p>
    <a class="fl-btn" href="../#flights">Search flights from your airport</a>
  </section>
%(deals)s
  <h2>Direct flights to Rhodes</h2>
  <p class="sub">%(routes_intro)s</p>
%(routes)s
  <p class="sub" style="margin-top:14px">%(routes_note)s</p>

  <h2>Rhodes airport and getting to your hotel</h2>
  <div class="prose">%(airport)s</div>

  <h2>Found your flight? Plan the rest</h2>
  <div class="fl-next">
    <a class="car" href="../car-rental/"><b>Rent a car</b><span>The local company MY WAY delivers free to Rhodes Airport or your hotel. Book on WhatsApp.</span></a>
    <a href="../guides/rhodes-all-inclusive-hotels/"><b>All-inclusive hotels</b><span>The best all-inclusive resorts, from Kiotari to Faliraki.</span></a>
    <a href="../guides/rhodes-adults-only-hotels/"><b>Adults-only hotels</b><span>Quiet, romantic stays near Lindos and Kolymbia.</span></a>
    <a href="../guides/rhodes-boat-trips/"><b>Boat trips</b><span>Symi, Lindos, sunset cruises and boats you can drive yourself.</span></a>
    <a href="../#do"><b>Things to do</b><span>The tours our members book again and again.</span></a>
  </div>

  <h2>FAQ</h2>
  %(faq)s
</main>""" % {"lead": esc(C.LEAD), "deals": deals_block(prices), "routes_intro": esc(C.ROUTES_INTRO), "routes": routes_block(),
              "routes_note": esc(C.ROUTES_NOTE), "airport": C.AIRPORT_HTML, "faq": faq_html}
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C.FAQ]}
    head = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    page = RA.page_shell(css + CSS, "Flights to Rhodes: Cheap Flights, Direct Routes and the Airport | Rhodes Travellers",
                         C.DESC, url, head, body, "../")
    d = os.path.join(site_dir, "flights")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    return [url] + HE.build_flights_he(css, site, site_dir)
