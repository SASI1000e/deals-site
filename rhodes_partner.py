"""/partner/ - advertising and partnership page for Rhodes businesses. Used by build_rhodes.py."""
import os
import rhodes_articles as RA

MAIL = "info@rhodestravelers.com"
MAILTO = "mailto:%s?subject=Advertising%%20%%2F%%20partnership%%20-%%20Rhodes%%20Travellers" % MAIL

CSS = """
  .pt { max-width: 1080px; margin: 0 auto; padding: 0 20px; }
  .pt-hero { padding: 56px 0 28px; }
  .pt-hero h1 { font-family: var(--display); font-weight: 400; font-size: clamp(38px, 5.6vw, 64px); line-height: 1.02; margin: 0 0 14px; max-width: 16ch; }
  .pt-hero p { font-size: 19px; color: var(--muted); max-width: 60ch; margin: 0 0 22px; }
  .pt-cta { display: inline-flex; align-items: center; gap: 8px; background: var(--bloom); color: #fff; text-decoration: none; font-weight: 700; padding: 14px 26px; border-radius: 999px; }
  .pt-cta:hover { filter: brightness(1.08); }
  .pt-cta:focus-visible { outline: 3px solid var(--aegean); outline-offset: 3px; }
  .pt-stats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin: 18px 0 8px; }
  .pt-stat { background: var(--aegean); color: #fff; border-radius: 18px; padding: 20px 22px; }
  .pt-stat b { display: block; font-family: var(--display); font-weight: 400; font-size: clamp(30px, 3.6vw, 42px); line-height: 1.1; }
  .pt-stat span { color: #DCE9F4; font-size: 15px; }
  .pt h2 { font-family: var(--display); font-weight: 400; font-size: clamp(28px, 3.4vw, 40px); margin: 52px 0 16px; }
  .pt-for { display: flex; flex-wrap: wrap; gap: 8px; margin: 0; padding: 0; list-style: none; }
  .pt-for li { background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 999px; padding: 8px 16px; font-weight: 600; font-size: 15.5px; }
  .pt-opts { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; }
  .pt-opt { background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 18px; padding: 22px; }
  .pt-opt h3 { margin: 0 0 6px; font-size: 19px; }
  .pt-opt p { margin: 0; color: var(--muted); font-size: 15.5px; }
  .pt-steps { margin: 0; padding-inline-start: 22px; font-size: 17px; }
  .pt-steps li { margin-bottom: 8px; }
  .pt-rules { background: var(--stone-tint); border-radius: 18px; padding: 22px 26px; }
  .pt-rules ul { margin: 0; padding-inline-start: 20px; }
  .pt-rules li { margin-bottom: 6px; }
  .pt-end { margin: 52px 0 24px; background: var(--aegean); color: #fff; border-radius: 22px; padding: 32px; display: flex; gap: 20px; align-items: center; justify-content: space-between; flex-wrap: wrap; }
  .pt-end h2 { color: #fff; margin: 0 0 6px; }
  .pt-end p { margin: 0; color: #DCE9F4; }
  .pt-form-wrap { margin-top: 52px; }
  .pt-lede { color: var(--muted); font-size: 17px; margin: -6px 0 18px; }
  .pt-form { display: grid; grid-template-columns: 1fr 1fr; gap: 14px 18px; background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 20px; padding: 24px; }
  .pt-form label { display: grid; gap: 6px; font-weight: 700; font-size: 14.5px; }
  .pt-form .wide { grid-column: 1 / -1; }
  .pt-form input, .pt-form select, .pt-form textarea { font: 16px var(--text); padding: 11px 12px; border: 1.5px solid var(--line); border-radius: 12px; background: var(--bg); color: var(--ink); }
  .pt-form input:focus, .pt-form select:focus, .pt-form textarea:focus { outline: 3px solid var(--sea-tint); border-color: var(--sea); }
  .pt-form fieldset { border: 0; padding: 0; margin: 0; display: flex; flex-wrap: wrap; gap: 8px 18px; }
  .pt-form legend { font-weight: 700; font-size: 14.5px; margin-bottom: 6px; }
  .pt-form .ck { display: flex; align-items: center; gap: 8px; font-weight: 500; }
  .pt-form .ck input { width: 18px; height: 18px; accent-color: var(--bloom); }
  .pt-send { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
  .pt-send button { border: 0; cursor: pointer; font: 700 16px var(--text); }
  .pt-err { color: #B3261E; font-weight: 700; }
  .pt-alt { color: var(--muted); font-size: 15px; }
  .pt-copy { border: 1px solid var(--line); background: var(--surface); border-radius: 999px; padding: 4px 12px; font: 600 13.5px var(--text); cursor: pointer; }
  @media (max-width: 700px) { .pt-form { grid-template-columns: 1fr; padding: 18px; } }
  @media (max-width: 700px) { .pt-stats { grid-template-columns: 1fr; } .pt-hero { padding-top: 36px; } }
"""

