"""About, Privacy, Terms and Accessibility pages for rhodestravelers.com (used by build_rhodes.py)."""
import os
import rhodes_articles as RA

UPDATED = "30 November 2026"
UPDATED_HE = "30 בנובמבר 2026"
EMAIL = "info@rhodestravelers.com"
MAIL = '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL)

LEGAL_CSS = """
  .legal-page { max-width: 760px; margin: 0 auto; padding: 40px 20px 0; font-size: 17px; line-height: 1.7; }
  .legal-page h1 { font-family: var(--display); font-weight: 400; font-size: clamp(34px, 5vw, 52px); line-height: 1.05; margin: 0 0 8px; }
  .legal-page .upd { color: var(--muted); font-size: 14px; margin: 0 0 28px; }
  .legal-page h2 { font-family: var(--display); font-weight: 400; font-size: 26px; margin: 36px 0 8px; }
  .legal-page h3 { font-size: 18px; margin: 22px 0 4px; }
  .legal-page p, .legal-page li { color: var(--ink); }
  .legal-page ul { padding-inline-start: 22px; }
  .legal-page a { color: var(--sea); }
  .legal-page .he { direction: rtl; text-align: right; }
  .legal-page hr { border: 0; border-top: 1px solid var(--line); margin: 48px 0; }
"""

PAGES = {}

PAGES["about"] = ("About Rhodes Travellers", "Who runs rhodestravelers.com, how we choose what we recommend, how the site is funded and how to contact us.", """
<h1>About Rhodes Travellers</h1>
<p class="upd">Last updated: %(upd)s</p>
<p>Rhodes Travellers is a community of people who love the Greek island of Rhodes. It started as a Facebook group and has grown into one of the largest Rhodes travel communities online, where members ask questions, share tips and post photos every day.</p>
<p>This website, rhodestravelers.com, turns the questions we see most often into one practical place to plan a trip: when to go, what to do, where to stay, how to get around and which trips are worth booking.</p>
<h2>Our communities</h2>
<ul>
<li><a href="https://www.facebook.com/groups/691281086357454" target="_blank" rel="noopener">Rhodes Travellers on Facebook</a>, more than 127,000 members</li>
<li><a href="https://www.facebook.com/groups/1784042048432495" target="_blank" rel="noopener">WE LOVE – Rhodes on Facebook</a>, more than 12,000 members</li>
</ul>
<h2>How we choose what we recommend</h2>
<p>We recommend places, trips and areas that our members ask about and talk about most. Our guides are written to be useful first. Prices, timetables and opening hours change, so we link to the providers for live details instead of printing figures that may be out of date.</p>
<h2>How the site is funded</h2>
<p>The website is free to use. Some links are affiliate links: if you book through them, we may earn a small commission from the provider at no extra cost to you. This helps keep the community and the website running. Affiliate relationships never change the price you pay, and we don't accept payment to publish positive reviews.</p>
<p>We also offer sponsored posts and featured listings for Rhodes businesses. Sponsored content is always labelled as sponsored.</p>
<h2>Contact</h2>
<p>Questions, corrections, advertising and partnerships: %(mail)s</p>
""")

