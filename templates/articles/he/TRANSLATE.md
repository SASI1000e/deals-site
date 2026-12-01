# Hebrew translation brief (for templates/articles/he/<slug>.md)

Translate the English guide templates/articles/<slug>.md into natural, fluent Israeli Hebrew and save it as
templates/articles/he/<slug>.md (same file name). Readers are Israeli travellers planning a holiday in Rhodes.

STYLE
- Natural modern Hebrew, as a good Israeli travel magazine would write it. Not a word-for-word translation.
- Address readers in the plural, gender-neutral (אתם / תוכלו / כדאי לכם). Keep it friendly and clear.
- Keep facts EXACTLY: every number, price, date, distance, time, hotel name and rule must stay identical. Do not add,
  remove or invent facts. If something doesn't make sense in Hebrew, rephrase, but keep the meaning.
- Units: ק"מ, מטר, דקות, €. Keep "€20" style. Times like 08:30.
- Hotel, restaurant, winery, company and brand names stay in Latin letters (Lindos Blu, MY WAY, Expedia, GetYourGuide,
  Wizz Air, Elysium, Rhodes Travellers). Greek words with a well-known Hebrew form use Hebrew (סומה, ג'ירו, מלקוני).

PLACE NAMES (use exactly these)
Rhodes = רודוס; Rhodes Town = העיר רודוס; Old Town = העיר העתיקה; New Town = העיר החדשה; Lindos = לינדוס;
Faliraki = פאלירקי; Ialyssos = איאליסוס; Ixia = איקסיה; Kolymbia = קולימביה; Tsambika = צמביקה; Prasonisi = פרסוניסי;
Kallithea = קליתאה; Anthony Quinn Bay = מפרץ אנתוני קווין; Ladiko = לדיקו; Symi = סימי; Mandraki = מנדרקי;
Kiotari = קיוטרי; Lardos = לרדוס; Pefkos = פפקוס; Kamiros = קמירוס; Kamiros Skala = קמירוס סקאלה; Monolithos = מונוליתוס;
Kritinia = קריטיניה; Embonas = אמבונאס; Siana = סיאנה; Archangelos = ארכנגלוס; Haraki = חרקי; Afandou = אפנדו;
Stegna = סטגנה; Gennadi = גנאדי; Kattavia = קטביה; Apolakkia = אפולקיה; Paradisi = פרדיסי; Kremasti = קרמסטי;
Vlicha Bay = מפרץ וליחה; St Paul's Bay = מפרץ סנט פול; Navarone Bay = מפרץ נבארון; Traganou = טרגנו; Elli beach = חוף אלי;
Akandia/Akantia = אקנטיה; Valley of the Butterflies (Petaloudes) = עמק הפרפרים (פטאלודס); Seven Springs = שבעת המעיינות;
Acropolis of Lindos = האקרופוליס של לינדוס; Palace of the Grand Master = ארמון המאסטר הגדול; Street of the Knights = רחוב האבירים;
Monte Smith = מונטה סמית'; Filerimos = פילרימוס; Halki = חלקי; Marmaris = מרמריס; Kos = קוס; Crete = כרתים; Athens = אתונה;
meltemi = רוח המלטמי; Knights of St John = אבירי סנט ג'ון; Grand Master = המאסטר הגדול; Ottomans = העות'מאנים.
Other places: use the common Israeli spelling; add the English name in brackets the first time only if it helps.

FORMAT RULES (the site builder reads these, so they must be exact)
1. Front matter between the --- lines: translate `title`, `description` (max 155 characters) and `image_alt`.
   Keep `image` and `updated` exactly as they are.
2. Keep all Markdown structure: ## and ### headings, lists, **bold**, tables (same number of columns and rows), blank lines.
3. Quick-answer lines start with "> " – keep the "> ".
4. Booking boxes like `[[tours: Symi day trip from Rhodes | Compare Symi day trips]]`:
   keep the box type and the part BEFORE the "|" in English exactly as it is (it's a search term); translate only
   the button text after "|". Same for [[hotels: ... | ...]], [[transfer | ...]], [[flights | ...]], [[esim | ...]].
5. Table cells like `{{price: Lindos Blu Luxury Hotel, Lindos, Rhodes, Greece}}` stay EXACTLY as they are.
   Table cells that are just "Yes" or "No" stay "Yes"/"No" in English (the builder turns them into badges).
   Other table cells: translate.
6. Links: keep every URL exactly as it is; translate only the link text. Example:
   [rental cars](/rhodes/car-rental/) -> [רכב שכור](/rhodes/car-rental/)
   EXCEPTION: links that point inside the same page (URL starting with "#", e.g. in the first column of a table)
   – remove the link and keep just the text (e.g. "[Lindos Blu](#lindos-blu-...)" -> "Lindos Blu").
7. The heading "## FAQ" must become exactly "## שאלות נפוצות".
8. Don't add any new sections, notes or comments of your own.

When done, re-read each Hebrew file once and check: facts identical to the English, box/price/link syntax intact,
front matter keys intact.
