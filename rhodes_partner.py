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
  @media (max-width: 700px) { .pt-stats { grid-template-columns: 1fr; } .pt-hero { padding-top: 36px; } }
"""

BODY = """<main id="main" class="pt">
  <section class="pt-hero">
    <h1>Partner with Rhodes Travellers</h1>
    <p>Reach travellers while they are planning their Rhodes holiday: more than 135,000 people in our Facebook groups, and a trip planner in 15 languages that helps them decide where to stay, what to do and where to eat.</p>
    <a class="pt-cta" href="%(mailto)s">Email us about advertising</a>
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
    <div class="pt-opt"><h3>Featured listing</h3><p>Your business in the matching guide or section of the website, with photos, a short description, a link and your location for directions.</p></div>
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