PAGES["privacy"] = ("Privacy policy", "How rhodestravelers.com handles your data: no accounts or tracking cookies, cookie-free statistics, affiliate links and your rights under GDPR.", """
<h1>Privacy policy</h1>
<p class="upd">Last updated: %(upd)s</p>
<p>This policy explains what information is processed when you use rhodestravelers.com (the "website"), operated by Rhodes Travellers ("we", "us"). Contact: %(mail)s.</p>
<h2>Summary</h2>
<ul>
<li>We don't ask you to create an account and we have no sign-up or payment forms.</li>
<li>We don't use advertising cookies, tracking pixels or social media trackers.</li>
<li>We measure visits with a cookie-free, privacy-friendly statistics tool.</li>
<li>When you click a booking link, you go to another company's website and their privacy policy applies.</li>
</ul>
<h2>1. Information stored on your device</h2>
<p>To remember your choices, the website saves a few settings in your browser's local storage: your chosen language, travel month and departure airport. These stay on your device, are never sent to us, and you can delete them at any time by clearing your browser's site data. They are not cookies and are not used to track you.</p>
<h2>2. Visitor statistics</h2>
<p>We use Cloudflare Web Analytics to count visits and understand which pages are useful. It doesn't use cookies or local storage, doesn't build a profile of you and doesn't track you across websites. It collects aggregated information such as the page visited, the referring website, the country and the type of device. Cloudflare processes your IP address only to provide the service. See <a href="https://www.cloudflare.com/privacypolicy/" target="_blank" rel="noopener">Cloudflare's privacy policy</a>.</p>
<h2>3. Hosting and security</h2>
<p>On the Getaways page (/fly/), your browser asks Cloudflare (cloudflare.com/cdn-cgi/trace) which country you are in, so we can suggest flights from a nearby airport. Only the country code is used, in your browser; we do not store it. If you pick a departure city yourself, that choice is saved only in your browser.</p>
<p>The website is hosted on GitHub Pages and its domain name is managed by Cloudflare. Like any web server, these services may process your IP address and technical request data (such as browser type and time of request) to deliver the pages and protect against abuse. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">GitHub's privacy statement</a>. Our fonts and images are stored on our own website, so loading a page doesn't send your data to font or image services.</p>
<h2>4. Affiliate and partner links</h2>
<p>Some links take you to partners such as GetYourGuide, Expedia, Aviasales, Kiwi.com, Welcome Pickups, Kiwitaxi and Airalo. Many of these links pass through the Travelpayouts affiliate network (tp.media). When you click one, you leave our website, and the partner or the network may set cookies on their own sites to record that you came from us, so that we can receive a commission if you book. We don't receive your name, contact or payment details from these companies, only anonymous reports of bookings and commissions. Each partner's own privacy policy applies to what you do on their site.</p>
<h2>4a. Car rental and WhatsApp</h2>
<p>Our car rental page connects you with MY WAY Rent a Car in Rhodes. If you tap a WhatsApp button, WhatsApp opens with a prepared message to MY WAY. Anything you send there goes to MY WAY through WhatsApp (Meta), not to this website, and their privacy policies apply.</p>
<h2>5. Email</h2>
<p>If you email us at %(mail)s, we use your email address and message only to reply and to handle your request. Our email is hosted by Google (Gmail). We don't sell or share your details, and we delete correspondence on request unless we need to keep it for legal reasons.</p>
<h2>6. Facebook</h2>
<p>Links to our Facebook groups take you to Facebook, where Meta's privacy policy applies. The website doesn't load Facebook buttons, pixels or scripts.</p>
<h2>7. Legal basis</h2>
<p>Where the EU or UK General Data Protection Regulation applies, we process technical and statistics data on the basis of our legitimate interest in running a secure, useful website (Article 6(1)(f)), and email correspondence to respond to you (Article 6(1)(b) and (f)).</p>
<h2>8. Your rights</h2>
<p>Depending on where you live (including under the GDPR, the UK GDPR and Israel's Privacy Protection Law), you may have the right to access, correct or delete personal data we hold about you, to object to or restrict its processing, and to complain to your data protection authority. To use these rights, email %(mail)s.</p>
<h2>9. Children</h2>
<p>The website is meant for adults planning travel. We don't knowingly collect information from children.</p>
<h2>10. Changes</h2>
<p>We may update this policy. The date at the top shows the latest version.</p>
""")

