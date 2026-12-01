# Translating the partner pages

templates/places_i18n/en.json holds every English text on the partner pages (/places/...): the page frame (menu,
footer), the page labels, and the description of each partner business.

Write templates/places_i18n/<lang>.json with EXACTLY the same JSON structure and keys, with every string value
translated into that language. Lists keep the same length and order. Valid JSON, UTF-8.

- Natural, native-sounding copy for travellers; short where the English is short (buttons, labels).
- Keep facts exactly: times (10:00–23:30), numbers, "127,000"/"135,000" (use the language's number format),
  street names, phone numbers.
- Keep brand and business names unchanged: Rhodes Travellers, WE LOVE – Rhodes, El Greco, Rock Island, IXIA Beach,
  Da Romeo, Golden Fish, Facebook, Instagram, TikTok, Google.
- "name" is the language's own name for itself (e.g. Français, Italiano).
- "partner" is the short tag shown on each business ("Partner" label meaning a commercial partner).
- Place names: use the usual spelling in that language for Rhodes, Ialyssos, Ixia, Rhodes Town; otherwise keep Latin.
- Use the informal "you" where that's normal for travel sites in that language (e.g. German "du", Dutch "je",
  Swedish/Norwegian/Danish "du"); French "vous", Italian "tu" or "voi" is fine, Spanish "tú", Polish/Czech: polite
  plural or neutral forms are fine. Be consistent within a language.

## extra_<lang>.json
extra_en.json holds new labels (menu tab, categories, section headings, short highlight labels). Translate it into
extra_<lang>.json with exactly the same keys. Keep "{p}" and "{n}" placeholders unchanged. Highlights are short
chip labels (2–4 words). "nav" is a short menu tab label meaning "recommended places".