BODY = """<main id="main" class="pt">
  <section class="pt-hero">
    <h1>Partner with Rhodes Travellers</h1>
    <p>Reach travellers while they are planning their Rhodes holiday: more than 135,000 people in our Facebook groups, and a trip planner in 15 languages that helps them decide where to stay, what to do and where to eat.</p>
    <a class="pt-cta" href="#contact">Send us your details</a>
    <div class="pt-stats">
      <div class="pt-stat"><b>127,000+</b><span>members in the Rhodes Travellers group</span></div>
      <div class="pt-stat"><b>12,000+</b><span>members in WE LOVE – Rhodes</span></div>
      <div class="pt-stat"><b>15</b><span>languages on rhodestravelers.com</span></div>
    </div>
  </section>

  <h2>Who it's for</h2>
  <ul class="pt-for">
    <li>Hotels and apartments</li><li>Boat trips and tours</li><li>Restaurants and tavernas</li><li>Beach bars and clubs</li><li>Car rental and transfers</li><li>Shops and local products</li><li>Wellness and activities</li>
  </ul>

  <h2>Ways to work with us</h2>
  <div class="pt-opts">
    <div class="pt-opt"><h3>Featured listing</h3><p>Your own page on our "Recommended" tab, in 15 languages, with photos, videos, opening hours, a call button and directions.</p></div>
    <div class="pt-opt"><h3>Sponsored posts</h3><p>Posts about your business in our Facebook groups, written to be genuinely useful to people planning a trip.</p></div>
    <div class="pt-opt"><h3>Homepage feature</h3><p>A highlighted spot on the main page of the trip planner during the season.</p></div>
    <div class="pt-opt"><h3>Sponsored guide</h3><p>A dedicated article about your experience, area or service, clearly labelled as sponsored.</p></div>
    <div class="pt-opt"><h3>Deal for our members</h3><p>An exclusive offer or discount for our community, promoted on the website and in the groups.</p></div>
  </div>

  <h2>How it works</h2>
  <ol class="pt-steps">
    <li>Email us with your business, what you would like to promote and when.</li>
    <li>We suggest the best mix for your goal and the season, with clear rates.</li>
    <li>We publish, and share the results with you at the end of the campaign.</li>
  </ol>

  <h2>Our rules</h2>
  <div class="pt-rules">
    <ul>
      <li>Every paid post, listing or article is clearly labelled as sponsored.</li>
      <li>We only work with businesses we are happy to recommend to our members.</li>
      <li>No fake reviews, and no hiding negative comments from members.</li>
    </ul>
  </div>

  <section class="pt-form-wrap" id="contact">
    <h2>Tell us about your business</h2>
    <p class="pt-lede">Fill in the form and press Send: your email app opens with everything ready, and you just press Send there. We reply within a few days.</p>
    <form class="pt-form" id="pt-form" novalidate>
      <label>Business name *<input name="biz" required autocomplete="organization"></label>
      <label>Type of business<select name="type"><option>Restaurant or taverna</option><option>Bar or nightlife</option><option>Beach bar</option><option>Hotel or apartments</option><option>Boat trips or tours</option><option>Car rental or transfers</option><option>Shop or local products</option><option>Other</option></select></label>
      <label>Area on Rhodes<input name="area" placeholder="e.g. Ixia, Faliraki, Lindos"></label>
      <label>Your name *<input name="name" required autocomplete="name"></label>
      <label>Email *<input name="email" type="email" required autocomplete="email"></label>
      <label>Phone or WhatsApp<input name="phone" type="tel" autocomplete="tel"></label>
      <label class="wide">Website, Instagram or Facebook<input name="link" placeholder="https://"></label>
      <fieldset class="wide"><legend>I'm interested in</legend>
        <label class="ck"><input type="checkbox" name="want" value="A page on the Recommended tab" checked> A page on the Recommended tab</label>
        <label class="ck"><input type="checkbox" name="want" value="Posts in the Facebook groups"> Posts in the Facebook groups</label>
        <label class="ck"><input type="checkbox" name="want" value="Homepage feature"> Homepage feature</label>
        <label class="ck"><input type="checkbox" name="want" value="Sponsored guide"> Sponsored guide</label>
        <label class="ck"><input type="checkbox" name="want" value="A deal for our members"> A deal for our members</label>
      </fieldset>
      <label class="wide">Message<textarea name="msg" rows="4" placeholder="What would you like to promote, and when?"></textarea></label>
      <div class="wide pt-send"><button type="submit" class="pt-cta">Send</button><span class="pt-err" id="pt-err" role="alert"></span></div>
    </form>
    <p class="pt-alt">No email app on this device? Write to us at <a href="%(mailto)s">%(mail)s</a> <button type="button" class="pt-copy" id="pt-copy">Copy address</button></p>
  </section>
<script>
(function () {
  var f = document.getElementById("pt-form"), err = document.getElementById("pt-err");
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var miss = [].filter.call(f.querySelectorAll("[required]"), function (i) { return !i.value.trim() || (i.type === "email" && !i.checkValidity()); });
    if (miss.length) { err.textContent = "Please fill in: " + miss.map(function (i) { return i.parentNode.firstChild.textContent.replace("*", "").trim(); }).join(", "); miss[0].focus(); return; }
    err.textContent = "";
    var v = function (n) { return (f.elements[n].value || "").trim(); };
    var want = [].filter.call(f.querySelectorAll("[name=want]"), function (c) { return c.checked; }).map(function (c) { return c.value; });
    var lines = ["Business: " + v("biz"), "Type: " + v("type"), "Area: " + (v("area") || "-"), "Contact: " + v("name"), "Email: " + v("email"),
                 "Phone / WhatsApp: " + (v("phone") || "-"), "Website / social: " + (v("link") || "-"), "Interested in: " + (want.join(", ") || "-"), "", v("msg"), "", "(sent from the form on rhodestravelers.com/partner/)"];
    location.href = "mailto:%(mail)s?subject=" + encodeURIComponent("Partnership enquiry - " + v("biz")) + "&body=" + encodeURIComponent(lines.join("\\n"));
  });
  document.getElementById("pt-copy").addEventListener("click", function () {
    var b = this; try { navigator.clipboard.writeText("%(mail)s").then(function () { b.textContent = "Copied"; }); } catch (e) {}
  });
})();
</script>

  <div class="pt-end">
    <div><h2>Seasonal packages, rates on request</h2><p>Tell us about your business and we will reply with options and prices.</p></div>
    <a class="pt-cta" href="%(mailto)s">%(mail)s</a>
  </div>
</main>"""


def build_partner(css, site, site_dir):
    url = site + "/partner/"
    page = RA.page_shell(css + CSS, "Advertise and partner with us | Rhodes Travellers",
                         "Advertise your Rhodes hotel, tour, restaurant or service to more than 135,000 people in our Facebook groups and on a trip planner in 15 languages.",
                         url, "", BODY % {"mailto": MAILTO, "mail": MAIL}, "../")
    d = os.path.join(site_dir, "partner")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    return [url]