PAGES["terms"] = ("Terms of use", "Terms for using rhodestravelers.com: general information only, bookings with third-party providers, affiliate links and liability.", """
<h1>Terms of use</h1>
<p class="upd">Last updated: %(upd)s</p>
<p>By using rhodestravelers.com (the "website") you agree to these terms. If you don't agree, please don't use the website. Contact: %(mail)s.</p>
<h2>1. General information only</h2>
<p>The website offers general travel information and suggestions about Rhodes. We try to keep it accurate and up to date, but details such as prices, timetables, opening hours, availability, entry rules, weather and sea conditions change and may differ from what is shown. Weather figures are long-term averages, not forecasts. Always check the latest details with the provider or official source before you travel or book.</p>
<h2>2. Bookings are with third parties</h2>
<p>We don't sell tours, flights, hotels, transfers or other travel services. When you follow a link and book, your contract is with that provider (for example GetYourGuide, Expedia, Aviasales, Kiwi.com, Welcome Pickups, Kiwitaxi or Airalo), and their terms, prices, cancellation rules and customer service apply. Any questions or complaints about a booking should go to the provider.</p>
<p>Car rentals shown on our car rental page are provided by MY WAY Rent a Car (Kremasti, Rhodes). Your rental agreement, price, deposit and insurance terms are with MY WAY.</p>
<h2>3. Affiliate links and sponsored content</h2>
<p>Some links are affiliate links, and we may earn a commission if you book through them, at no extra cost to you. Sponsored posts or featured listings are labelled as such.</p>
<h2>4. Your safety</h2>
<p>Activities such as swimming, boat trips, diving, hiking and driving carry risks. Follow local rules, the instructions of providers and lifeguards, and your own judgement about your health and abilities.</p>
<h2>5. Liability</h2>
<p>To the extent permitted by law, we are not liable for any loss or damage arising from the use of the website, from reliance on its information, or from services provided by third parties. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>6. Content and photos</h2>
<p>The text and design of the website belong to Rhodes Travellers. Photos are used under their licences, with credits shown on each page. You may share links to our pages, but please don't copy substantial parts of the content without permission.</p>
<h2>7. Links to other websites</h2>
<p>We aren't responsible for the content, policies or availability of websites we link to.</p>
<h2>8. Governing law</h2>
<p>These terms are governed by the laws of the State of Israel, without affecting any mandatory consumer rights you have in your country of residence.</p>
<h2>9. Changes</h2>
<p>We may update these terms. The date at the top shows the latest version.</p>
""")

PAGES["accessibility"] = ("Accessibility statement", "Accessibility statement for rhodestravelers.com: standards we follow, adjustments made, known limitations and how to contact us.", """
<h1>Accessibility statement</h1>
<p class="upd">Last updated: %(upd)s</p>
<p>We want rhodestravelers.com to be usable by everyone, including people with disabilities. The website is designed to meet the Israeli Standard IS 5568, based on WCAG at level AA, and we work towards WCAG 2.1 level AA.</p>
<h2>What we have done</h2>
<ul>
<li>Full keyboard navigation with a visible focus indicator, and a "Skip to main content" link.</li>
<li>Logical headings and landmarks for screen readers; text alternatives for images; labelled buttons and fields.</li>
<li>Colour contrast in line with WCAG AA, and support for your system's dark mode.</li>
<li>Animations are switched off when your system asks for reduced motion.</li>
<li>Text can be enlarged to 200%% in the browser, and the layout adapts to phones.</li>
<li>Each page declares its language and direction, including right-to-left Hebrew.</li>
<li>An accessibility menu (the round button in the corner of the screen) for bigger text, high contrast, underlined links, a readable font and stopping animations. Settings are saved only in your browser.</li>
</ul>
<h2>Known limitations</h2>
<ul>
<li>The interactive island map is graphical. Its points can be used with a keyboard, and the same information is available as text through the area buttons next to the map.</li>
<li>Our in-depth guides are currently available in English only.</li>
<li>Booking links lead to third-party websites, whose accessibility we don't control.</li>
</ul>
<h2>Physical premises</h2>
<p>We don't have physical premises open to the public. All our services are provided through the website and by email.</p>
<h2>Contact</h2>
<p>If you come across an accessibility problem, or need information from the website in another format, email us at %(mail)s. Please tell us what the problem is, which page it was on and which browser or assistive technology you used, and we'll do our best to reply within a reasonable time.</p>
""")

