"""/he/guides/flights-to-rhodes/ - Hebrew page for Israelis looking for flights to Rhodes (checked 12 Dec 2026).
Airlines and season follow rhodes_flights_content.py; schedules change every season, so the page tells readers to check the airline."""
import html
import json
import os
import rhodes_articles as RA

esc = lambda s: html.escape(str(s), quote=True)

SLUG = "flights-to-rhodes"
TITLE = "טיסות לרודוס בזול 2027: טיסות ישירות מתל אביב, מחירים וטיפים"
DESC = "כל מה שצריך לדעת על טיסות מישראל לרודוס: אילו חברות טסות ישיר מנתב\"ג, כמה זמן הטיסה, מתי הכי זול להזמין ואיך מגיעים מהשדה למלון."
LEAD = ("רודוס היא אחד היעדים הקרובים והנוחים מישראל: טיסה ישירה של כשעה וחצי מנתב\"ג, ים, חופים ועיר עתיקה. "
        "כאן תמצאו אילו חברות טסות, מתי הכי משתלם להזמין, ואיך מגיעים מהשדה למלון.")

SECTIONS = [
    ("טיסות ישירות מתל אביב לרודוס", """
<p>בעונה (בערך מאפריל-מאי ועד אוקטובר) יש טיסות ישירות מנתב"ג לרודוס של <b>אל על</b>, <b>ארקיע</b> ו<b>ישראייר</b>, וחלק מהטיסות נמכרות רק כחלק מחבילת נופש של סוכני הנסיעות. הטיסה נמשכת כשעה וחצי.</p>
<p>לוחות הזמנים משתנים מעונה לעונה, ולכן כדאי לבדוק באתר של חברת התעופה לפני שמתכננים.</p>
<p><b>בחורף</b> כמעט אין טיסות ישירות. אפשר לטוס לאתונה ומשם בטיסת המשך קצרה (כשעה) של Aegean או Sky Express, שטסות לרודוס כל השנה.</p>"""),
    ("מתי הכי זול לטוס לרודוס?", """
<ul>
<li><b>אביב וסתיו</b> (אפריל עד תחילת יוני, וסוף ספטמבר עד אוקטובר): יש טיסות ישירות, מזג האוויר נעים והמחירים נמוכים יותר.</li>
<li><b>יולי-אוגוסט וחגים</b> (פסח, סוכות): העונה הכי עמוסה ויקרה. כדאי להזמין כמה חודשים מראש.</li>
<li><b>אמצע שבוע</b>: טיסות בימי חול זולות לרוב מטיסות שיוצאות בחמישי וחוזרות בראשון.</li>
<li><b>מה כלול במחיר</b>: בחלק מהכרטיסים הזולים כלול רק תיק קטן. לפני שמשווים מחירים כדאי לבדוק כמה עולה מזוודה.</li>
</ul>"""),
    ("שדה התעופה של רודוס ואיך מגיעים למלון", """
<p>שדה התעופה הבינלאומי של רודוס "דיאגורס" (RHO) נמצא בחוף המערבי, ליד הכפר פרדיסי, כ-14 ק"מ מהעיר רודוס.</p>
<ul>
<li><b>רכב שכור</b>: הדרך הכי נוחה להגיע לאתרי הנופש בחוף המזרחי (פלירקי, קולימביה, לינדוס, קיוטארי) ולטייל באי. חברת <a href="../../car-rental/">MY WAY</a> המקומית מביאה את הרכב לשדה או למלון בלי תוספת תשלום, וההזמנה בוואטסאפ.</li>
<li><b>אוטובוס</b>: אוטובוס ציבורי נוסע בין השדה לעיר רודוס. לאתרי הנופש בחוף המזרחי מחליפים בעיר לאוטובוסים של KTEL.</li>
<li><b>מונית</b>: תחנת המוניות הרשמית נמצאת מול אולם הנוסעים הנכנסים. כדאי לסגור את המחיר עם הנהג לפני הנסיעה.</li>
<li><b>העברה מוזמנת מראש</b>: נהג מחכה לכם עם שלט ומחיר קבוע. נוח במיוחד עם ילדים או בטיסה שנוחתת בלילה.</li>
</ul>"""),
    ("מצאתם טיסה? תכננו את שאר הטיול", """
<ul>
<li><a href="../rhodes-all-inclusive-hotels/">מלונות הכל כלול ברודוס</a></li>
<li><a href="../rhodes-hotels-with-water-parks/">מלונות עם פארק מים</a></li>
<li><a href="../rhodes-with-kids/">רודוס עם ילדים</a></li>
<li><a href="../where-to-stay-in-rhodes/">איפה לישון ברודוס</a></li>
<li><a href="../symi-day-trip-from-rhodes/">טיול יום לסימי</a></li>
</ul>"""),
]

FAQ = [
    ("כמה זמן הטיסה מתל אביב לרודוס?",
     "טיסה ישירה מנתב\"ג לרודוס נמשכת כשעה וחצי."),
    ("אילו חברות טסות ישיר מישראל לרודוס?",
     "בעונה טסות ישיר אל על, ארקיע וישראייר, וחלק מהטיסות נמכרות כחבילות נופש. הקווים משתנים מעונה לעונה, אז כדאי לבדוק באתר של חברת התעופה."),
    ("יש טיסות ישירות לרודוס בחורף?",
     "כמעט שאין. רוב הטיסות הישירות מישראל פועלות בערך מאפריל-מאי עד אוקטובר. בחורף טסים לאתונה וממשיכים בטיסה של כשעה ל-Aegean או Sky Express."),
    ("מתי הכי זול לטוס לרודוס?",
     "בדרך כלל באביב ובסתיו, כשיש טיסות ישירות אבל פחות ביקוש. יולי, אוגוסט והחגים הם התקופה היקרה ביותר."),
    ("לאיזה שדה תעופה נוחתים ברודוס?",
     "לשדה התעופה הבינלאומי \"דיאגורס\" (RHO) ליד פרדיסי, כ-14 ק\"מ מהעיר רודוס."),
]

CSS = """
  .flhe { max-width: 820px; margin: 0 auto; padding: 0 20px 40px; }
  .flhe h1 { font-family: var(--display); font-weight: 400; font-size: clamp(32px, 5vw, 52px); line-height: 1.1; margin: 44px 0 12px; }
  .flhe .lede { font-size: 19px; color: var(--muted); margin: 0 0 8px; }
  .flhe h2 { font-family: var(--display); font-weight: 400; font-size: clamp(24px, 3.2vw, 34px); margin: 40px 0 10px; }
  .flhe li { margin: 6px 0; }
  .flhe details { border-top: 1px solid var(--line, #ddd); padding: 12px 0; }
  .flhe summary { font-weight: 700; cursor: pointer; }
"""


def build_flights_he(css, site, site_dir):
    url = "%s/he/guides/%s/" % (site, SLUG)
    sections = "".join("<h2>%s</h2>%s" % (esc(h), body) for h, body in SECTIONS)
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    body = """<main id="main" class="flhe">
  <h1>%s</h1>
  <p class="lede">%s</p>
  <div class="prose">%s</div>
  <h2>שאלות נפוצות</h2>
  %s
</main>""" % (esc(TITLE.split(":")[0]), esc(LEAD), sections, faq)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    head = ('<meta property="og:locale" content="he_IL">\n<script type="application/ld+json">%s</script>'
            % json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"))
    page = RA.page_shell_loc("he", css + CSS, TITLE + " | Rhodes Travellers", DESC, url, head, body)
    d = os.path.join(site_dir, "he", "guides", SLUG)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    return [url]
