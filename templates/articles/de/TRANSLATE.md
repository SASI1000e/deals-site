# German translation brief (for templates/articles/de/<slug>.md)

Translate the English guide templates/articles/<slug>.md into natural, fluent German and save it as
templates/articles/de/<slug>.md (same file name). Readers are travellers from Germany, Austria and Switzerland
planning a holiday on Rhodes.

STYLE
- Natural modern German, like a good German travel magazine. Not word-for-word.
- Address readers with "du" (informal), consistent with the rest of the German site ("Probier eine andere ...").
- Keep facts EXACTLY: every number, price, date, distance, time, hotel name and rule must stay identical. Do not add,
  remove or invent facts. Use German number style (1.215 Meter, 0,5 Promille / g/l, €20 → 20 €, 08:30 Uhr is fine).
- Hotel, restaurant, winery, company and brand names stay as they are (Lindos Blu, MY WAY, Expedia, GetYourGuide,
  Wizz Air, Elysium, Rhodes Travellers).
- UK-specific remarks: where the English speaks to British readers (e.g. "flights from the UK", "UK school holidays",
  "UK and US visitors need an adapter", "Easter in the UK"), adapt them for German-speaking readers ONLY when the
  adapted statement is clearly true (e.g. Greece uses Type C/F sockets like Germany, so no adapter is needed;
  "Western Easter" instead of "Easter in the UK"). Otherwise make the sentence neutral (e.g. "flights from Europe").
  List every such change in your reply.

PLACE NAMES (use exactly these)
Rhodes = Rhodos; Rhodes Town = Rhodos-Stadt; Old Town = Altstadt; New Town = Neustadt; Lindos; Faliraki; Ialyssos;
Ixia; Kolymbia; Tsambika; Prasonisi; Kallithea; Anthony Quinn Bay = Anthony-Quinn-Bucht; Ladiko; Symi; Mandraki;
Kiotari; Lardos; Pefkos; Kamiros; Kamiros Skala; Monolithos; Kritinia; Embonas; Siana; Archangelos; Haraki = Charaki;
Afandou; Stegna; Gennadi; Kattavia; Apolakkia; Paradisi; Kremasti; Lachania; Vlicha Bay = Vlicha-Bucht;
St Paul's Bay = Paulsbucht (St. Paul's Bay); Navarone Bay = Navarone-Bucht; Traganou; Elli beach = Elli-Strand;
Akandia/Akantia = Akantia; Valley of the Butterflies (Petaloudes) = Tal der Schmetterlinge (Petaloudes);
Seven Springs = Sieben Quellen (Epta Piges); Acropolis of Lindos = Akropolis von Lindos;
Palace of the Grand Master = Großmeisterpalast; Street of the Knights = Ritterstraße; Monte Smith;
Filerimos; Halki = Chalki; Marmaris; Kos; Crete = Kreta; Athens = Athen; meltemi = Meltemi;
Knights of St John = Johanniter; Grand Master = Großmeister; Ottomans = Osmanen; Attavyros; Profitis Ilias.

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
6. Links: keep every URL exactly as it is; translate only the link text.
   EXCEPTION: links that point inside the same page (URL starting with "#", e.g. in the first column of a table)
   – remove the link and keep just the text.
7. The heading "## FAQ" must become exactly "## Häufige Fragen".
8. Don't add any new sections, notes or comments of your own.

When done, re-read each German file once and check: facts identical to the English, box/price/link syntax intact,
front matter keys intact.