HE_ACCESSIBILITY = ("הצהרת נגישות", "הצהרת הנגישות של rhodestravelers.com: התקן, ההתאמות שבוצעו, מגבלות ידועות ודרכי פנייה.", """
<h1>הצהרת נגישות</h1>
<p class="upd">עודכן לאחרונה: %(upd_he)s</p>
<p>אנו רואים חשיבות רבה בהנגשת האתר rhodestravelers.com לכלל הגולשים, ובכללם אנשים עם מוגבלות, ופועלים לאפשר שימוש נוח, שוויוני ומכבד בתכניו.</p>
<h2>רמת הנגישות</h2>
<p>האתר נבנה בהתאם להוראות תקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע"ג-2013, ולתקן הישראלי ת"י 5568, המבוסס על הנחיות WCAG ברמה AA. אנו פועלים להתאים את האתר גם להנחיות WCAG 2.1 ברמה AA.</p>
<h2>התאמות שבוצעו באתר</h2>
<ul>
<li>אפשרות לנווט בכל האתר באמצעות המקלדת, עם סימון ברור של הרכיב המסומן (פוקוס).</li>
<li>קישור "דילוג לתוכן הראשי" בראש כל עמוד.</li>
<li>מבנה כותרות היררכי ותגיות מבניות (header, nav, main, footer) לקוראי מסך.</li>
<li>טקסט חלופי לתמונות ותוויות לכפתורים ולשדות.</li>
<li>ניגודיות צבעים בהתאם להנחיות, ותמיכה במצב כהה של מערכת ההפעלה.</li>
<li>כיבוד הגדרת "הפחתת תנועה" במערכת ההפעלה: האנימציות מבוטלות.</li>
<li>הגדלת טקסט עד 200%% באמצעות הדפדפן בלי פגיעה בתוכן, ותצוגה מותאמת לטלפונים.</li>
<li>הגדרת שפה וכיווניות לכל עמוד, כולל תמיכה מלאה בעברית מימין לשמאל.</li>
<li>תפריט נגישות (הכפתור העגול בפינת המסך): הגדלת טקסט, ניגודיות גבוהה, הדגשת קישורים, גופן קריא ועצירת אנימציות. ההגדרות נשמרות בדפדפן בלבד.</li>
</ul>
<h2>מגבלות ידועות</h2>
<ul>
<li>המפה האינטראקטיבית של האי היא רכיב גרפי. ניתן להפעיל את הנקודות שבה גם במקלדת, ואותו מידע זמין גם כטקסט בכפתורי האזורים שלצד המפה.</li>
<li>המאמרים המעמיקים (Guides) זמינים כרגע באנגלית בלבד.</li>
<li>קישורי ההזמנה מובילים לאתרים של ספקים חיצוניים, שאינם בשליטתנו, ורמת הנגישות שלהם באחריותם.</li>
</ul>
<p>אם נתקלתם ברכיב שאינו נגיש, נשמח לדעת ולתקן.</p>
<h2>הסדרי נגישות במקום קבלת קהל</h2>
<p>לעסק אין מקום פיזי לקבלת קהל. כל השירות ניתן באתר ובדוא"ל.</p>
<h2>פניות בנושא נגישות</h2>
<p>אם נתקלתם בבעיית נגישות, או שאתם זקוקים למידע מהאתר בדרך אחרת, אפשר לפנות אלינו בדוא"ל: %(mail)s</p>
<p>כדי שנוכל לטפל בפנייה, נשמח לקבל תיאור של הבעיה, העמוד שבו נתקלתם בה, והדפדפן או הטכנולוגיה המסייעת שבהם השתמשתם. נשתדל להשיב לכל פנייה בתוך זמן סביר.</p>
""")


def build_legal(css, site, site_dir):
    urls = []
    for slug, (title, desc, body) in PAGES.items():
        html_body = '<main id="main"><div class="legal-page">%s</div></main>' % (body % {"upd": UPDATED, "upd_he": UPDATED_HE, "mail": MAIL})
        url = site + "/" + slug + "/"
        page = RA.page_shell(css + LEGAL_CSS, title + " | Rhodes Travellers", desc, url, "", html_body, "../")
        d = os.path.join(site_dir, slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
        urls.append(url)
    title, desc, body = HE_ACCESSIBILITY
    html_body = '<main id="main"><div class="legal-page">%s</div></main>' % (body % {"upd": UPDATED, "upd_he": UPDATED_HE, "mail": MAIL})
    url = site + "/he/accessibility/"
    page = RA.page_shell(css + LEGAL_CSS, title + " | Rhodes Travellers", desc, url, "", html_body, "../../")
    page = page.replace('<html lang="en" dir="ltr">', '<html lang="he" dir="rtl">', 1).replace('Skip to main content', 'דילוג לתוכן הראשי', 1)
    page = page.replace('href="../../accessibility/">Accessibility</a>', 'href="./">הצהרת נגישות</a>', 1)
    d = os.path.join(site_dir, "he", "accessibility")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    urls.append(url)
    return urls
