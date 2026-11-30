# Article format (read by build_rhodes.py)

Each article is one Markdown file: templates/articles/<slug>.md

First lines are front matter between --- lines:

---
title: Where to Stay in Rhodes: The Best Areas Compared
description: One or two sentences, max 155 characters, shown in Google results.
image: lindos.jpg
image_alt: Short description of the photo
updated: 2026-11-30
---

Allowed images (already on the site): lindos.jpg (Lindos from the sea), acropolis.jpg (Lindos Acropolis columns),
symi.jpg (Symi harbour houses), knights.jpg (Street of the Knights, Old Town), aqbay.jpg (Anthony Quinn Bay),
prasonisi.jpg (Prasonisi sandbar), mandraki.jpg (Mandraki harbour fort at night), tsambika.jpg (Tsambika beach aerial),
kallithea.jpg (Kallithea Springs), petaloudes.jpg (Valley of the Butterflies), walls.jpg (Old Town walls).

Body Markdown supported:
- `## Heading` and `### Subheading`
- paragraphs, blank line between them
- bullet lists with `- `, numbered lists with `1. `
- **bold**, *italic*, [link text](url)
- A blockquote line starting with `> ` is shown as a highlighted "Quick answer" box.
- Booking boxes, each on its own line:
  [[tours: <GetYourGuide search words> | <button text>]]
  [[hotels: <Area>, Rhodes, Greece | <button text>]]
  [[flights | <button text>]]
  [[transfer | <button text>]]
  [[esim | <button text>]]
- Internal links:
  - main planner sections: /rhodes/#when, /rhodes/#flights, /rhodes/#do, /rhodes/#guide, /rhodes/#plans, /rhodes/#stay, /rhodes/#faq
  - other articles: /rhodes/guides/<slug>/
- FAQ: end the article with `## FAQ` followed by `### Question?` and a one-paragraph answer under each.
