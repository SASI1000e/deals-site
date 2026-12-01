# Translating the MY WAY car rental page

strings_en.json is a JSON list of every visible text on the car rental page (templates/myway_home.html),
including button labels, image alt texts, car details ("5 seats", "1× large + 2× cabin bag") and the page title.

Produce templates/myway_i18n/<lang>.json: a JSON OBJECT mapping EVERY English string (exact, as the key) to its translation.
- Include every string from strings_en.json, in the same order. Valid JSON, UTF-8, no comments.
- This is a sales page for MY WAY Rent a Car, a local car rental company on Rhodes. Write natural, persuasive,
  native-sounding copy, not word-for-word. Keep it short where the English is short (buttons, labels, pills).
- Keep facts exactly: numbers, prices (€35), "70+", "4.8", "24/7", phone numbers, seat counts, bag counts.
- Keep brand and product names as they are: MY WAY, MY WAY Rent a Car, Rhodes Travellers, WhatsApp, Google,
  car models (Toyota Yaris Cross...), RHO.
- Customer reviews (quoted text with a reviewer name nearby) must be translated faithfully, keeping the
  quotation marks; don't improve them. Reviewer names stay unchanged.
- Symbols like ↓ ↗ · × stay where they are.
- If a string is only a code, a name or a number, map it to itself.
- Place names: Hebrew – רודוס, שדה התעופה של רודוס, נמל רודוס, קרמסטי, לינדוס, פאלירקי. German – Rhodos, Flughafen Rhodos,
  Hafen von Rhodos, Kremasti, Lindos, Faliraki.
- Hebrew: address the reader in plural, gender-neutral (אתם). German: use "du", like the rest of the German site.
