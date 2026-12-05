/* Kapetan Nikos – the Rhodes Travellers guide. Plain script, no third-party service.
   Answers come from the list below (the "knowledge page"); links are our partner links. */
(function () {
"use strict";
var STR = {
en: {
  b1: "Yassou! I'm Kapetan Nikos.", b2: "Need a plan for Rhodes? Ask me.", op: "Chat with Kapetan Nikos, your Rhodes guide", sub: "Your Rhodes guide · answers in seconds", cl: "Close", ph: "Ask Kapetan Nikos anything…", snd: "Send",
  fine: "Some links are partner links: we may earn a commission at no extra cost to you.",
  gh: "Yassou, welcome aboard!", gt: "I'm Kapetan Nikos. I've sailed around Rhodes all my life. Ask me anything – or let me plan your days for you.",
  pb: "Plan my trip", ab: "I have a question", ag: "Go ahead – type it below, or tap a topic.",
  plh: "Let's plan your trip", qd: "How long are you staying?", dd: ["1–2 days", "3–4 days", "5–7 days", "A week or more"],
  ql: "Lovely. What do you love? Pick as many as you like.", lv: ["Beaches", "History", "Boat trips", "Nature", "Food", "Nightlife", "Kids"], dn: "Done", spr: "Surprise me",
  qc: "Will you have a car?", y: "Yes", n: "No", mb: "Not sure yet",
  pt: "Your {n}-day Rhodes plan", ps: "Tap any card to book or read more.", dy: "Day",
  eh: "To make it easy", cy: "Book your car early – July and August sell out.", cm: "For the south and the west coast a car is much easier. Ask us on WhatsApp – no commitment.", cn: "No car? Tours and a transfer cover everything above.", bs: "Best base for you: {a}.",
  hu: "Want a real person to check it? Send the plan to us on WhatsApp.", uk: "I don't know that one yet – but our community does. Or pick a topic below.",
  kT: "Tour", kG: "Guide", kH: "Hotels", kW: "WhatsApp", kP: "Our partners", kX: "Transfer", kE: "eSIM", kC: "Community",
  rc: "Rent a car – message us on WhatsApp", pr: "Restaurants & bars we recommend", tr: "Airport transfer to your hotel", es: "Greece eSIM – internet from landing", fb: "Ask the Rhodes Travellers Facebook group", wm: "Message us on WhatsApp", sp2: "Send my plan to Rhodes Travellers", hi: "Hotels in {a}", fh: "Find a hotel in Rhodes",
  town: "Rhodes Town", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "The best beaches in Rhodes", "g_rhodes-boat-trips": "Boat trips from Rhodes", "g_driving-and-parking-in-rhodes": "Driving & parking in Rhodes", "g_rhodes-scenic-drives": "The most beautiful drives", "g_rhodes-old-town-guide": "Rhodes Old Town guide", "g_lindos-guide": "Lindos guide", "g_where-to-stay-in-rhodes": "Where to stay in Rhodes", "g_rhodes-all-inclusive-hotels": "All-inclusive hotels", "g_rhodes-with-kids": "Rhodes with kids", "g_rhodes-hotels-with-water-parks": "Hotels with water parks", "g_rhodes-nightlife": "Rhodes nightlife", "g_rhodes-airport-car-rental": "Car rental at Rhodes airport", "g_best-time-to-visit-rhodes": "The best time to visit", "g_rhodes-on-a-budget": "Rhodes on a budget", "g_shopping-in-rhodes": "Shopping in Rhodes", "g_hidden-places-in-rhodes": "Hidden places in Rhodes", "g_symi-day-trip-from-rhodes": "Symi day trip guide", "g_rhodes-private-boat-hire": "Private boat hire",
  t_beach: "Boat trip with swimming stops", t_symi: "Symi day trip", t_lindosb: "Boat trip to Lindos", t_sunset: "Sunset cruise", t_walk: "Old Town walking tour", t_water: "Water park tickets", t_butter: "Valley of the Butterflies tour", t_jeep: "Jeep safari", t_dive: "Scuba diving",
  h_beach: "Best beaches", x_beach: "For clear water go east: Anthony Quinn Bay, Tsambika and St Paul's Bay in Lindos. For wind and waves, Prasonisi in the far south.",
  h_boat: "Boat trips", x_boat: "The classic is a day cruise to Symi. Lindos by boat and a sunset cruise are great too – or hire a private boat.",
  h_car: "Rent a car", x_car: "A car is the easiest way to see the south and the west coast. Message us on WhatsApp with your dates and we'll send options.",
  h_old: "Old Town", x_old: "Start at the Street of the Knights and the Palace of the Grand Master, then get lost in the lanes. Go early or at sunset – it's cooler and quieter.",
  h_lindos: "Lindos", x_lindos: "Climb to the Acropolis in the morning before the heat, then swim in St Paul's Bay. Drive (about an hour) or go by boat.",
  h_stay: "Where to stay", x_stay: "Rhodes Town for history and restaurants, Faliraki for nightlife, Lindos for romance, Kolymbia and Ixia for quieter beaches.",
  h_kids: "With kids", x_kids: "Shallow sandy beaches like Tsambika, the water park in Faliraki and a boat day are the winners with children.",
  h_night: "Nightlife", x_night: "Faliraki is the party town; the Old Town and Mandraki have relaxed bars. Our partner bars are on the Recommended page.",
  h_food: "Where to eat", x_food: "Here are the restaurants and beach bars we work with – with photos, opening hours and directions.",
  h_air: "Airport", x_air: "Pick up a car at the airport, or book a transfer straight to your hotel.",
  h_when: "Best time to visit", x_when: "June and September are the sweet spot: warm sea, fewer crowds. July and August are hot and busy.",
  h_budget: "Rhodes on a budget", x_budget: "Free beaches, the Old Town on foot and local tavernas keep it cheap.",
  h_shop: "Shopping", x_shop: "The new town around Mandraki has the big brands; the Old Town is for souvenirs and leather.",
  h_sim: "Internet", x_sim: "An eSIM gets you online the moment you land.",
  h_hidden: "Hidden Rhodes", x_hidden: "Butterfly Valley, Monolithos castle and the villages of the west coast are where the locals go.",
  p_old_h: "Rhodes Old Town & Mandraki", p_old_t: "The Street of the Knights, the Grand Master's Palace and dinner inside the walls.",
  p_lindos_h: "Lindos & St Paul's Bay", p_lindos_t: "The Acropolis in the morning, a swim in St Paul's Bay after.",
  p_east_h: "East coast beaches", p_east_t: "Kallithea Springs, Anthony Quinn Bay and Tsambika: swim, snorkel, repeat.",
  p_symi_h: "Day cruise to Symi", p_symi_t: "Pastel houses, a quiet harbour and a long lunch by the water.",
  p_south_h: "The wild south & Prasonisi", p_south_t: "Where two seas meet – kitesurfers, dunes and empty beaches.",
  p_sunset_h: "Sunset cruise", p_sunset_t: "An easy evening at sea with a drink in hand.",
  p_west_h: "West coast & Butterfly Valley", p_west_t: "A shady valley walk, ancient Kamiros and Monolithos castle at sunset.",
  p_night_h: "Faliraki nights", p_night_t: "Beach by day, bars and clubs by night.",
  p_kids_h: "Water park day", p_kids_t: "Slides for the kids, shade for the grown-ups.",
  p_dive_h: "Snorkel or scuba", p_dive_t: "Try diving in the clear water off Kallithea."
},
he: {
  b1: "יאסו! אני קפטן ניקוס.", b2: "צריכים תוכנית לרודוס? תשאלו אותי.", op: "צ'אט עם קפטן ניקוס, המדריך שלכם ברודוס", sub: "המדריך שלכם ברודוס · עונה תוך שניות", cl: "סגירה", ph: "שאלו את קפטן ניקוס כל דבר…", snd: "שליחה",
  fine: "חלק מהקישורים הם קישורי שותפים: ייתכן שנקבל עמלה, בלי עלות נוספת עבורכם.",
  gh: "יאסו, ברוכים הבאים לסיפון!", gt: "אני קפטן ניקוס, ושטתי סביב רודוס כל חיי. שאלו אותי כל דבר – או שאתכנן לכם את הימים.",
  pb: "תכנן לי טיול", ab: "יש לי שאלה", ag: "בבקשה – כתבו למטה, או בחרו נושא.",
  plh: "בואו נתכנן את הטיול", qd: "כמה זמן אתם נשארים?", dd: ["1–2 ימים", "3–4 ימים", "5–7 ימים", "שבוע או יותר"],
  ql: "נהדר. מה אתם אוהבים? אפשר לבחור כמה שרוצים.", lv: ["חופים", "היסטוריה", "שייט", "טבע", "אוכל", "חיי לילה", "ילדים"], dn: "סיימתי", spr: "תפתיע אותי",
  qc: "יהיה לכם רכב?", y: "כן", n: "לא", mb: "עוד לא בטוחים",
  pt: "תוכנית של {n} ימים ברודוס", ps: "לחצו על כרטיס כדי להזמין או לקרוא עוד.", dy: "יום",
  eh: "כדי שיהיה קל", cy: "הזמינו רכב מוקדם – ביולי ובאוגוסט נגמרים הרכבים.", cm: "לדרום ולחוף המערבי הרבה יותר נוח עם רכב. שאלו אותנו בוואטסאפ – בלי התחייבות.", cn: "בלי רכב? הסיורים והסעה מהשדה מכסים את כל מה שלמעלה.", bs: "המקום הכי טוב ללון בשבילכם: {a}.",
  hu: "רוצים שמישהו אמיתי יעבור על זה? שלחו לנו את התוכנית בוואטסאפ.", uk: "את זה אני עוד לא יודע – אבל הקהילה שלנו כן. או בחרו נושא למטה.",
  kT: "סיור", kG: "מדריך", kH: "מלונות", kW: "וואטסאפ", kP: "השותפים שלנו", kX: "הסעה", kE: "eSIM", kC: "קהילה",
  rc: "השכרת רכב – כתבו לנו בוואטסאפ", pr: "מסעדות וברים שאנחנו ממליצים עליהם", tr: "הסעה משדה התעופה למלון", es: "eSIM ליוון – אינטרנט מהנחיתה", fb: "שאלו בקבוצת הפייסבוק Rhodes Travellers", wm: "כתבו לנו בוואטסאפ", sp2: "שלחו את התוכנית ל-Rhodes Travellers", hi: "מלונות באזור {a}", fh: "חיפוש מלון ברודוס",
  town: "העיר רודוס", faliraki: "פאליראקי", kolymbia: "קולימביה", lindos: "לינדוס",
  "g_best-beaches-in-rhodes": "החופים הכי יפים ברודוס", "g_rhodes-boat-trips": "שייט מרודוס", "g_driving-and-parking-in-rhodes": "נהיגה וחניה ברודוס", "g_rhodes-scenic-drives": "המסלולים היפים לנסיעה", "g_rhodes-old-town-guide": "מדריך לעיר העתיקה", "g_lindos-guide": "מדריך ללינדוס", "g_where-to-stay-in-rhodes": "איפה לישון ברודוס", "g_rhodes-all-inclusive-hotels": "מלונות הכול כלול", "g_rhodes-with-kids": "רודוס עם ילדים", "g_rhodes-hotels-with-water-parks": "מלונות עם פארק מים", "g_rhodes-nightlife": "חיי הלילה ברודוס", "g_rhodes-airport-car-rental": "השכרת רכב בשדה התעופה", "g_best-time-to-visit-rhodes": "מתי הכי כדאי לבוא", "g_rhodes-on-a-budget": "רודוס בתקציב", "g_shopping-in-rhodes": "קניות ברודוס", "g_hidden-places-in-rhodes": "מקומות נסתרים ברודוס", "g_symi-day-trip-from-rhodes": "מדריך לטיול יום לסימי", "g_rhodes-private-boat-hire": "השכרת סירה פרטית",
  t_beach: "שייט עם עצירות לשחייה", t_symi: "טיול יום לסימי", t_lindosb: "שייט ללינדוס", t_sunset: "שייט שקיעה", t_walk: "סיור רגלי בעיר העתיקה", t_water: "כרטיסים לפארק המים", t_butter: "סיור לעמק הפרפרים", t_jeep: "ספארי ג'יפים", t_dive: "צלילה",
  h_beach: "החופים הכי יפים", x_beach: "למים צלולים סעו מזרחה: מפרץ אנתוני קווין, צמביקה ומפרץ פאולוס הקדוש בלינדוס. לרוח ולגלים – פרסוניסי בדרום הרחוק.",
  h_boat: "שייט", x_boat: "הקלאסיקה היא שייט יום לסימי. גם שייט ללינדוס ושייט שקיעה מעולים – או השכירו סירה פרטית.",
  h_car: "השכרת רכב", x_car: "עם רכב הכי קל לראות את הדרום ואת החוף המערבי. שלחו לנו בוואטסאפ את התאריכים ונשלח אפשרויות.",
  h_old: "העיר העתיקה", x_old: "התחילו ברחוב האבירים ובארמון המאסטר הגדול, ואז תלכו לאיבוד בסמטאות. בואו מוקדם או בשקיעה – קריר ושקט יותר.",
  h_lindos: "לינדוס", x_lindos: "עלו לאקרופוליס בבוקר לפני החום, ואחר כך שחו במפרץ פאולוס הקדוש. אפשר לנסוע ברכב (בערך שעה) או בשייט.",
  h_stay: "איפה לישון", x_stay: "העיר רודוס להיסטוריה ומסעדות, פאליראקי לחיי לילה, לינדוס לרומנטיקה, קולימביה ואיקסיה לחופים שקטים.",
  h_kids: "עם ילדים", x_kids: "חופי חול רדודים כמו צמביקה, פארק המים בפאליראקי ויום שייט – הכי מצליחים עם ילדים.",
  h_night: "חיי לילה", x_night: "פאליראקי היא עיר המסיבות; בעיר העתיקה ובמנדראקי יש ברים רגועים. הברים השותפים שלנו בעמוד ההמלצות.",
  h_food: "איפה לאכול", x_food: "אלה המסעדות וברי החוף שאנחנו עובדים איתם – עם תמונות, שעות פתיחה והוראות הגעה.",
  h_air: "שדה התעופה", x_air: "קחו רכב בשדה התעופה, או הזמינו הסעה ישר למלון.",
  h_when: "מתי הכי כדאי", x_when: "יוני וספטמבר הם הזמן הכי טוב: ים חם ופחות עומס. יולי ואוגוסט חמים ועמוסים.",
  h_budget: "רודוס בתקציב", x_budget: "חופים בחינם, העיר העתיקה ברגל וטברנות מקומיות שומרים על זה זול.",
  h_shop: "קניות", x_shop: "בעיר החדשה ליד מנדראקי יש את המותגים הגדולים; העיר העתיקה – למזכרות ולעור.",
  h_sim: "אינטרנט", x_sim: "עם eSIM אתם מחוברים מהרגע שנחתתם.",
  h_hidden: "רודוס הנסתרת", x_hidden: "עמק הפרפרים, מבצר מונוליתוס והכפרים של החוף המערבי – לשם הולכים המקומיים.",
  p_old_h: "העיר העתיקה ומנדראקי", p_old_t: "רחוב האבירים, ארמון המאסטר הגדול וארוחת ערב בין החומות.",
  p_lindos_h: "לינדוס ומפרץ פאולוס הקדוש", p_lindos_t: "האקרופוליס בבוקר, ואחר כך שחייה במפרץ.",
  p_east_h: "חופי החוף המזרחי", p_east_t: "מעיינות קליתאה, מפרץ אנתוני קווין וצמביקה: שחייה, שנורקל, וחוזר חלילה.",
  p_symi_h: "שייט יום לסימי", p_symi_t: "בתים בצבעי פסטל, נמל שקט וארוחת צהריים ארוכה על המים.",
  p_south_h: "הדרום הפראי ופרסוניסי", p_south_t: "המקום שבו נפגשים שני ימים – גולשי עפיפונים, דיונות וחופים ריקים.",
  p_sunset_h: "שייט שקיעה", p_sunset_t: "ערב רגוע בים עם משקה ביד.",
  p_west_h: "החוף המערבי ועמק הפרפרים", p_west_t: "הליכה בעמק מוצל, קמירוס העתיקה ומבצר מונוליתוס בשקיעה.",
  p_night_h: "לילות בפאליראקי", p_night_t: "חוף ביום, ברים ומועדונים בלילה.",
  p_kids_h: "יום בפארק המים", p_kids_t: "מגלשות לילדים, צל להורים.",
  p_dive_h: "שנורקל או צלילה", p_dive_t: "נסו צלילה במים הצלולים של קליתאה.",
  kw: { plan: "תוכנית|מסלול|ימים|שבוע|לתכנן", beach: "חוף|חופים|לשחות|שנורקל", boat: "שייט|סירה|סימי|יאכטה", car: "רכב|השכרה|לנהוג|נהיגה|חניה|קטנוע|ג'יפ", old: "עתיקה|אבירים|ארמון|היסטוריה|חומות|מוזיאון", lindos: "לינדוס|אקרופוליס", stay: "מלון|מלונות|לישון|לינה|אזור|הכול כלול", kids: "ילד|ילדים|משפחה|תינוק|פארק מים", night: "לילה|ברים|מועדון|מסיבה|לשתות", food: "אוכל|לאכול|מסעדה|ארוחה|טברנה|סושי|דגים", air: "שדה|תעופה|הסעה|מונית|טיסה|נחיתה", when: "מתי|מזג|חודש|עונה|גשם", budget: "זול|תקציב|כסף|מחיר|עולה", shop: "קניות|זארה|קניון|מזכרות|לקנות", sim: "אינטרנט|סים|וויפיי|גלישה|רומינג", hidden: "נסתר|סודי|שקט|מקומיים" }
},
de: {
  b1: "Yassou! Ich bin Kapetan Nikos.", b2: "Brauchst du einen Plan für Rhodos? Frag mich.", op: "Chat mit Kapetan Nikos, deinem Rhodos-Guide", sub: "Dein Rhodos-Guide · antwortet in Sekunden", cl: "Schließen", ph: "Frag Kapetan Nikos, was du willst…", snd: "Senden",
  fine: "Einige Links sind Partnerlinks: Wir erhalten eventuell eine Provision, für dich ohne Mehrkosten.",
  gh: "Yassou, willkommen an Bord!", gt: "Ich bin Kapetan Nikos und segle mein ganzes Leben um Rhodos. Frag mich alles – oder lass mich deine Tage planen.",
  pb: "Plan meine Reise", ab: "Ich habe eine Frage", ag: "Nur zu – schreib unten oder tippe auf ein Thema.",
  plh: "Planen wir deine Reise", qd: "Wie lange bleibst du?", dd: ["1–2 Tage", "3–4 Tage", "5–7 Tage", "Eine Woche oder länger"],
  ql: "Schön. Was magst du? Wähle so viel du willst.", lv: ["Strände", "Geschichte", "Bootstouren", "Natur", "Essen", "Nachtleben", "Kinder"], dn: "Fertig", spr: "Überrasch mich",
  qc: "Hast du ein Auto?", y: "Ja", n: "Nein", mb: "Noch unsicher",
  pt: "Dein {n}-Tage-Plan für Rhodos", ps: "Tippe auf eine Karte, um zu buchen oder mehr zu lesen.", dy: "Tag",
  eh: "Damit es einfach wird", cy: "Buch dein Auto früh – im Juli und August ist alles weg.", cm: "Für den Süden und die Westküste ist ein Auto viel einfacher. Frag uns auf WhatsApp – unverbindlich.", cn: "Kein Auto? Touren und ein Transfer decken alles oben ab.", bs: "Die beste Unterkunftsgegend für dich: {a}.",
  hu: "Soll ein echter Mensch drüberschauen? Schick uns den Plan auf WhatsApp.", uk: "Das weiß ich noch nicht – aber unsere Community. Oder wähle unten ein Thema.",
  kT: "Tour", kG: "Ratgeber", kH: "Hotels", kW: "WhatsApp", kP: "Unsere Partner", kX: "Transfer", kE: "eSIM", kC: "Community",
  rc: "Mietwagen – schreib uns auf WhatsApp", pr: "Restaurants & Bars, die wir empfehlen", tr: "Flughafentransfer zum Hotel", es: "eSIM für Griechenland – Internet ab der Landung", fb: "Frag die Facebook-Gruppe Rhodes Travellers", wm: "Schreib uns auf WhatsApp", sp2: "Plan an Rhodes Travellers schicken", hi: "Hotels in {a}", fh: "Hotel auf Rhodos finden",
  town: "Rhodos-Stadt", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "Die schönsten Strände auf Rhodos", "g_rhodes-boat-trips": "Bootsausflüge ab Rhodos", "g_driving-and-parking-in-rhodes": "Autofahren & Parken auf Rhodos", "g_rhodes-scenic-drives": "Die schönsten Strecken", "g_rhodes-old-town-guide": "Altstadt von Rhodos", "g_lindos-guide": "Lindos-Ratgeber", "g_where-to-stay-in-rhodes": "Wo man auf Rhodos wohnt", "g_rhodes-all-inclusive-hotels": "All-inclusive-Hotels", "g_rhodes-with-kids": "Rhodos mit Kindern", "g_rhodes-hotels-with-water-parks": "Hotels mit Wasserpark", "g_rhodes-nightlife": "Nachtleben auf Rhodos", "g_rhodes-airport-car-rental": "Mietwagen am Flughafen", "g_best-time-to-visit-rhodes": "Die beste Reisezeit", "g_rhodes-on-a-budget": "Rhodos günstig", "g_shopping-in-rhodes": "Shopping auf Rhodos", "g_hidden-places-in-rhodes": "Versteckte Orte auf Rhodos", "g_symi-day-trip-from-rhodes": "Tagesausflug nach Symi", "g_rhodes-private-boat-hire": "Privatboot mieten",
  t_beach: "Bootstour mit Badestopps", t_symi: "Tagesausflug nach Symi", t_lindosb: "Bootstour nach Lindos", t_sunset: "Sonnenuntergangsfahrt", t_walk: "Altstadt-Rundgang", t_water: "Wasserpark-Tickets", t_butter: "Tour ins Tal der Schmetterlinge", t_jeep: "Jeep-Safari", t_dive: "Tauchen",
  h_beach: "Die schönsten Strände", x_beach: "Für klares Wasser fahr in den Osten: Anthony Quinn Bay, Tsambika und die Paulusbucht in Lindos. Für Wind und Wellen: Prasonisi ganz im Süden.",
  h_boat: "Bootstouren", x_boat: "Der Klassiker ist ein Tagesausflug nach Symi. Lindos per Boot und eine Sonnenuntergangsfahrt sind auch toll – oder miete ein Privatboot.",
  h_car: "Mietwagen", x_car: "Mit dem Auto siehst du den Süden und die Westküste am einfachsten. Schick uns deine Daten auf WhatsApp, wir senden dir Angebote.",
  h_old: "Altstadt", x_old: "Starte in der Ritterstraße und am Großmeisterpalast, dann verlier dich in den Gassen. Komm früh oder zum Sonnenuntergang – kühler und ruhiger.",
  h_lindos: "Lindos", x_lindos: "Steig morgens vor der Hitze zur Akropolis hinauf und bade danach in der Paulusbucht. Mit dem Auto (etwa eine Stunde) oder per Boot.",
  h_stay: "Wo wohnen", x_stay: "Rhodos-Stadt für Geschichte und Restaurants, Faliraki für Nachtleben, Lindos für Romantik, Kolymbia und Ixia für ruhigere Strände.",
  h_kids: "Mit Kindern", x_kids: "Flache Sandstrände wie Tsambika, der Wasserpark in Faliraki und ein Bootstag kommen bei Kindern am besten an.",
  h_night: "Nachtleben", x_night: "Faliraki ist die Partystadt; in der Altstadt und am Mandraki gibt es entspannte Bars. Unsere Partnerbars stehen auf der Empfehlungsseite.",
  h_food: "Essen gehen", x_food: "Hier sind die Restaurants und Beach Bars, mit denen wir arbeiten – mit Fotos, Öffnungszeiten und Anfahrt.",
  h_air: "Flughafen", x_air: "Hol dir am Flughafen ein Auto oder buch einen Transfer direkt zum Hotel.",
  h_when: "Beste Reisezeit", x_when: "Juni und September sind ideal: warmes Meer, weniger Trubel. Juli und August sind heiß und voll.",
  h_budget: "Rhodos günstig", x_budget: "Kostenlose Strände, die Altstadt zu Fuß und einheimische Tavernen halten es günstig.",
  h_shop: "Shopping", x_shop: "In der Neustadt rund um den Mandraki gibt es die großen Marken; die Altstadt ist für Souvenirs und Leder.",
  h_sim: "Internet", x_sim: "Mit einer eSIM bist du ab der Landung online.",
  h_hidden: "Verstecktes Rhodos", x_hidden: "Das Tal der Schmetterlinge, die Burg Monolithos und die Dörfer der Westküste – dort sind die Einheimischen.",
  p_old_h: "Altstadt & Mandraki", p_old_t: "Ritterstraße, Großmeisterpalast und Abendessen innerhalb der Mauern.",
  p_lindos_h: "Lindos & Paulusbucht", p_lindos_t: "Morgens die Akropolis, danach baden in der Paulusbucht.",
  p_east_h: "Strände der Ostküste", p_east_t: "Kallithea-Quellen, Anthony Quinn Bay und Tsambika: schwimmen, schnorcheln, wiederholen.",
  p_symi_h: "Tagesausflug nach Symi", p_symi_t: "Pastellfarbene Häuser, ein ruhiger Hafen und ein langes Mittagessen am Wasser.",
  p_south_h: "Der wilde Süden & Prasonisi", p_south_t: "Wo zwei Meere sich treffen – Kitesurfer, Dünen und leere Strände.",
  p_sunset_h: "Sonnenuntergangsfahrt", p_sunset_t: "Ein entspannter Abend auf dem Meer mit einem Drink in der Hand.",
  p_west_h: "Westküste & Tal der Schmetterlinge", p_west_t: "Ein schattiger Talweg, das antike Kamiros und die Burg Monolithos bei Sonnenuntergang.",
  p_night_h: "Nächte in Faliraki", p_night_t: "Tagsüber Strand, nachts Bars und Clubs.",
  p_kids_h: "Tag im Wasserpark", p_kids_t: "Rutschen für die Kinder, Schatten für die Großen.",
  p_dive_h: "Schnorcheln oder Tauchen", p_dive_t: "Probier Tauchen im klaren Wasser vor Kallithea.",
  kw: { plan: "plan|reiseplan|tage|woche|route", beach: "strand|strände|baden|schwimm|bucht", boat: "boot|schiff|kreuzfahrt|insel|segeln", car: "auto|mietwagen|miete|fahren|parken|roller", old: "altstadt|ritter|burg|geschichte|palast|mauer", lindos: "lindos|akropolis", stay: "hotel|unterkunft|wohnen|übernacht|gegend", kids: "kind|familie|baby|wasserpark", night: "nacht|bar|club|party|feiern", food: "essen|restaurant|abendessen|mittag|taverne|fisch", air: "flughafen|transfer|taxi|ankunft|flug", when: "wann|wetter|monat|saison|heiß|regen", budget: "günstig|billig|budget|geld|preis|kosten", shop: "einkauf|shopping|souvenir|kaufen", sim: "internet|wlan|daten|roaming", hidden: "versteckt|geheim|ruhig|einheimisch" }
},
fr: {
  b1: "Yassou ! Je suis Kapetan Nikos.", b2: "Besoin d'un plan pour Rhodes ? Demandez-moi.", op: "Discuter avec Kapetan Nikos, votre guide à Rhodes", sub: "Votre guide à Rhodes · répond en quelques secondes", cl: "Fermer", ph: "Posez votre question à Kapetan Nikos…", snd: "Envoyer",
  fine: "Certains liens sont des liens partenaires : nous pouvons toucher une commission, sans frais pour vous.",
  gh: "Yassou, bienvenue à bord !", gt: "Je suis Kapetan Nikos, j'ai navigué autour de Rhodes toute ma vie. Posez-moi vos questions – ou laissez-moi planifier vos journées.",
  pb: "Planifier mon voyage", ab: "J'ai une question", ag: "Allez-y – écrivez ci-dessous ou choisissez un sujet.",
  plh: "Planifions votre voyage", qd: "Combien de temps restez-vous ?", dd: ["1–2 jours", "3–4 jours", "5–7 jours", "Une semaine ou plus"],
  ql: "Parfait. Qu'aimez-vous ? Choisissez autant que vous voulez.", lv: ["Plages", "Histoire", "Excursions en bateau", "Nature", "Gastronomie", "Vie nocturne", "Enfants"], dn: "Terminé", spr: "Surprenez-moi",
  qc: "Aurez-vous une voiture ?", y: "Oui", n: "Non", mb: "Pas encore sûr",
  pt: "Votre plan de {n} jours à Rhodes", ps: "Touchez une carte pour réserver ou en savoir plus.", dy: "Jour",
  eh: "Pour vous simplifier la vie", cy: "Réservez votre voiture tôt – en juillet et août, tout part.", cm: "Pour le sud et la côte ouest, une voiture est bien plus pratique. Demandez-nous sur WhatsApp – sans engagement.", cn: "Pas de voiture ? Les excursions et un transfert couvrent tout ce qui précède.", bs: "Le meilleur endroit où loger pour vous : {a}.",
  hu: "Vous voulez qu'une vraie personne vérifie ? Envoyez-nous le plan sur WhatsApp.", uk: "Je ne le sais pas encore – mais notre communauté, oui. Ou choisissez un sujet ci-dessous.",
  kT: "Excursion", kG: "Guide", kH: "Hôtels", kW: "WhatsApp", kP: "Nos partenaires", kX: "Transfert", kE: "eSIM", kC: "Communauté",
  rc: "Louer une voiture – écrivez-nous sur WhatsApp", pr: "Restaurants et bars que nous recommandons", tr: "Transfert de l'aéroport à l'hôtel", es: "eSIM Grèce – internet dès l'atterrissage", fb: "Demandez au groupe Facebook Rhodes Travellers", wm: "Écrivez-nous sur WhatsApp", sp2: "Envoyer mon plan à Rhodes Travellers", hi: "Hôtels à {a}", fh: "Trouver un hôtel à Rhodes",
  town: "Rhodes-ville", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "Les plus belles plages de Rhodes", "g_rhodes-boat-trips": "Excursions en bateau", "g_driving-and-parking-in-rhodes": "Conduire et se garer à Rhodes", "g_rhodes-scenic-drives": "Les plus belles routes", "g_rhodes-old-town-guide": "La vieille ville de Rhodes", "g_lindos-guide": "Guide de Lindos", "g_where-to-stay-in-rhodes": "Où loger à Rhodes", "g_rhodes-all-inclusive-hotels": "Hôtels tout compris", "g_rhodes-with-kids": "Rhodes en famille", "g_rhodes-hotels-with-water-parks": "Hôtels avec parc aquatique", "g_rhodes-nightlife": "La vie nocturne à Rhodes", "g_rhodes-airport-car-rental": "Location de voiture à l'aéroport", "g_best-time-to-visit-rhodes": "La meilleure période", "g_rhodes-on-a-budget": "Rhodes petit budget", "g_shopping-in-rhodes": "Shopping à Rhodes", "g_hidden-places-in-rhodes": "Lieux secrets de Rhodes", "g_symi-day-trip-from-rhodes": "Journée à Symi", "g_rhodes-private-boat-hire": "Location de bateau privé",
  t_beach: "Bateau avec arrêts baignade", t_symi: "Journée à Symi", t_lindosb: "Bateau pour Lindos", t_sunset: "Croisière au coucher du soleil", t_walk: "Visite à pied de la vieille ville", t_water: "Billets pour le parc aquatique", t_butter: "Excursion à la Vallée des Papillons", t_jeep: "Safari en jeep", t_dive: "Plongée",
  h_beach: "Les plus belles plages", x_beach: "Pour une eau limpide, allez à l'est : Anthony Quinn Bay, Tsambika et la baie Saint-Paul à Lindos. Pour le vent et les vagues : Prasonisi, tout au sud.",
  h_boat: "Excursions en bateau", x_boat: "Le grand classique est la journée à Symi. Lindos en bateau et une croisière au coucher du soleil sont super aussi – ou louez un bateau privé.",
  h_car: "Louer une voiture", x_car: "La voiture est le plus simple pour découvrir le sud et la côte ouest. Envoyez-nous vos dates sur WhatsApp et nous vous proposerons des options.",
  h_old: "Vieille ville", x_old: "Commencez par la rue des Chevaliers et le palais des Grands Maîtres, puis perdez-vous dans les ruelles. Venez tôt ou au coucher du soleil – plus frais et plus calme.",
  h_lindos: "Lindos", x_lindos: "Montez à l'Acropole le matin avant la chaleur, puis baignez-vous dans la baie Saint-Paul. En voiture (environ une heure) ou en bateau.",
  h_stay: "Où loger", x_stay: "La ville de Rhodes pour l'histoire et les restaurants, Faliraki pour la fête, Lindos pour le romantisme, Kolymbia et Ixia pour des plages plus calmes.",
  h_kids: "En famille", x_kids: "Les plages de sable peu profondes comme Tsambika, le parc aquatique de Faliraki et une journée en bateau plaisent le plus aux enfants.",
  h_night: "Vie nocturne", x_night: "Faliraki est la ville de la fête ; la vieille ville et Mandraki ont des bars détendus. Nos bars partenaires sont sur la page Recommandés.",
  h_food: "Où manger", x_food: "Voici les restaurants et bars de plage avec lesquels nous travaillons – avec photos, horaires et itinéraire.",
  h_air: "Aéroport", x_air: "Récupérez une voiture à l'aéroport ou réservez un transfert direct jusqu'à votre hôtel.",
  h_when: "Quand partir", x_when: "Juin et septembre sont parfaits : mer chaude, moins de monde. Juillet et août sont chauds et bondés.",
  h_budget: "Rhodes petit budget", x_budget: "Plages gratuites, vieille ville à pied et tavernes locales : c'est facile de dépenser peu.",
  h_shop: "Shopping", x_shop: "La ville nouvelle autour de Mandraki a les grandes marques ; la vieille ville, les souvenirs et le cuir.",
  h_sim: "Internet", x_sim: "Avec une eSIM, vous êtes connecté dès l'atterrissage.",
  h_hidden: "Rhodes secrète", x_hidden: "La Vallée des Papillons, le château de Monolithos et les villages de la côte ouest : c'est là que vont les habitants.",
  p_old_h: "Vieille ville et Mandraki", p_old_t: "La rue des Chevaliers, le palais des Grands Maîtres et un dîner entre les remparts.",
  p_lindos_h: "Lindos et baie Saint-Paul", p_lindos_t: "L'Acropole le matin, une baignade dans la baie ensuite.",
  p_east_h: "Plages de la côte est", p_east_t: "Sources de Kallithea, Anthony Quinn Bay et Tsambika : nager, faire du snorkeling, recommencer.",
  p_symi_h: "Croisière d'une journée à Symi", p_symi_t: "Maisons pastel, port paisible et long déjeuner au bord de l'eau.",
  p_south_h: "Le sud sauvage et Prasonisi", p_south_t: "Là où deux mers se rencontrent – kitesurfeurs, dunes et plages désertes.",
  p_sunset_h: "Croisière au coucher du soleil", p_sunset_t: "Une soirée tranquille en mer, un verre à la main.",
  p_west_h: "Côte ouest et Vallée des Papillons", p_west_t: "Une balade ombragée, l'antique Kamiros et le château de Monolithos au coucher du soleil.",
  p_night_h: "Nuits à Faliraki", p_night_t: "La plage le jour, les bars et les clubs la nuit.",
  p_kids_h: "Journée au parc aquatique", p_kids_t: "Des toboggans pour les enfants, de l'ombre pour les grands.",
  p_dive_h: "Snorkeling ou plongée", p_dive_t: "Essayez la plongée dans l'eau claire de Kallithea.",
  kw: { plan: "plan|itinéraire|jours|semaine|programme", beach: "plage|baignade|nager|sable|baie", boat: "bateau|croisière|voile|île|excursion en mer", car: "voiture|louer|location|conduire|parking|scooter", old: "vieille ville|chevalier|château|histoire|palais|remparts|musée", lindos: "lindos|acropole", stay: "hôtel|logement|dormir|loger|quartier", kids: "enfant|famille|bébé|parc aquatique", night: "nuit|bar|club|fête|soirée", food: "manger|restaurant|dîner|déjeuner|taverne|poisson", air: "aéroport|transfert|taxi|arrivée|vol", when: "quand|météo|mois|saison|chaud|pluie", budget: "pas cher|budget|argent|prix|coût", shop: "shopping|magasin|souvenir|acheter", sim: "internet|wifi|données|roaming", hidden: "caché|secret|calme|local" }
},
it: {
  b1: "Yassou! Sono Kapetan Nikos.", b2: "Ti serve un piano per Rodi? Chiedi a me.", op: "Chatta con Kapetan Nikos, la tua guida a Rodi", sub: "La tua guida a Rodi · risponde in pochi secondi", cl: "Chiudi", ph: "Chiedi qualsiasi cosa a Kapetan Nikos…", snd: "Invia",
  fine: "Alcuni link sono link di partner: potremmo ricevere una commissione, senza costi extra per te.",
  gh: "Yassou, benvenuto a bordo!", gt: "Sono Kapetan Nikos e navigo intorno a Rodi da tutta la vita. Chiedimi qualsiasi cosa – o lascia che organizzi le tue giornate.",
  pb: "Organizza il mio viaggio", ab: "Ho una domanda", ag: "Prego – scrivi qui sotto o tocca un argomento.",
  plh: "Organizziamo il tuo viaggio", qd: "Quanto tempo resti?", dd: ["1–2 giorni", "3–4 giorni", "5–7 giorni", "Una settimana o più"],
  ql: "Bene. Cosa ti piace? Scegli quanto vuoi.", lv: ["Spiagge", "Storia", "Gite in barca", "Natura", "Cibo", "Vita notturna", "Bambini"], dn: "Fatto", spr: "Sorprendimi",
  qc: "Avrai un'auto?", y: "Sì", n: "No", mb: "Non so ancora",
  pt: "Il tuo piano di {n} giorni a Rodi", ps: "Tocca una scheda per prenotare o saperne di più.", dy: "Giorno",
  eh: "Per rendere tutto facile", cy: "Prenota l'auto presto – a luglio e agosto vanno a ruba.", cm: "Per il sud e la costa ovest l'auto è molto più comoda. Chiedici su WhatsApp – senza impegno.", cn: "Niente auto? Escursioni e un transfer coprono tutto quanto sopra.", bs: "La zona migliore dove alloggiare per te: {a}.",
  hu: "Vuoi che una persona vera lo controlli? Mandaci il piano su WhatsApp.", uk: "Questa non la so ancora – ma la nostra community sì. Oppure scegli un argomento qui sotto.",
  kT: "Escursione", kG: "Guida", kH: "Hotel", kW: "WhatsApp", kP: "I nostri partner", kX: "Transfer", kE: "eSIM", kC: "Community",
  rc: "Noleggio auto – scrivici su WhatsApp", pr: "Ristoranti e bar che consigliamo", tr: "Transfer dall'aeroporto all'hotel", es: "eSIM Grecia – internet dall'atterraggio", fb: "Chiedi nel gruppo Facebook Rhodes Travellers", wm: "Scrivici su WhatsApp", sp2: "Invia il mio piano a Rhodes Travellers", hi: "Hotel a {a}", fh: "Trova un hotel a Rodi",
  town: "Rodi città", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "Le spiagge più belle di Rodi", "g_rhodes-boat-trips": "Gite in barca da Rodi", "g_driving-and-parking-in-rhodes": "Guidare e parcheggiare a Rodi", "g_rhodes-scenic-drives": "Le strade più belle", "g_rhodes-old-town-guide": "La città vecchia di Rodi", "g_lindos-guide": "Guida a Lindos", "g_where-to-stay-in-rhodes": "Dove alloggiare a Rodi", "g_rhodes-all-inclusive-hotels": "Hotel all inclusive", "g_rhodes-with-kids": "Rodi con i bambini", "g_rhodes-hotels-with-water-parks": "Hotel con parco acquatico", "g_rhodes-nightlife": "Vita notturna a Rodi", "g_rhodes-airport-car-rental": "Noleggio auto in aeroporto", "g_best-time-to-visit-rhodes": "Il periodo migliore", "g_rhodes-on-a-budget": "Rodi low cost", "g_shopping-in-rhodes": "Shopping a Rodi", "g_hidden-places-in-rhodes": "Luoghi nascosti di Rodi", "g_symi-day-trip-from-rhodes": "Gita di un giorno a Symi", "g_rhodes-private-boat-hire": "Noleggio barca privata",
  t_beach: "Gita in barca con soste bagno", t_symi: "Gita di un giorno a Symi", t_lindosb: "Gita in barca a Lindos", t_sunset: "Crociera al tramonto", t_walk: "Tour a piedi della città vecchia", t_water: "Biglietti parco acquatico", t_butter: "Tour della Valle delle Farfalle", t_jeep: "Jeep safari", t_dive: "Immersioni",
  h_beach: "Le spiagge più belle", x_beach: "Per l'acqua limpida vai a est: Anthony Quinn Bay, Tsambika e la baia di San Paolo a Lindos. Per vento e onde, Prasonisi all'estremo sud.",
  h_boat: "Gite in barca", x_boat: "Il classico è la gita di un giorno a Symi. Anche Lindos in barca e una crociera al tramonto sono bellissime – oppure noleggia una barca privata.",
  h_car: "Noleggio auto", x_car: "Con l'auto vedi il sud e la costa ovest nel modo più semplice. Scrivici su WhatsApp le tue date e ti mandiamo le opzioni.",
  h_old: "Città vecchia", x_old: "Inizia dalla Via dei Cavalieri e dal Palazzo del Gran Maestro, poi perditi nei vicoli. Vai presto o al tramonto – più fresco e più tranquillo.",
  h_lindos: "Lindos", x_lindos: "Sali all'Acropoli al mattino prima del caldo, poi fai il bagno nella baia di San Paolo. In auto (circa un'ora) o in barca.",
  h_stay: "Dove alloggiare", x_stay: "Rodi città per storia e ristoranti, Faliraki per la vita notturna, Lindos per il romanticismo, Kolymbia e Ixia per spiagge più tranquille.",
  h_kids: "Con i bambini", x_kids: "Spiagge di sabbia con acqua bassa come Tsambika, il parco acquatico di Faliraki e una giornata in barca sono i preferiti dai bambini.",
  h_night: "Vita notturna", x_night: "Faliraki è la città della festa; la città vecchia e Mandraki hanno bar tranquilli. I nostri bar partner sono nella pagina Consigliati.",
  h_food: "Dove mangiare", x_food: "Ecco i ristoranti e i beach bar con cui lavoriamo – con foto, orari e indicazioni.",
  h_air: "Aeroporto", x_air: "Ritira un'auto in aeroporto o prenota un transfer diretto in hotel.",
  h_when: "Quando andare", x_when: "Giugno e settembre sono il momento ideale: mare caldo e meno folla. Luglio e agosto sono caldi e affollati.",
  h_budget: "Rodi low cost", x_budget: "Spiagge gratuite, la città vecchia a piedi e taverne locali aiutano a spendere poco.",
  h_shop: "Shopping", x_shop: "La città nuova intorno a Mandraki ha i grandi marchi; la città vecchia è per souvenir e pelle.",
  h_sim: "Internet", x_sim: "Con una eSIM sei online appena atterri.",
  h_hidden: "Rodi nascosta", x_hidden: "La Valle delle Farfalle, il castello di Monolithos e i villaggi della costa ovest: è lì che vanno i locali.",
  p_old_h: "Città vecchia e Mandraki", p_old_t: "La Via dei Cavalieri, il Palazzo del Gran Maestro e la cena dentro le mura.",
  p_lindos_h: "Lindos e baia di San Paolo", p_lindos_t: "L'Acropoli al mattino, poi un bagno nella baia.",
  p_east_h: "Spiagge della costa est", p_east_t: "Terme di Kallithea, Anthony Quinn Bay e Tsambika: nuotare, snorkeling, ripetere.",
  p_symi_h: "Gita in barca a Symi", p_symi_t: "Case color pastello, un porto tranquillo e un lungo pranzo in riva al mare.",
  p_south_h: "Il sud selvaggio e Prasonisi", p_south_t: "Dove si incontrano due mari – kitesurfer, dune e spiagge deserte.",
  p_sunset_h: "Crociera al tramonto", p_sunset_t: "Una serata rilassante in mare con un drink in mano.",
  p_west_h: "Costa ovest e Valle delle Farfalle", p_west_t: "Una passeggiata all'ombra, l'antica Kamiros e il castello di Monolithos al tramonto.",
  p_night_h: "Notti a Faliraki", p_night_t: "Spiaggia di giorno, bar e club di notte.",
  p_kids_h: "Giornata al parco acquatico", p_kids_t: "Scivoli per i bambini, ombra per i grandi.",
  p_dive_h: "Snorkeling o immersioni", p_dive_t: "Prova un'immersione nelle acque limpide di Kallithea.",
  kw: { plan: "piano|itinerario|giorni|settimana|programma", beach: "spiaggia|spiagge|nuotare|bagno|sabbia|baia", boat: "barca|crociera|vela|isola|gita in mare", car: "auto|macchina|noleggio|guidare|parcheggio|scooter", old: "città vecchia|cavalieri|castello|storia|palazzo|mura|museo", lindos: "lindos|acropoli", stay: "hotel|alloggio|dormire|zona|albergo", kids: "bambin|famiglia|neonato|parco acquatico", night: "notte|bar|discoteca|festa|locale", food: "mangiare|ristorante|cena|pranzo|taverna|pesce", air: "aeroporto|transfer|taxi|arrivo|volo", when: "quando|meteo|mese|stagione|caldo|pioggia", budget: "economico|budget|soldi|prezzo|costo", shop: "shopping|negozi|souvenir|comprare", sim: "internet|wifi|dati|roaming", hidden: "nascost|segret|tranquill|locale" }
},
es: {
  b1: "¡Yassou! Soy Kapetan Nikos.", b2: "¿Necesitas un plan para Rodas? Pregúntame.", op: "Chatea con Kapetan Nikos, tu guía en Rodas", sub: "Tu guía en Rodas · responde en segundos", cl: "Cerrar", ph: "Pregúntale lo que quieras a Kapetan Nikos…", snd: "Enviar",
  fine: "Algunos enlaces son de socios: podemos recibir una comisión sin coste extra para ti.",
  gh: "¡Yassou, bienvenido a bordo!", gt: "Soy Kapetan Nikos y llevo toda la vida navegando alrededor de Rodas. Pregúntame lo que quieras – o deja que planifique tus días.",
  pb: "Planifica mi viaje", ab: "Tengo una pregunta", ag: "Adelante – escribe abajo o toca un tema.",
  plh: "Planifiquemos tu viaje", qd: "¿Cuánto tiempo te quedas?", dd: ["1–2 días", "3–4 días", "5–7 días", "Una semana o más"],
  ql: "Genial. ¿Qué te gusta? Elige todo lo que quieras.", lv: ["Playas", "Historia", "Excursiones en barco", "Naturaleza", "Comida", "Vida nocturna", "Niños"], dn: "Listo", spr: "Sorpréndeme",
  qc: "¿Tendrás coche?", y: "Sí", n: "No", mb: "Aún no lo sé",
  pt: "Tu plan de {n} días en Rodas", ps: "Toca una tarjeta para reservar o leer más.", dy: "Día",
  eh: "Para ponértelo fácil", cy: "Reserva el coche pronto – en julio y agosto se agotan.", cm: "Para el sur y la costa oeste, el coche es mucho más cómodo. Pregúntanos por WhatsApp, sin compromiso.", cn: "¿Sin coche? Las excursiones y un traslado cubren todo lo anterior.", bs: "La mejor zona para alojarte: {a}.",
  hu: "¿Quieres que una persona real lo revise? Envíanos el plan por WhatsApp.", uk: "Eso aún no lo sé – pero nuestra comunidad sí. O elige un tema abajo.",
  kT: "Excursión", kG: "Guía", kH: "Hoteles", kW: "WhatsApp", kP: "Nuestros socios", kX: "Traslado", kE: "eSIM", kC: "Comunidad",
  rc: "Alquiler de coche – escríbenos por WhatsApp", pr: "Restaurantes y bares que recomendamos", tr: "Traslado del aeropuerto al hotel", es: "eSIM Grecia – internet desde que aterrizas", fb: "Pregunta en el grupo de Facebook Rhodes Travellers", wm: "Escríbenos por WhatsApp", sp2: "Enviar mi plan a Rhodes Travellers", hi: "Hoteles en {a}", fh: "Buscar hotel en Rodas",
  town: "Rodas ciudad", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "Las mejores playas de Rodas", "g_rhodes-boat-trips": "Excursiones en barco", "g_driving-and-parking-in-rhodes": "Conducir y aparcar en Rodas", "g_rhodes-scenic-drives": "Las rutas más bonitas", "g_rhodes-old-town-guide": "Ciudad vieja de Rodas", "g_lindos-guide": "Guía de Lindos", "g_where-to-stay-in-rhodes": "Dónde alojarse en Rodas", "g_rhodes-all-inclusive-hotels": "Hoteles todo incluido", "g_rhodes-with-kids": "Rodas con niños", "g_rhodes-hotels-with-water-parks": "Hoteles con parque acuático", "g_rhodes-nightlife": "Vida nocturna en Rodas", "g_rhodes-airport-car-rental": "Alquiler de coche en el aeropuerto", "g_best-time-to-visit-rhodes": "La mejor época para ir", "g_rhodes-on-a-budget": "Rodas barato", "g_shopping-in-rhodes": "Compras en Rodas", "g_hidden-places-in-rhodes": "Lugares secretos de Rodas", "g_symi-day-trip-from-rhodes": "Excursión de un día a Symi", "g_rhodes-private-boat-hire": "Alquiler de barco privado",
  t_beach: "Barco con paradas para nadar", t_symi: "Excursión de un día a Symi", t_lindosb: "Barco a Lindos", t_sunset: "Crucero al atardecer", t_walk: "Tour a pie por la ciudad vieja", t_water: "Entradas al parque acuático", t_butter: "Tour al Valle de las Mariposas", t_jeep: "Safari en jeep", t_dive: "Buceo",
  h_beach: "Las mejores playas", x_beach: "Para agua cristalina, ve al este: Anthony Quinn Bay, Tsambika y la bahía de San Pablo en Lindos. Para viento y olas, Prasonisi en el extremo sur.",
  h_boat: "Excursiones en barco", x_boat: "El clásico es la excursión de un día a Symi. Lindos en barco y un crucero al atardecer también son geniales – o alquila un barco privado.",
  h_car: "Alquilar coche", x_car: "Con coche es más fácil conocer el sur y la costa oeste. Envíanos tus fechas por WhatsApp y te mandamos opciones.",
  h_old: "Ciudad vieja", x_old: "Empieza en la Calle de los Caballeros y el Palacio del Gran Maestre, y piérdete por las callejuelas. Ve temprano o al atardecer: más fresco y tranquilo.",
  h_lindos: "Lindos", x_lindos: "Sube a la Acrópolis por la mañana antes del calor y luego báñate en la bahía de San Pablo. En coche (cerca de una hora) o en barco.",
  h_stay: "Dónde alojarse", x_stay: "Rodas ciudad para historia y restaurantes, Faliraki para la fiesta, Lindos para el romanticismo, Kolymbia e Ixia para playas más tranquilas.",
  h_kids: "Con niños", x_kids: "Playas de arena poco profundas como Tsambika, el parque acuático de Faliraki y un día en barco son lo que más gusta a los niños.",
  h_night: "Vida nocturna", x_night: "Faliraki es la ciudad de la fiesta; la ciudad vieja y Mandraki tienen bares tranquilos. Nuestros bares socios están en la página Recomendados.",
  h_food: "Dónde comer", x_food: "Estos son los restaurantes y chiringuitos con los que trabajamos – con fotos, horarios y cómo llegar.",
  h_air: "Aeropuerto", x_air: "Recoge un coche en el aeropuerto o reserva un traslado directo al hotel.",
  h_when: "Cuándo ir", x_when: "Junio y septiembre son ideales: mar caliente y menos gente. Julio y agosto son calurosos y concurridos.",
  h_budget: "Rodas barato", x_budget: "Playas gratis, la ciudad vieja a pie y tabernas locales lo hacen barato.",
  h_shop: "Compras", x_shop: "La ciudad nueva junto a Mandraki tiene las grandes marcas; la ciudad vieja es para recuerdos y cuero.",
  h_sim: "Internet", x_sim: "Con una eSIM estás conectado nada más aterrizar.",
  h_hidden: "Rodas secreta", x_hidden: "El Valle de las Mariposas, el castillo de Monolithos y los pueblos de la costa oeste: ahí van los locales.",
  p_old_h: "Ciudad vieja y Mandraki", p_old_t: "La Calle de los Caballeros, el Palacio del Gran Maestre y cena dentro de las murallas.",
  p_lindos_h: "Lindos y bahía de San Pablo", p_lindos_t: "La Acrópolis por la mañana y un baño en la bahía después.",
  p_east_h: "Playas de la costa este", p_east_t: "Termas de Kallithea, Anthony Quinn Bay y Tsambika: nadar, esnórquel y repetir.",
  p_symi_h: "Crucero de un día a Symi", p_symi_t: "Casas de colores pastel, un puerto tranquilo y una larga comida junto al mar.",
  p_south_h: "El sur salvaje y Prasonisi", p_south_t: "Donde se unen dos mares: kitesurfistas, dunas y playas vacías.",
  p_sunset_h: "Crucero al atardecer", p_sunset_t: "Una tarde tranquila en el mar con una copa en la mano.",
  p_west_h: "Costa oeste y Valle de las Mariposas", p_west_t: "Un paseo a la sombra, la antigua Kamiros y el castillo de Monolithos al atardecer.",
  p_night_h: "Noches en Faliraki", p_night_t: "Playa de día, bares y discotecas de noche.",
  p_kids_h: "Día en el parque acuático", p_kids_t: "Toboganes para los niños, sombra para los mayores.",
  p_dive_h: "Esnórquel o buceo", p_dive_t: "Prueba el buceo en las aguas claras de Kallithea.",
  kw: { plan: "plan|itinerario|días|semana|ruta", beach: "playa|nadar|baño|arena|bahía|cala", boat: "barco|crucero|velero|isla|excursión en barco", car: "coche|alquil|conducir|aparcar|parking|moto", old: "ciudad vieja|caballeros|castillo|historia|palacio|muralla|museo", lindos: "lindos|acrópolis", stay: "hotel|alojamiento|dormir|alojarse|zona", kids: "niño|familia|bebé|parque acuático", night: "noche|bar|discoteca|fiesta|copas", food: "comer|restaurante|cena|almuerzo|taberna|pescado", air: "aeropuerto|traslado|taxi|llegada|vuelo", when: "cuándo|tiempo|mes|temporada|calor|lluvia", budget: "barato|presupuesto|dinero|precio|coste", shop: "compras|tienda|recuerdo|comprar", sim: "internet|wifi|datos|roaming", hidden: "escondid|secret|tranquil|local" }
},
nl: {
  b1: "Yassou! Ik ben Kapetan Nikos.", b2: "Een plan voor Rhodos nodig? Vraag het mij.", op: "Chat met Kapetan Nikos, je gids op Rhodos", sub: "Je gids op Rhodos · antwoordt binnen seconden", cl: "Sluiten", ph: "Vraag Kapetan Nikos alles…", snd: "Versturen",
  fine: "Sommige links zijn partnerlinks: we kunnen een commissie krijgen, zonder extra kosten voor jou.",
  gh: "Yassou, welkom aan boord!", gt: "Ik ben Kapetan Nikos en vaar al mijn hele leven rond Rhodos. Vraag me alles – of laat mij je dagen plannen.",
  pb: "Plan mijn reis", ab: "Ik heb een vraag", ag: "Ga je gang – typ hieronder of tik op een onderwerp.",
  plh: "Laten we je reis plannen", qd: "Hoe lang blijf je?", dd: ["1–2 dagen", "3–4 dagen", "5–7 dagen", "Een week of langer"],
  ql: "Leuk. Waar hou je van? Kies zoveel als je wilt.", lv: ["Stranden", "Geschiedenis", "Boottochten", "Natuur", "Eten", "Uitgaan", "Kinderen"], dn: "Klaar", spr: "Verras me",
  qc: "Heb je een auto?", y: "Ja", n: "Nee", mb: "Nog niet zeker",
  pt: "Je {n}-daagse plan voor Rhodos", ps: "Tik op een kaart om te boeken of meer te lezen.", dy: "Dag",
  eh: "Om het makkelijk te maken", cy: "Boek je auto op tijd – in juli en augustus is alles weg.", cm: "Voor het zuiden en de westkust is een auto veel makkelijker. Vraag het ons via WhatsApp – vrijblijvend.", cn: "Geen auto? Tours en een transfer dekken alles hierboven.", bs: "De beste plek om te verblijven: {a}.",
  hu: "Wil je dat een echt mens het nakijkt? Stuur ons het plan via WhatsApp.", uk: "Dat weet ik nog niet – maar onze community wel. Of kies hieronder een onderwerp.",
  kT: "Tour", kG: "Gids", kH: "Hotels", kW: "WhatsApp", kP: "Onze partners", kX: "Transfer", kE: "eSIM", kC: "Community",
  rc: "Auto huren – stuur ons een WhatsApp", pr: "Restaurants en bars die we aanraden", tr: "Luchthaventransfer naar je hotel", es: "eSIM Griekenland – internet vanaf de landing", fb: "Vraag het in de Facebookgroep Rhodes Travellers", wm: "Stuur ons een WhatsApp", sp2: "Stuur mijn plan naar Rhodes Travellers", hi: "Hotels in {a}", fh: "Een hotel op Rhodos vinden",
  town: "Rhodos-stad", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "De mooiste stranden van Rhodos", "g_rhodes-boat-trips": "Boottochten vanaf Rhodos", "g_driving-and-parking-in-rhodes": "Autorijden en parkeren", "g_rhodes-scenic-drives": "De mooiste routes", "g_rhodes-old-town-guide": "Oude stad van Rhodos", "g_lindos-guide": "Gids voor Lindos", "g_where-to-stay-in-rhodes": "Waar overnachten op Rhodos", "g_rhodes-all-inclusive-hotels": "All-inclusive hotels", "g_rhodes-with-kids": "Rhodos met kinderen", "g_rhodes-hotels-with-water-parks": "Hotels met waterpark", "g_rhodes-nightlife": "Uitgaan op Rhodos", "g_rhodes-airport-car-rental": "Autohuur op de luchthaven", "g_best-time-to-visit-rhodes": "De beste reistijd", "g_rhodes-on-a-budget": "Rhodos voordelig", "g_shopping-in-rhodes": "Winkelen op Rhodos", "g_hidden-places-in-rhodes": "Verborgen plekken op Rhodos", "g_symi-day-trip-from-rhodes": "Dagtrip naar Symi", "g_rhodes-private-boat-hire": "Privéboot huren",
  t_beach: "Boottocht met zwemstops", t_symi: "Dagtrip naar Symi", t_lindosb: "Boottocht naar Lindos", t_sunset: "Zonsondergangcruise", t_walk: "Wandeltour door de oude stad", t_water: "Waterparktickets", t_butter: "Tour naar de Vlindervallei", t_jeep: "Jeepsafari", t_dive: "Duiken",
  h_beach: "Mooiste stranden", x_beach: "Voor helder water ga je naar het oosten: Anthony Quinn Bay, Tsambika en de Sint-Paulusbaai in Lindos. Voor wind en golven: Prasonisi in het uiterste zuiden.",
  h_boat: "Boottochten", x_boat: "De klassieker is een dagtrip naar Symi. Lindos per boot en een zonsondergangcruise zijn ook top – of huur een privéboot.",
  h_car: "Auto huren", x_car: "Met een auto zie je het zuiden en de westkust het makkelijkst. Stuur ons je data via WhatsApp en we sturen opties.",
  h_old: "Oude stad", x_old: "Begin bij de Ridderstraat en het Paleis van de Grootmeester en verdwaal daarna in de steegjes. Ga vroeg of bij zonsondergang – koeler en rustiger.",
  h_lindos: "Lindos", x_lindos: "Klim 's ochtends voor de hitte naar de Akropolis en zwem daarna in de Sint-Paulusbaai. Met de auto (ongeveer een uur) of per boot.",
  h_stay: "Waar overnachten", x_stay: "Rhodos-stad voor geschiedenis en restaurants, Faliraki voor uitgaan, Lindos voor romantiek, Kolymbia en Ixia voor rustigere stranden.",
  h_kids: "Met kinderen", x_kids: "Ondiepe zandstranden zoals Tsambika, het waterpark in Faliraki en een dagje varen zijn favoriet bij kinderen.",
  h_night: "Uitgaan", x_night: "Faliraki is de feeststad; de oude stad en Mandraki hebben relaxte bars. Onze partnerbars staan op de pagina Aanraders.",
  h_food: "Waar eten", x_food: "Dit zijn de restaurants en strandbars waarmee we samenwerken – met foto's, openingstijden en route.",
  h_air: "Luchthaven", x_air: "Haal een auto op bij de luchthaven of boek een transfer direct naar je hotel.",
  h_when: "Beste reistijd", x_when: "Juni en september zijn ideaal: warme zee en minder drukte. Juli en augustus zijn heet en druk.",
  h_budget: "Rhodos voordelig", x_budget: "Gratis stranden, de oude stad te voet en lokale taverna's houden het goedkoop.",
  h_shop: "Winkelen", x_shop: "De nieuwe stad rond Mandraki heeft de grote merken; de oude stad is voor souvenirs en leer.",
  h_sim: "Internet", x_sim: "Met een eSIM ben je online zodra je landt.",
  h_hidden: "Verborgen Rhodos", x_hidden: "De Vlindervallei, het kasteel van Monolithos en de dorpen aan de westkust: daar gaan de locals heen.",
  p_old_h: "Oude stad en Mandraki", p_old_t: "De Ridderstraat, het Paleis van de Grootmeester en diner binnen de muren.",
  p_lindos_h: "Lindos en Sint-Paulusbaai", p_lindos_t: "'s Ochtends de Akropolis, daarna zwemmen in de baai.",
  p_east_h: "Stranden aan de oostkust", p_east_t: "Kallithea-bronnen, Anthony Quinn Bay en Tsambika: zwemmen, snorkelen, herhalen.",
  p_symi_h: "Dagcruise naar Symi", p_symi_t: "Pastelkleurige huizen, een rustige haven en een lange lunch aan het water.",
  p_south_h: "Het wilde zuiden en Prasonisi", p_south_t: "Waar twee zeeën samenkomen – kitesurfers, duinen en lege stranden.",
  p_sunset_h: "Zonsondergangcruise", p_sunset_t: "Een rustige avond op zee met een drankje in de hand.",
  p_west_h: "Westkust en Vlindervallei", p_west_t: "Een schaduwrijke wandeling, het oude Kamiros en kasteel Monolithos bij zonsondergang.",
  p_night_h: "Nachten in Faliraki", p_night_t: "Overdag strand, 's nachts bars en clubs.",
  p_kids_h: "Dag in het waterpark", p_kids_t: "Glijbanen voor de kinderen, schaduw voor de ouders.",
  p_dive_h: "Snorkelen of duiken", p_dive_t: "Probeer te duiken in het heldere water bij Kallithea.",
  kw: { plan: "plan|reisplan|dagen|week|route", beach: "strand|zwemmen|baai|zand", boat: "boot|cruise|zeilen|eiland|varen", car: "auto|huren|huur|rijden|parkeren|scooter", old: "oude stad|ridder|kasteel|geschiedenis|paleis|muren|museum", lindos: "lindos|akropolis", stay: "hotel|verblijf|slapen|overnacht|wijk", kids: "kind|gezin|familie|baby|waterpark", night: "uitgaan|nacht|bar|club|feest", food: "eten|restaurant|diner|lunch|taverna|vis", air: "luchthaven|vliegveld|transfer|taxi|aankomst|vlucht", when: "wanneer|weer|maand|seizoen|warm|regen", budget: "goedkoop|budget|geld|prijs|kosten", shop: "winkel|shoppen|souvenir|kopen", sim: "internet|wifi|data|roaming", hidden: "verborgen|geheim|rustig|lokaal" }
},
sv: {
  b1: "Yassou! Jag är Kapetan Nikos.", b2: "Behöver du en plan för Rhodos? Fråga mig.", op: "Chatta med Kapetan Nikos, din guide på Rhodos", sub: "Din guide på Rhodos · svarar på sekunder", cl: "Stäng", ph: "Fråga Kapetan Nikos vad som helst…", snd: "Skicka",
  fine: "Vissa länkar är partnerlänkar: vi kan få provision, utan extra kostnad för dig.",
  gh: "Yassou, välkommen ombord!", gt: "Jag är Kapetan Nikos och har seglat runt Rhodos hela mitt liv. Fråga mig vad som helst – eller låt mig planera dina dagar.",
  pb: "Planera min resa", ab: "Jag har en fråga", ag: "Varsågod – skriv nedan eller tryck på ett ämne.",
  plh: "Vi planerar din resa", qd: "Hur länge stannar du?", dd: ["1–2 dagar", "3–4 dagar", "5–7 dagar", "En vecka eller mer"],
  ql: "Härligt. Vad gillar du? Välj så många du vill.", lv: ["Stränder", "Historia", "Båtturer", "Natur", "Mat", "Nattliv", "Barn"], dn: "Klar", spr: "Överraska mig",
  qc: "Kommer du att ha bil?", y: "Ja", n: "Nej", mb: "Vet inte än",
  pt: "Din plan för {n} dagar på Rhodos", ps: "Tryck på ett kort för att boka eller läsa mer.", dy: "Dag",
  eh: "För att göra det enkelt", cy: "Boka bilen i god tid – i juli och augusti tar de slut.", cm: "Till söder och västkusten är bil mycket enklare. Fråga oss på WhatsApp – helt utan förpliktelser.", cn: "Ingen bil? Utflykter och en transfer täcker allt ovan.", bs: "Bästa platsen att bo för dig: {a}.",
  hu: "Vill du att en riktig person tittar på den? Skicka planen till oss på WhatsApp.", uk: "Det vet jag inte än – men vår community gör det. Eller välj ett ämne nedan.",
  kT: "Utflykt", kG: "Guide", kH: "Hotell", kW: "WhatsApp", kP: "Våra partners", kX: "Transfer", kE: "eSIM", kC: "Community",
  rc: "Hyr bil – skriv till oss på WhatsApp", pr: "Restauranger och barer vi rekommenderar", tr: "Flygplatstransfer till hotellet", es: "eSIM för Grekland – internet direkt vid landning", fb: "Fråga i Facebookgruppen Rhodes Travellers", wm: "Skriv till oss på WhatsApp", sp2: "Skicka min plan till Rhodes Travellers", hi: "Hotell i {a}", fh: "Hitta hotell på Rhodos",
  town: "Rhodos stad", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "De bästa stränderna på Rhodos", "g_rhodes-boat-trips": "Båtturer från Rhodos", "g_driving-and-parking-in-rhodes": "Köra bil och parkera", "g_rhodes-scenic-drives": "De vackraste vägarna", "g_rhodes-old-town-guide": "Gamla stan på Rhodos", "g_lindos-guide": "Guide till Lindos", "g_where-to-stay-in-rhodes": "Var man ska bo på Rhodos", "g_rhodes-all-inclusive-hotels": "All inclusive-hotell", "g_rhodes-with-kids": "Rhodos med barn", "g_rhodes-hotels-with-water-parks": "Hotell med vattenpark", "g_rhodes-nightlife": "Nattliv på Rhodos", "g_rhodes-airport-car-rental": "Hyrbil på flygplatsen", "g_best-time-to-visit-rhodes": "Bästa tiden att resa", "g_rhodes-on-a-budget": "Rhodos billigt", "g_shopping-in-rhodes": "Shopping på Rhodos", "g_hidden-places-in-rhodes": "Dolda platser på Rhodos", "g_symi-day-trip-from-rhodes": "Dagsutflykt till Symi", "g_rhodes-private-boat-hire": "Hyra privat båt",
  t_beach: "Båttur med badstopp", t_symi: "Dagsutflykt till Symi", t_lindosb: "Båttur till Lindos", t_sunset: "Solnedgångskryssning", t_walk: "Stadsvandring i gamla stan", t_water: "Biljetter till vattenparken", t_butter: "Tur till Fjärilarnas dal", t_jeep: "Jeepsafari", t_dive: "Dykning",
  h_beach: "Bästa stränderna", x_beach: "För klart vatten åker du österut: Anthony Quinn Bay, Tsambika och Sankt Paulus bukt i Lindos. För vind och vågor: Prasonisi längst i söder.",
  h_boat: "Båtturer", x_boat: "Klassikern är en dagsutflykt till Symi. Lindos med båt och en solnedgångskryssning är också toppen – eller hyr en privat båt.",
  h_car: "Hyra bil", x_car: "Med bil är det enklast att se söder och västkusten. Skicka dina datum på WhatsApp så skickar vi alternativ.",
  h_old: "Gamla stan", x_old: "Börja på Riddargatan och vid Stormästarpalatset och gå sedan vilse i gränderna. Gå tidigt eller vid solnedgången – svalare och lugnare.",
  h_lindos: "Lindos", x_lindos: "Gå upp till Akropolis på morgonen före värmen och bada sedan i Sankt Paulus bukt. Med bil (ungefär en timme) eller båt.",
  h_stay: "Var bo", x_stay: "Rhodos stad för historia och restauranger, Faliraki för nattliv, Lindos för romantik, Kolymbia och Ixia för lugnare stränder.",
  h_kids: "Med barn", x_kids: "Grunda sandstränder som Tsambika, vattenparken i Faliraki och en båtdag är barnens favoriter.",
  h_night: "Nattliv", x_night: "Faliraki är festorten; gamla stan och Mandraki har avslappnade barer. Våra partnerbarer finns på sidan Rekommenderat.",
  h_food: "Var äta", x_food: "Här är restaurangerna och strandbarerna vi samarbetar med – med bilder, öppettider och vägbeskrivning.",
  h_air: "Flygplatsen", x_air: "Hämta en bil på flygplatsen eller boka en transfer direkt till hotellet.",
  h_when: "Bästa restiden", x_when: "Juni och september är bäst: varmt hav och färre turister. Juli och augusti är varma och fulla.",
  h_budget: "Rhodos billigt", x_budget: "Gratis stränder, gamla stan till fots och lokala tavernor gör det billigt.",
  h_shop: "Shopping", x_shop: "Nya stan runt Mandraki har de stora märkena; gamla stan är för souvenirer och läder.",
  h_sim: "Internet", x_sim: "Med ett eSIM är du uppkopplad så fort du landar.",
  h_hidden: "Dolda Rhodos", x_hidden: "Fjärilarnas dal, Monolithos borg och byarna på västkusten – dit går lokalborna.",
  p_old_h: "Gamla stan och Mandraki", p_old_t: "Riddargatan, Stormästarpalatset och middag innanför murarna.",
  p_lindos_h: "Lindos och Sankt Paulus bukt", p_lindos_t: "Akropolis på morgonen, sedan ett dopp i bukten.",
  p_east_h: "Östkustens stränder", p_east_t: "Kallitheas källor, Anthony Quinn Bay och Tsambika: bada, snorkla, upprepa.",
  p_symi_h: "Dagskryssning till Symi", p_symi_t: "Pastellfärgade hus, en lugn hamn och en lång lunch vid vattnet.",
  p_south_h: "Den vilda södern och Prasonisi", p_south_t: "Där två hav möts – kitesurfare, sanddyner och tomma stränder.",
  p_sunset_h: "Solnedgångskryssning", p_sunset_t: "En lugn kväll till havs med en drink i handen.",
  p_west_h: "Västkusten och Fjärilarnas dal", p_west_t: "En skuggig dalpromenad, antika Kamiros och Monolithos borg i solnedgången.",
  p_night_h: "Nätter i Faliraki", p_night_t: "Strand på dagen, barer och klubbar på natten.",
  p_kids_h: "Dag i vattenparken", p_kids_t: "Rutschkanor för barnen, skugga för de vuxna.",
  p_dive_h: "Snorkling eller dykning", p_dive_t: "Prova att dyka i det klara vattnet utanför Kallithea.",
  kw: { plan: "plan|resplan|dagar|vecka|rutt", beach: "strand|bada|simma|sand|vik", boat: "båt|kryssning|segla|utflykt", car: "bil|hyra|köra|parkera|skoter", old: "gamla stan|riddar|borg|historia|palats|mur|museum", lindos: "lindos|akropolis", stay: "hotell|boende|sova|område", kids: "barn|familj|bebis|vattenpark", night: "natt|bar|klubb|fest|krog", food: "mat|äta|restaurang|middag|lunch|taverna|fisk", air: "flygplats|transfer|taxi|ankomst|flyg", when: "när|väder|månad|säsong|varmt|regn", budget: "billig|budget|pengar|pris|kostar", shop: "shopping|affär|souvenir|köpa", sim: "internet|wifi|data|roaming", hidden: "dold|hemlig|lugn|lokal" }
},
no: {
  b1: "Yassou! Jeg er Kapetan Nikos.", b2: "Trenger du en plan for Rhodos? Spør meg.", op: "Chat med Kapetan Nikos, guiden din på Rhodos", sub: "Guiden din på Rhodos · svarer på sekunder", cl: "Lukk", ph: "Spør Kapetan Nikos om hva som helst…", snd: "Send",
  fine: "Noen lenker er partnerlenker: vi kan få provisjon, uten ekstra kostnad for deg.",
  gh: "Yassou, velkommen om bord!", gt: "Jeg er Kapetan Nikos og har seilt rundt Rhodos hele livet. Spør meg om hva som helst – eller la meg planlegge dagene dine.",
  pb: "Planlegg turen min", ab: "Jeg har et spørsmål", ag: "Bare spør – skriv nedenfor eller trykk på et tema.",
  plh: "La oss planlegge turen", qd: "Hvor lenge blir du?", dd: ["1–2 dager", "3–4 dager", "5–7 dager", "En uke eller mer"],
  ql: "Flott. Hva liker du? Velg så mange du vil.", lv: ["Strender", "Historie", "Båtturer", "Natur", "Mat", "Uteliv", "Barn"], dn: "Ferdig", spr: "Overrask meg",
  qc: "Får du bil?", y: "Ja", n: "Nei", mb: "Vet ikke ennå",
  pt: "Din plan for {n} dager på Rhodos", ps: "Trykk på et kort for å bestille eller lese mer.", dy: "Dag",
  eh: "For å gjøre det enkelt", cy: "Bestill bilen tidlig – i juli og august blir de utsolgt.", cm: "Til sør og vestkysten er bil mye enklere. Spør oss på WhatsApp – helt uforpliktende.", cn: "Ingen bil? Utflukter og en transfer dekker alt over.", bs: "Beste sted å bo for deg: {a}.",
  hu: "Vil du at et ekte menneske ser over? Send planen til oss på WhatsApp.", uk: "Det vet jeg ikke ennå – men fellesskapet vårt gjør det. Eller velg et tema nedenfor.",
  kT: "Utflukt", kG: "Guide", kH: "Hotell", kW: "WhatsApp", kP: "Våre partnere", kX: "Transfer", kE: "eSIM", kC: "Fellesskap",
  rc: "Leiebil – skriv til oss på WhatsApp", pr: "Restauranter og barer vi anbefaler", tr: "Flyplasstransfer til hotellet", es: "eSIM for Hellas – internett fra landing", fb: "Spør i Facebook-gruppen Rhodes Travellers", wm: "Skriv til oss på WhatsApp", sp2: "Send planen min til Rhodes Travellers", hi: "Hotell i {a}", fh: "Finn hotell på Rhodos",
  town: "Rhodos by", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "De beste strendene på Rhodos", "g_rhodes-boat-trips": "Båtturer fra Rhodos", "g_driving-and-parking-in-rhodes": "Kjøring og parkering", "g_rhodes-scenic-drives": "De vakreste veiene", "g_rhodes-old-town-guide": "Gamlebyen på Rhodos", "g_lindos-guide": "Guide til Lindos", "g_where-to-stay-in-rhodes": "Hvor du bør bo på Rhodos", "g_rhodes-all-inclusive-hotels": "All inclusive-hoteller", "g_rhodes-with-kids": "Rhodos med barn", "g_rhodes-hotels-with-water-parks": "Hoteller med vannpark", "g_rhodes-nightlife": "Uteliv på Rhodos", "g_rhodes-airport-car-rental": "Leiebil på flyplassen", "g_best-time-to-visit-rhodes": "Beste reisetid", "g_rhodes-on-a-budget": "Rhodos billig", "g_shopping-in-rhodes": "Shopping på Rhodos", "g_hidden-places-in-rhodes": "Skjulte steder på Rhodos", "g_symi-day-trip-from-rhodes": "Dagstur til Symi", "g_rhodes-private-boat-hire": "Leie privat båt",
  t_beach: "Båttur med badestopp", t_symi: "Dagstur til Symi", t_lindosb: "Båttur til Lindos", t_sunset: "Solnedgangscruise", t_walk: "Byvandring i gamlebyen", t_water: "Billetter til vannparken", t_butter: "Tur til Sommerfugldalen", t_jeep: "Jeepsafari", t_dive: "Dykking",
  h_beach: "Beste strender", x_beach: "For klart vann drar du østover: Anthony Quinn Bay, Tsambika og St. Paulus-bukta i Lindos. For vind og bølger: Prasonisi helt i sør.",
  h_boat: "Båtturer", x_boat: "Klassikeren er en dagstur til Symi. Lindos med båt og et solnedgangscruise er også flott – eller lei en privat båt.",
  h_car: "Leie bil", x_car: "Med bil er det enklest å se sør og vestkysten. Send oss datoene dine på WhatsApp, så sender vi alternativer.",
  h_old: "Gamlebyen", x_old: "Start i Riddergaten og ved Stormesterpalasset, og gå deg bort i smugene. Gå tidlig eller ved solnedgang – kjøligere og roligere.",
  h_lindos: "Lindos", x_lindos: "Gå opp til Akropolis om morgenen før varmen, og bad i St. Paulus-bukta etterpå. Med bil (omtrent en time) eller båt.",
  h_stay: "Hvor bo", x_stay: "Rhodos by for historie og restauranter, Faliraki for uteliv, Lindos for romantikk, Kolymbia og Ixia for roligere strender.",
  h_kids: "Med barn", x_kids: "Grunne sandstrender som Tsambika, vannparken i Faliraki og en båtdag er barnas favoritter.",
  h_night: "Uteliv", x_night: "Faliraki er festbyen; gamlebyen og Mandraki har avslappede barer. Partnerbarene våre står på siden Anbefalt.",
  h_food: "Hvor spise", x_food: "Her er restaurantene og strandbarene vi samarbeider med – med bilder, åpningstider og veibeskrivelse.",
  h_air: "Flyplassen", x_air: "Hent en bil på flyplassen eller bestill transfer rett til hotellet.",
  h_when: "Beste reisetid", x_when: "Juni og september er best: varmt hav og færre folk. Juli og august er varme og fulle.",
  h_budget: "Rhodos billig", x_budget: "Gratis strender, gamlebyen til fots og lokale tavernaer holder det billig.",
  h_shop: "Shopping", x_shop: "Den nye byen rundt Mandraki har de store merkene; gamlebyen er for suvenirer og skinn.",
  h_sim: "Internett", x_sim: "Med eSIM er du på nett i det du lander.",
  h_hidden: "Skjulte Rhodos", x_hidden: "Sommerfugldalen, Monolithos-borgen og landsbyene på vestkysten – der går de lokale.",
  p_old_h: "Gamlebyen og Mandraki", p_old_t: "Riddergaten, Stormesterpalasset og middag innenfor murene.",
  p_lindos_h: "Lindos og St. Paulus-bukta", p_lindos_t: "Akropolis om morgenen, deretter et bad i bukta.",
  p_east_h: "Strendene på østkysten", p_east_t: "Kallithea-kildene, Anthony Quinn Bay og Tsambika: bade, snorkle, gjenta.",
  p_symi_h: "Dagscruise til Symi", p_symi_t: "Pastellfargede hus, en rolig havn og en lang lunsj ved vannet.",
  p_south_h: "Det ville sør og Prasonisi", p_south_t: "Der to hav møtes – kitesurfere, sanddyner og tomme strender.",
  p_sunset_h: "Solnedgangscruise", p_sunset_t: "En rolig kveld på sjøen med en drink i hånda.",
  p_west_h: "Vestkysten og Sommerfugldalen", p_west_t: "En skyggefull dalvandring, antikke Kamiros og Monolithos-borgen i solnedgangen.",
  p_night_h: "Netter i Faliraki", p_night_t: "Strand om dagen, barer og klubber om natten.",
  p_kids_h: "Dag i vannparken", p_kids_t: "Sklier for barna, skygge for de voksne.",
  p_dive_h: "Snorkling eller dykking", p_dive_t: "Prøv dykking i det klare vannet ved Kallithea.",
  kw: { plan: "plan|reiseplan|dager|uke|rute", beach: "strand|bade|svømme|sand|bukt", boat: "båt|cruise|seile|øy|utflukt", car: "bil|leie|kjøre|parkere|scooter", old: "gamlebyen|ridder|borg|historie|palass|mur|museum", lindos: "lindos|akropolis", stay: "hotell|overnatting|sove|område", kids: "barn|familie|baby|vannpark", night: "natt|bar|klubb|fest|uteliv", food: "mat|spise|restaurant|middag|lunsj|taverna|fisk", air: "flyplass|transfer|taxi|ankomst|fly", when: "når|vær|måned|sesong|varmt|regn", budget: "billig|budsjett|penger|pris|koster", shop: "shopping|butikk|suvenir|kjøpe", sim: "internett|wifi|data|roaming", hidden: "skjult|hemmelig|rolig|lokal" }
},
da: {
  b1: "Yassou! Jeg er Kapetan Nikos.", b2: "Brug for en plan til Rhodos? Spørg mig.", op: "Chat med Kapetan Nikos, din guide på Rhodos", sub: "Din guide på Rhodos · svarer på sekunder", cl: "Luk", ph: "Spørg Kapetan Nikos om hvad som helst…", snd: "Send",
  fine: "Nogle links er partnerlinks: vi kan få provision, uden ekstra udgift for dig.",
  gh: "Yassou, velkommen om bord!", gt: "Jeg er Kapetan Nikos og har sejlet rundt om Rhodos hele mit liv. Spørg mig om alt – eller lad mig planlægge dine dage.",
  pb: "Planlæg min rejse", ab: "Jeg har et spørgsmål", ag: "Bare spørg – skriv herunder eller tryk på et emne.",
  plh: "Lad os planlægge din rejse", qd: "Hvor længe bliver du?", dd: ["1–2 dage", "3–4 dage", "5–7 dage", "En uge eller mere"],
  ql: "Dejligt. Hvad kan du lide? Vælg så mange du vil.", lv: ["Strande", "Historie", "Bådture", "Natur", "Mad", "Natteliv", "Børn"], dn: "Færdig", spr: "Overrask mig",
  qc: "Får du bil?", y: "Ja", n: "Nej", mb: "Ved ikke endnu",
  pt: "Din plan for {n} dage på Rhodos", ps: "Tryk på et kort for at booke eller læse mere.", dy: "Dag",
  eh: "For at gøre det nemt", cy: "Book bilen i god tid – i juli og august bliver de udsolgt.", cm: "Til syd og vestkysten er bil meget nemmere. Spørg os på WhatsApp – helt uforpligtende.", cn: "Ingen bil? Udflugter og en transfer dækker alt ovenfor.", bs: "Det bedste sted at bo for dig: {a}.",
  hu: "Vil du have et rigtigt menneske til at kigge på den? Send planen til os på WhatsApp.", uk: "Det ved jeg ikke endnu – men vores fællesskab gør. Eller vælg et emne herunder.",
  kT: "Udflugt", kG: "Guide", kH: "Hoteller", kW: "WhatsApp", kP: "Vores partnere", kX: "Transfer", kE: "eSIM", kC: "Fællesskab",
  rc: "Lej bil – skriv til os på WhatsApp", pr: "Restauranter og barer vi anbefaler", tr: "Lufthavnstransfer til hotellet", es: "eSIM til Grækenland – internet fra landing", fb: "Spørg i Facebook-gruppen Rhodes Travellers", wm: "Skriv til os på WhatsApp", sp2: "Send min plan til Rhodes Travellers", hi: "Hoteller i {a}", fh: "Find hotel på Rhodos",
  town: "Rhodos by", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "De bedste strande på Rhodos", "g_rhodes-boat-trips": "Bådture fra Rhodos", "g_driving-and-parking-in-rhodes": "Kørsel og parkering", "g_rhodes-scenic-drives": "De smukkeste ruter", "g_rhodes-old-town-guide": "Gamle bydel på Rhodos", "g_lindos-guide": "Guide til Lindos", "g_where-to-stay-in-rhodes": "Hvor man skal bo på Rhodos", "g_rhodes-all-inclusive-hotels": "All inclusive-hoteller", "g_rhodes-with-kids": "Rhodos med børn", "g_rhodes-hotels-with-water-parks": "Hoteller med vandland", "g_rhodes-nightlife": "Natteliv på Rhodos", "g_rhodes-airport-car-rental": "Billeje i lufthavnen", "g_best-time-to-visit-rhodes": "Bedste rejsetid", "g_rhodes-on-a-budget": "Rhodos billigt", "g_shopping-in-rhodes": "Shopping på Rhodos", "g_hidden-places-in-rhodes": "Skjulte steder på Rhodos", "g_symi-day-trip-from-rhodes": "Dagstur til Symi", "g_rhodes-private-boat-hire": "Lej privat båd",
  t_beach: "Bådtur med badestop", t_symi: "Dagstur til Symi", t_lindosb: "Bådtur til Lindos", t_sunset: "Solnedgangssejlads", t_walk: "Byvandring i den gamle bydel", t_water: "Billetter til vandland", t_butter: "Tur til Sommerfugledalen", t_jeep: "Jeepsafari", t_dive: "Dykning",
  h_beach: "Bedste strande", x_beach: "For klart vand skal du mod øst: Anthony Quinn Bay, Tsambika og Skt. Paulus-bugten i Lindos. For vind og bølger: Prasonisi helt mod syd.",
  h_boat: "Bådture", x_boat: "Klassikeren er en dagstur til Symi. Lindos med båd og en solnedgangssejlads er også skønne – eller lej en privat båd.",
  h_car: "Lej bil", x_car: "Med bil er det nemmest at se syd og vestkysten. Send os dine datoer på WhatsApp, så sender vi muligheder.",
  h_old: "Gamle bydel", x_old: "Start i Riddergaden og ved Stormesterpaladset, og far så vild i gyderne. Kom tidligt eller ved solnedgang – køligere og roligere.",
  h_lindos: "Lindos", x_lindos: "Gå op til Akropolis om morgenen før varmen, og bad i Skt. Paulus-bugten bagefter. I bil (omkring en time) eller med båd.",
  h_stay: "Hvor bo", x_stay: "Rhodos by for historie og restauranter, Faliraki for natteliv, Lindos for romantik, Kolymbia og Ixia for roligere strande.",
  h_kids: "Med børn", x_kids: "Lavvandede sandstrande som Tsambika, vandlandet i Faliraki og en dag på båd er børnenes favoritter.",
  h_night: "Natteliv", x_night: "Faliraki er festbyen; den gamle bydel og Mandraki har afslappede barer. Vores partnerbarer står på siden Anbefalet.",
  h_food: "Hvor spise", x_food: "Her er de restauranter og strandbarer, vi samarbejder med – med billeder, åbningstider og rutevejledning.",
  h_air: "Lufthavnen", x_air: "Hent en bil i lufthavnen eller book en transfer direkte til hotellet.",
  h_when: "Bedste rejsetid", x_when: "Juni og september er bedst: varmt hav og færre mennesker. Juli og august er varme og fyldte.",
  h_budget: "Rhodos billigt", x_budget: "Gratis strande, den gamle bydel til fods og lokale tavernaer holder det billigt.",
  h_shop: "Shopping", x_shop: "Den nye by omkring Mandraki har de store mærker; den gamle bydel er til souvenirs og læder.",
  h_sim: "Internet", x_sim: "Med et eSIM er du online, så snart du lander.",
  h_hidden: "Skjulte Rhodos", x_hidden: "Sommerfugledalen, Monolithos-borgen og landsbyerne på vestkysten – der går de lokale hen.",
  p_old_h: "Gamle bydel og Mandraki", p_old_t: "Riddergaden, Stormesterpaladset og middag inden for murene.",
  p_lindos_h: "Lindos og Skt. Paulus-bugten", p_lindos_t: "Akropolis om morgenen, bagefter en dukkert i bugten.",
  p_east_h: "Østkystens strande", p_east_t: "Kallithea-kilderne, Anthony Quinn Bay og Tsambika: svøm, snorkl, gentag.",
  p_symi_h: "Dagssejlads til Symi", p_symi_t: "Pastelfarvede huse, en rolig havn og en lang frokost ved vandet.",
  p_south_h: "Det vilde syd og Prasonisi", p_south_t: "Hvor to have mødes – kitesurfere, klitter og tomme strande.",
  p_sunset_h: "Solnedgangssejlads", p_sunset_t: "En rolig aften på havet med en drink i hånden.",
  p_west_h: "Vestkysten og Sommerfugledalen", p_west_t: "En skyggefuld tur i dalen, det antikke Kamiros og Monolithos-borgen i solnedgangen.",
  p_night_h: "Nætter i Faliraki", p_night_t: "Strand om dagen, barer og klubber om natten.",
  p_kids_h: "Dag i vandlandet", p_kids_t: "Rutsjebaner til børnene, skygge til de voksne.",
  p_dive_h: "Snorkling eller dykning", p_dive_t: "Prøv at dykke i det klare vand ud for Kallithea.",
  kw: { plan: "plan|rejseplan|dage|uge|rute", beach: "strand|bade|svømme|sand|bugt", boat: "båd|sejlads|krydstogt|udflugt", car: "bil|leje|lej|køre|parkere|scooter", old: "gamle bydel|ridder|borg|historie|palads|mur|museum", lindos: "lindos|akropolis", stay: "hotel|bolig|sove|område", kids: "børn|barn|familie|baby|vandland", night: "nat|bar|klub|fest|byen", food: "mad|spise|restaurant|middag|frokost|taverna|fisk", air: "lufthavn|transfer|taxa|ankomst|fly", when: "hvornår|vejr|måned|sæson|varmt|regn", budget: "billig|budget|penge|pris|koster", shop: "shopping|butik|souvenir|købe", sim: "internet|wifi|data|roaming", hidden: "skjult|hemmelig|rolig|lokal" }
},
fi: {
  b1: "Yassou! Olen Kapetan Nikos.", b2: "Tarvitsetko suunnitelman Rodokselle? Kysy minulta.", op: "Keskustele Kapetan Nikosin, Rodoksen oppaasi, kanssa", sub: "Rodoksen oppaasi · vastaa sekunneissa", cl: "Sulje", ph: "Kysy Kapetan Nikosilta mitä tahansa…", snd: "Lähetä",
  fine: "Osa linkeistä on kumppanilinkkejä: voimme saada palkkion ilman lisäkuluja sinulle.",
  gh: "Yassou, tervetuloa kyytiin!", gt: "Olen Kapetan Nikos ja olen purjehtinut Rodoksen ympäri koko ikäni. Kysy mitä tahansa – tai anna minun suunnitella päiväsi.",
  pb: "Suunnittele matkani", ab: "Minulla on kysymys", ag: "Ole hyvä – kirjoita alle tai napauta aihetta.",
  plh: "Suunnitellaan matkasi", qd: "Kuinka kauan viivyt?", dd: ["1–2 päivää", "3–4 päivää", "5–7 päivää", "Viikon tai enemmän"],
  ql: "Hienoa. Mistä pidät? Valitse niin monta kuin haluat.", lv: ["Rannat", "Historia", "Veneretket", "Luonto", "Ruoka", "Yöelämä", "Lapset"], dn: "Valmis", spr: "Yllätä minut",
  qc: "Onko sinulla auto?", y: "Kyllä", n: "Ei", mb: "En ole vielä varma",
  pt: "{n} päivän Rodos-suunnitelmasi", ps: "Napauta korttia varataksesi tai lukeaksesi lisää.", dy: "Päivä",
  eh: "Jotta kaikki olisi helppoa", cy: "Varaa auto ajoissa – heinä- ja elokuussa autot loppuvat.", cm: "Etelään ja länsirannikolle auto on paljon kätevämpi. Kysy meiltä WhatsAppissa – ei sitoumuksia.", cn: "Ei autoa? Retket ja kuljetus kattavat kaiken yllä olevan.", bs: "Paras majoitusalue sinulle: {a}.",
  hu: "Haluatko, että oikea ihminen tarkistaa sen? Lähetä suunnitelma meille WhatsAppissa.", uk: "Sitä en vielä tiedä – mutta yhteisömme tietää. Tai valitse aihe alta.",
  kT: "Retki", kG: "Opas", kH: "Hotellit", kW: "WhatsApp", kP: "Kumppanimme", kX: "Kuljetus", kE: "eSIM", kC: "Yhteisö",
  rc: "Vuokra-auto – kirjoita meille WhatsAppissa", pr: "Suosittelemamme ravintolat ja baarit", tr: "Kuljetus lentokentältä hotelliin", es: "Kreikan eSIM – nettiin heti laskeutuessa", fb: "Kysy Rhodes Travellers -Facebook-ryhmästä", wm: "Kirjoita meille WhatsAppissa", sp2: "Lähetä suunnitelmani Rhodes Travellersille", hi: "Hotellit: {a}", fh: "Etsi hotelli Rodokselta",
  town: "Rodoksen kaupunki", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "Rodoksen parhaat rannat", "g_rhodes-boat-trips": "Veneretket Rodokselta", "g_driving-and-parking-in-rhodes": "Autoilu ja pysäköinti", "g_rhodes-scenic-drives": "Kauneimmat ajoreitit", "g_rhodes-old-town-guide": "Rodoksen vanhakaupunki", "g_lindos-guide": "Lindoksen opas", "g_where-to-stay-in-rhodes": "Missä yöpyä Rodoksella", "g_rhodes-all-inclusive-hotels": "All inclusive -hotellit", "g_rhodes-with-kids": "Rodos lasten kanssa", "g_rhodes-hotels-with-water-parks": "Hotellit, joissa on vesipuisto", "g_rhodes-nightlife": "Rodoksen yöelämä", "g_rhodes-airport-car-rental": "Autonvuokraus lentokentällä", "g_best-time-to-visit-rhodes": "Paras matkustusaika", "g_rhodes-on-a-budget": "Rodos edullisesti", "g_shopping-in-rhodes": "Ostokset Rodoksella", "g_hidden-places-in-rhodes": "Rodoksen piilopaikat", "g_symi-day-trip-from-rhodes": "Päiväretki Symille", "g_rhodes-private-boat-hire": "Yksityisveneen vuokraus",
  t_beach: "Veneretki uintipysähdyksillä", t_symi: "Päiväretki Symille", t_lindosb: "Veneretki Lindokseen", t_sunset: "Auringonlaskuristeily", t_walk: "Kävelykierros vanhassakaupungissa", t_water: "Vesipuiston liput", t_butter: "Retki Perhoslaaksoon", t_jeep: "Jeeppisafari", t_dive: "Sukellus",
  h_beach: "Parhaat rannat", x_beach: "Kirkkaaseen veteen suuntaa itään: Anthony Quinn Bay, Tsambika ja Pyhän Paavalin lahti Lindoksessa. Tuulta ja aaltoja löytyy Prasonisista aivan etelästä.",
  h_boat: "Veneretket", x_boat: "Klassikko on päiväretki Symille. Lindos veneellä ja auringonlaskuristeily ovat myös upeita – tai vuokraa yksityisvene.",
  h_car: "Vuokra-auto", x_car: "Autolla näet etelän ja länsirannikon helpoimmin. Lähetä päivämääräsi WhatsAppissa, niin lähetämme vaihtoehtoja.",
  h_old: "Vanhakaupunki", x_old: "Aloita Ritarienkadulta ja Suurmestarin palatsista, ja eksy sitten kujille. Mene aikaisin tai auringonlaskun aikaan – viileämpää ja rauhallisempaa.",
  h_lindos: "Lindos", x_lindos: "Kiipeä Akropolikselle aamulla ennen helletä ja ui sitten Pyhän Paavalin lahdessa. Autolla (noin tunti) tai veneellä.",
  h_stay: "Missä yöpyä", x_stay: "Rodoksen kaupunki historiaan ja ravintoloihin, Faliraki yöelämään, Lindos romantiikkaan, Kolymbia ja Ixia rauhallisemmille rannoille.",
  h_kids: "Lasten kanssa", x_kids: "Matalat hiekkarannat kuten Tsambika, Falirakin vesipuisto ja venepäivä ovat lasten suosikkeja.",
  h_night: "Yöelämä", x_night: "Faliraki on bilekaupunki; vanhassakaupungissa ja Mandrakissa on rentoja baareja. Kumppanibaarimme löytyvät Suositellut-sivulta.",
  h_food: "Missä syödä", x_food: "Tässä ravintolat ja rantabaarit, joiden kanssa teemme yhteistyötä – kuvat, aukioloajat ja reittiohjeet.",
  h_air: "Lentokenttä", x_air: "Nouda auto lentokentältä tai varaa kuljetus suoraan hotelliin.",
  h_when: "Paras matka-aika", x_when: "Kesäkuu ja syyskuu ovat parhaita: lämmin meri ja vähemmän väkeä. Heinä- ja elokuu ovat kuumia ja ruuhkaisia.",
  h_budget: "Rodos edullisesti", x_budget: "Ilmaiset rannat, vanhakaupunki jalan ja paikalliset tavernat pitävät kulut pieninä.",
  h_shop: "Ostokset", x_shop: "Mandrakin ympäristön uudessa kaupungissa ovat isot merkit; vanhakaupunki on matkamuistoja ja nahkaa varten.",
  h_sim: "Internet", x_sim: "eSIMillä olet verkossa heti laskeuduttuasi.",
  h_hidden: "Piilotettu Rodos", x_hidden: "Perhoslaakso, Monolithoksen linna ja länsirannikon kylät – sinne paikalliset menevät.",
  p_old_h: "Vanhakaupunki ja Mandraki", p_old_t: "Ritarienkatu, Suurmestarin palatsi ja illallinen muurien sisällä.",
  p_lindos_h: "Lindos ja Pyhän Paavalin lahti", p_lindos_t: "Akropolis aamulla, sen jälkeen uinti lahdessa.",
  p_east_h: "Itärannikon rannat", p_east_t: "Kallithean lähteet, Anthony Quinn Bay ja Tsambika: ui, snorklaa, toista.",
  p_symi_h: "Päiväristeily Symille", p_symi_t: "Pastellitalot, rauhallinen satama ja pitkä lounas veden äärellä.",
  p_south_h: "Villi etelä ja Prasonisi", p_south_t: "Kahden meren kohtaamispaikka – leijalautailijat, dyynit ja tyhjät rannat.",
  p_sunset_h: "Auringonlaskuristeily", p_sunset_t: "Rento ilta merellä juoma kädessä.",
  p_west_h: "Länsirannikko ja Perhoslaakso", p_west_t: "Varjoisa laaksokävely, muinainen Kamiros ja Monolithoksen linna auringonlaskussa.",
  p_night_h: "Falirakin yöt", p_night_t: "Rantaa päivällä, baareja ja klubeja yöllä.",
  p_kids_h: "Vesipuistopäivä", p_kids_t: "Liukumäkiä lapsille, varjoa aikuisille.",
  p_dive_h: "Snorklaus tai sukellus", p_dive_t: "Kokeile sukellusta Kallithean kirkkaassa vedessä.",
  kw: { plan: "suunnitel|päivä|viikko|reitti", beach: "ranta|rannat|uida|uinti|hiekka|lahti", boat: "vene|risteily|purje|saari|retki", car: "auto|vuokra|ajaa|ajo|pysäköi|skootteri", old: "vanhakaupunki|vanha kaupunki|ritari|linna|historia|palatsi|muuri|museo", lindos: "lindos|akropolis", stay: "hotelli|majoitus|yöpy|nukku|alue", kids: "lapsi|lapset|perhe|vauva|vesipuisto", night: "yö|baari|klubi|juhla|bile", food: "ruoka|syödä|ravintola|illallinen|lounas|taverna|kala", air: "lentokenttä|kuljetus|taksi|saapu|lento", when: "milloin|sää|kuukausi|sesonki|kuuma|sade", budget: "halpa|edullinen|budjetti|raha|hinta", shop: "ostok|kauppa|matkamuisto|ostaa", sim: "internet|netti|wifi|data|roaming", hidden: "piilo|salainen|rauhallinen|paikallinen" }
},
pl: {
  b1: "Yassou! Jestem Kapetan Nikos.", b2: "Potrzebujesz planu na Rodos? Zapytaj mnie.", op: "Czat z Kapetanem Nikosem, Twoim przewodnikiem po Rodos", sub: "Twój przewodnik po Rodos · odpowiada w kilka sekund", cl: "Zamknij", ph: "Zapytaj Kapetana Nikosa o cokolwiek…", snd: "Wyślij",
  fine: "Niektóre linki są partnerskie: możemy otrzymać prowizję bez dodatkowych kosztów dla Ciebie.",
  gh: "Yassou, witaj na pokładzie!", gt: "Jestem Kapetan Nikos i całe życie pływam wokół Rodos. Zapytaj o cokolwiek – albo pozwól, że zaplanuję Twoje dni.",
  pb: "Zaplanuj moją podróż", ab: "Mam pytanie", ag: "Śmiało – napisz poniżej lub wybierz temat.",
  plh: "Zaplanujmy Twoją podróż", qd: "Jak długo zostajesz?", dd: ["1–2 dni", "3–4 dni", "5–7 dni", "Tydzień lub dłużej"],
  ql: "Świetnie. Co lubisz? Wybierz, ile chcesz.", lv: ["Plaże", "Historia", "Rejsy", "Przyroda", "Jedzenie", "Życie nocne", "Dzieci"], dn: "Gotowe", spr: "Zaskocz mnie",
  qc: "Będziesz mieć samochód?", y: "Tak", n: "Nie", mb: "Jeszcze nie wiem",
  pt: "Twój {n}-dniowy plan na Rodos", ps: "Dotknij karty, aby zarezerwować lub przeczytać więcej.", dy: "Dzień",
  eh: "Żeby było łatwo", cy: "Zarezerwuj auto wcześnie – w lipcu i sierpniu brakuje samochodów.", cm: "Na południe i zachodnie wybrzeże samochód to dużo wygodniejsza opcja. Zapytaj nas na WhatsAppie – bez zobowiązań.", cn: "Bez auta? Wycieczki i transfer obejmą wszystko powyżej.", bs: "Najlepsza okolica na nocleg dla Ciebie: {a}.",
  hu: "Chcesz, żeby sprawdziła to prawdziwa osoba? Wyślij nam plan na WhatsAppie.", uk: "Tego jeszcze nie wiem – ale nasza społeczność wie. Albo wybierz temat poniżej.",
  kT: "Wycieczka", kG: "Poradnik", kH: "Hotele", kW: "WhatsApp", kP: "Nasi partnerzy", kX: "Transfer", kE: "eSIM", kC: "Społeczność",
  rc: "Wynajem auta – napisz do nas na WhatsAppie", pr: "Restauracje i bary, które polecamy", tr: "Transfer z lotniska do hotelu", es: "eSIM na Grecję – internet od lądowania", fb: "Zapytaj w grupie Rhodes Travellers na Facebooku", wm: "Napisz do nas na WhatsAppie", sp2: "Wyślij mój plan do Rhodes Travellers", hi: "Hotele: {a}", fh: "Znajdź hotel na Rodos",
  town: "miasto Rodos", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "Najpiękniejsze plaże Rodos", "g_rhodes-boat-trips": "Rejsy z Rodos", "g_driving-and-parking-in-rhodes": "Jazda i parkowanie", "g_rhodes-scenic-drives": "Najpiękniejsze trasy", "g_rhodes-old-town-guide": "Stare Miasto na Rodos", "g_lindos-guide": "Przewodnik po Lindos", "g_where-to-stay-in-rhodes": "Gdzie nocować na Rodos", "g_rhodes-all-inclusive-hotels": "Hotele all inclusive", "g_rhodes-with-kids": "Rodos z dziećmi", "g_rhodes-hotels-with-water-parks": "Hotele z aquaparkiem", "g_rhodes-nightlife": "Życie nocne na Rodos", "g_rhodes-airport-car-rental": "Wynajem auta na lotnisku", "g_best-time-to-visit-rhodes": "Najlepszy czas na wyjazd", "g_rhodes-on-a-budget": "Rodos tanio", "g_shopping-in-rhodes": "Zakupy na Rodos", "g_hidden-places-in-rhodes": "Ukryte miejsca na Rodos", "g_symi-day-trip-from-rhodes": "Jednodniowa wycieczka na Symi", "g_rhodes-private-boat-hire": "Wynajem prywatnej łodzi",
  t_beach: "Rejs z przystankami na kąpiel", t_symi: "Wycieczka na Symi", t_lindosb: "Rejs do Lindos", t_sunset: "Rejs o zachodzie słońca", t_walk: "Spacer po Starym Mieście", t_water: "Bilety do aquaparku", t_butter: "Wycieczka do Doliny Motyli", t_jeep: "Jeep safari", t_dive: "Nurkowanie",
  h_beach: "Najlepsze plaże", x_beach: "Po krystaliczną wodę jedź na wschód: Anthony Quinn Bay, Tsambika i zatoka św. Pawła w Lindos. Po wiatr i fale – Prasonisi na samym południu.",
  h_boat: "Rejsy", x_boat: "Klasyka to całodniowy rejs na Symi. Lindos łodzią i rejs o zachodzie słońca też są świetne – albo wynajmij prywatną łódź.",
  h_car: "Wynajem auta", x_car: "Samochodem najłatwiej zobaczyć południe i zachodnie wybrzeże. Wyślij nam daty na WhatsAppie, a prześlemy opcje.",
  h_old: "Stare Miasto", x_old: "Zacznij od Ulicy Rycerzy i Pałacu Wielkiego Mistrza, a potem zgub się w uliczkach. Przyjdź wcześnie lub o zachodzie słońca – chłodniej i spokojniej.",
  h_lindos: "Lindos", x_lindos: "Wejdź na Akropol rano przed upałem, a potem wykąp się w zatoce św. Pawła. Autem (około godziny) lub łodzią.",
  h_stay: "Gdzie nocować", x_stay: "Miasto Rodos dla historii i restauracji, Faliraki dla życia nocnego, Lindos dla romantyków, Kolymbia i Ixia dla spokojniejszych plaż.",
  h_kids: "Z dziećmi", x_kids: "Płytkie piaszczyste plaże jak Tsambika, aquapark w Faliraki i dzień na łodzi – to hity u dzieci.",
  h_night: "Życie nocne", x_night: "Faliraki to imprezowe miasto; na Starym Mieście i w Mandraki są spokojne bary. Nasze bary partnerskie są na stronie Polecane.",
  h_food: "Gdzie zjeść", x_food: "Oto restauracje i bary plażowe, z którymi współpracujemy – ze zdjęciami, godzinami otwarcia i dojazdem.",
  h_air: "Lotnisko", x_air: "Odbierz auto na lotnisku albo zarezerwuj transfer prosto do hotelu.",
  h_when: "Kiedy jechać", x_when: "Czerwiec i wrzesień są idealne: ciepłe morze i mniej ludzi. Lipiec i sierpień są gorące i zatłoczone.",
  h_budget: "Rodos tanio", x_budget: "Darmowe plaże, Stare Miasto pieszo i lokalne tawerny pozwalają wydać niewiele.",
  h_shop: "Zakupy", x_shop: "Nowe miasto przy Mandraki ma duże marki; Stare Miasto to pamiątki i wyroby ze skóry.",
  h_sim: "Internet", x_sim: "Z eSIM masz internet od razu po wylądowaniu.",
  h_hidden: "Ukryte Rodos", x_hidden: "Dolina Motyli, zamek Monolithos i wioski zachodniego wybrzeża – tam chodzą miejscowi.",
  p_old_h: "Stare Miasto i Mandraki", p_old_t: "Ulica Rycerzy, Pałac Wielkiego Mistrza i kolacja w obrębie murów.",
  p_lindos_h: "Lindos i zatoka św. Pawła", p_lindos_t: "Rano Akropol, potem kąpiel w zatoce.",
  p_east_h: "Plaże wschodniego wybrzeża", p_east_t: "Źródła Kallithea, Anthony Quinn Bay i Tsambika: pływanie, snorkeling i od nowa.",
  p_symi_h: "Rejs na Symi", p_symi_t: "Pastelowe domy, spokojny port i długi obiad nad wodą.",
  p_south_h: "Dzikie południe i Prasonisi", p_south_t: "Tam, gdzie spotykają się dwa morza – kitesurferzy, wydmy i puste plaże.",
  p_sunset_h: "Rejs o zachodzie słońca", p_sunset_t: "Spokojny wieczór na morzu z drinkiem w ręku.",
  p_west_h: "Zachodnie wybrzeże i Dolina Motyli", p_west_t: "Spacer cienistą doliną, starożytne Kamiros i zamek Monolithos o zachodzie słońca.",
  p_night_h: "Noce w Faliraki", p_night_t: "W dzień plaża, w nocy bary i kluby.",
  p_kids_h: "Dzień w aquaparku", p_kids_t: "Zjeżdżalnie dla dzieci, cień dla dorosłych.",
  p_dive_h: "Snorkeling albo nurkowanie", p_dive_t: "Spróbuj nurkowania w czystej wodzie przy Kallithei.",
  kw: { plan: "plan|dni|tydzień|trasa|zwiedzanie", beach: "plaż|kąpiel|pływ|piasek|zatok", boat: "łód|rejs|statek|wysp|żagl", car: "auto|samochód|wynaj|jazd|parking|skuter", old: "stare miasto|rycer|zamek|histori|pałac|mury|muzeum", lindos: "lindos|akropol", stay: "hotel|nocleg|spać|zakwater|okolic", kids: "dzieci|dziecko|rodzin|aquapark", night: "noc|bar|klub|impreza", food: "jedzenie|zjeść|restaurac|kolacj|obiad|tawern|ryb", air: "lotnisk|transfer|taksówk|przylot", when: "kiedy|pogod|miesiąc|sezon|gorąco|deszcz", budget: "tanio|tani|budżet|pieniądze|cena|koszt", shop: "zakup|sklep|pamiątk|kupić", sim: "internet|wifi|dane|roaming", hidden: "ukryt|sekret|spokojn|lokaln" }
},
cs: {
  b1: "Yassou! Jsem Kapetan Nikos.", b2: "Potřebujete plán na Rhodos? Zeptejte se mě.", op: "Chat s Kapetanem Nikosem, vaším průvodcem po Rhodu", sub: "Váš průvodce po Rhodu · odpovídá během vteřin", cl: "Zavřít", ph: "Zeptejte se Kapetana Nikose na cokoli…", snd: "Odeslat",
  fine: "Některé odkazy jsou partnerské: můžeme získat provizi, bez dalších nákladů pro vás.",
  gh: "Yassou, vítejte na palubě!", gt: "Jsem Kapetan Nikos a celý život se plavím kolem Rhodu. Zeptejte se na cokoli – nebo vám naplánuji dny.",
  pb: "Naplánuj mi výlet", ab: "Mám otázku", ag: "Klidně – napište níže nebo klepněte na téma.",
  plh: "Naplánujme váš výlet", qd: "Jak dlouho zůstáváte?", dd: ["1–2 dny", "3–4 dny", "5–7 dní", "Týden nebo víc"],
  ql: "Skvělé. Co máte rádi? Vyberte, kolik chcete.", lv: ["Pláže", "Historie", "Výlety lodí", "Příroda", "Jídlo", "Noční život", "Děti"], dn: "Hotovo", spr: "Překvap mě",
  qc: "Budete mít auto?", y: "Ano", n: "Ne", mb: "Ještě nevím",
  pt: "Váš plán na {n} dní na Rhodu", ps: "Klepněte na kartu a rezervujte nebo si přečtěte víc.", dy: "Den",
  eh: "Aby to bylo snadné", cy: "Auto si zarezervujte včas – v červenci a srpnu se vyprodají.", cm: "Na jih a západní pobřeží je auto mnohem pohodlnější. Zeptejte se nás na WhatsAppu – nezávazně.", cn: "Bez auta? Výlety a transfer pokryjí vše výše.", bs: "Nejlepší místo k ubytování pro vás: {a}.",
  hu: "Chcete, aby to zkontroloval skutečný člověk? Pošlete nám plán na WhatsApp.", uk: "To ještě nevím – ale naše komunita ano. Nebo vyberte téma níže.",
  kT: "Výlet", kG: "Průvodce", kH: "Hotely", kW: "WhatsApp", kP: "Naši partneři", kX: "Transfer", kE: "eSIM", kC: "Komunita",
  rc: "Půjčení auta – napište nám na WhatsApp", pr: "Restaurace a bary, které doporučujeme", tr: "Transfer z letiště do hotelu", es: "eSIM pro Řecko – internet hned po přistání", fb: "Zeptejte se ve facebookové skupině Rhodes Travellers", wm: "Napište nám na WhatsApp", sp2: "Poslat můj plán Rhodes Travellers", hi: "Hotely: {a}", fh: "Najít hotel na Rhodu",
  town: "město Rhodos", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindos",
  "g_best-beaches-in-rhodes": "Nejkrásnější pláže Rhodu", "g_rhodes-boat-trips": "Výlety lodí z Rhodu", "g_driving-and-parking-in-rhodes": "Řízení a parkování", "g_rhodes-scenic-drives": "Nejkrásnější trasy", "g_rhodes-old-town-guide": "Staré město na Rhodu", "g_lindos-guide": "Průvodce po Lindu", "g_where-to-stay-in-rhodes": "Kde se ubytovat na Rhodu", "g_rhodes-all-inclusive-hotels": "Hotely all inclusive", "g_rhodes-with-kids": "Rhodos s dětmi", "g_rhodes-hotels-with-water-parks": "Hotely s aquaparkem", "g_rhodes-nightlife": "Noční život na Rhodu", "g_rhodes-airport-car-rental": "Půjčovna aut na letišti", "g_best-time-to-visit-rhodes": "Nejlepší doba k návštěvě", "g_rhodes-on-a-budget": "Rhodos levně", "g_shopping-in-rhodes": "Nákupy na Rhodu", "g_hidden-places-in-rhodes": "Skrytá místa na Rhodu", "g_symi-day-trip-from-rhodes": "Celodenní výlet na Symi", "g_rhodes-private-boat-hire": "Pronájem soukromé lodi",
  t_beach: "Výlet lodí se zastávkami na koupání", t_symi: "Výlet na Symi", t_lindosb: "Výlet lodí do Lindu", t_sunset: "Plavba při západu slunce", t_walk: "Procházka Starým městem", t_water: "Vstupenky do aquaparku", t_butter: "Výlet do Údolí motýlů", t_jeep: "Jeep safari", t_dive: "Potápění",
  h_beach: "Nejlepší pláže", x_beach: "Za průzračnou vodou jeďte na východ: Anthony Quinn Bay, Tsambika a zátoka sv. Pavla v Lindu. Za větrem a vlnami Prasonisi na samém jihu.",
  h_boat: "Výlety lodí", x_boat: "Klasikou je celodenní výlet na Symi. Lindos lodí a plavba při západu slunce jsou také skvělé – nebo si pronajměte soukromou loď.",
  h_car: "Půjčení auta", x_car: "Autem nejsnáze poznáte jih a západní pobřeží. Pošlete nám termíny na WhatsApp a my vám pošleme možnosti.",
  h_old: "Staré město", x_old: "Začněte v Rytířské ulici a u Paláce velmistrů a pak se ztraťte v uličkách. Přijďte brzy nebo při západu slunce – je chladněji a klidněji.",
  h_lindos: "Lindos", x_lindos: "Vystoupejte ráno před vedrem na Akropoli a pak se vykoupejte v zátoce sv. Pavla. Autem (asi hodina) nebo lodí.",
  h_stay: "Kde se ubytovat", x_stay: "Město Rhodos pro historii a restaurace, Faliraki pro noční život, Lindos pro romantiku, Kolymbia a Ixia pro klidnější pláže.",
  h_kids: "S dětmi", x_kids: "Mělké písečné pláže jako Tsambika, aquapark ve Faliraki a den na lodi – to děti baví nejvíc.",
  h_night: "Noční život", x_night: "Faliraki je město zábavy; ve Starém městě a v Mandraki jsou klidné bary. Naše partnerské bary najdete na stránce Doporučujeme.",
  h_food: "Kde se najíst", x_food: "Tady jsou restaurace a plážové bary, se kterými spolupracujeme – s fotkami, otevírací dobou a navigací.",
  h_air: "Letiště", x_air: "Vyzvedněte si auto na letišti, nebo si zarezervujte transfer přímo do hotelu.",
  h_when: "Kdy jet", x_when: "Červen a září jsou ideální: teplé moře a méně lidí. Červenec a srpen jsou horké a plné.",
  h_budget: "Rhodos levně", x_budget: "Pláže zdarma, Staré město pěšky a místní taverny vás vyjdou levně.",
  h_shop: "Nákupy", x_shop: "Nové město u Mandraki má velké značky; Staré město je na suvenýry a kůži.",
  h_sim: "Internet", x_sim: "S eSIM jste online hned po přistání.",
  h_hidden: "Skrytý Rhodos", x_hidden: "Údolí motýlů, hrad Monolithos a vesnice na západním pobřeží – tam chodí místní.",
  p_old_h: "Staré město a Mandraki", p_old_t: "Rytířská ulice, Palác velmistrů a večeře uvnitř hradeb.",
  p_lindos_h: "Lindos a zátoka sv. Pavla", p_lindos_t: "Ráno Akropole, potom koupání v zátoce.",
  p_east_h: "Pláže východního pobřeží", p_east_t: "Prameny Kallithea, Anthony Quinn Bay a Tsambika: plavání, šnorchlování a znovu.",
  p_symi_h: "Celodenní plavba na Symi", p_symi_t: "Pastelové domy, klidný přístav a dlouhý oběd u vody.",
  p_south_h: "Divoký jih a Prasonisi", p_south_t: "Kde se setkávají dvě moře – kitesurfaři, duny a prázdné pláže.",
  p_sunset_h: "Plavba při západu slunce", p_sunset_t: "Pohodový večer na moři se skleničkou v ruce.",
  p_west_h: "Západní pobřeží a Údolí motýlů", p_west_t: "Procházka stinným údolím, antický Kamiros a hrad Monolithos při západu slunce.",
  p_night_h: "Noci ve Faliraki", p_night_t: "Přes den pláž, v noci bary a kluby.",
  p_kids_h: "Den v aquaparku", p_kids_t: "Skluzavky pro děti, stín pro dospělé.",
  p_dive_h: "Šnorchlování nebo potápění", p_dive_t: "Vyzkoušejte potápění v průzračné vodě u Kallithey.",
  kw: { plan: "plán|dny|dní|týden|trasa", beach: "pláž|koupání|plavat|písek|zátok", boat: "loď|lodí|plavb|ostrov|výlet lodí", car: "auto|půjčit|půjčovn|řídit|parkov|skútr", old: "staré město|rytíř|hrad|histori|palác|hradby|muzeum", lindos: "lindos|lindu|akropol", stay: "hotel|ubytov|spát|oblast", kids: "děti|dítě|rodin|aquapark", night: "noc|bar|klub|párty|zábav", food: "jídlo|najíst|restaurac|večeř|oběd|tavern|ryb", air: "letiště|transfer|taxi|přílet", when: "kdy|počasí|měsíc|sezón|horko|déšť", budget: "levn|rozpočet|peníze|cena|stojí", shop: "nákup|obchod|suvenýr|koupit", sim: "internet|wifi|data|roaming", hidden: "skryt|tajn|klidn|místní" }
},
hu: {
  b1: "Yassou! Kapetan Nikos vagyok.", b2: "Terv kell Rodoszra? Kérdezz engem.", op: "Csevegés Kapetan Nikosszal, a rodoszi idegenvezetőddel", sub: "Rodoszi idegenvezetőd · másodpercek alatt válaszol", cl: "Bezárás", ph: "Kérdezz bármit Kapetan Nikostól…", snd: "Küldés",
  fine: "Egyes linkek partnerlinkek: jutalékot kaphatunk, neked ez nem kerül többe.",
  gh: "Yassou, üdv a fedélzeten!", gt: "Kapetan Nikos vagyok, egész életemben Rodosz körül hajóztam. Kérdezz bármit – vagy hadd tervezzem meg a napjaidat.",
  pb: "Tervezd meg az utam", ab: "Kérdésem van", ag: "Csak nyugodtan – írd be lent, vagy válassz egy témát.",
  plh: "Tervezzük meg az utad", qd: "Meddig maradsz?", dd: ["1–2 nap", "3–4 nap", "5–7 nap", "Egy hét vagy több"],
  ql: "Remek. Mit szeretsz? Válassz, amennyit csak akarsz.", lv: ["Strandok", "Történelem", "Hajókirándulások", "Természet", "Ételek", "Éjszakai élet", "Gyerekek"], dn: "Kész", spr: "Lepj meg",
  qc: "Lesz autód?", y: "Igen", n: "Nem", mb: "Még nem tudom",
  pt: "{n} napos rodoszi terved", ps: "Koppints egy kártyára a foglaláshoz vagy a részletekhez.", dy: "nap",
  eh: "Hogy minden egyszerű legyen", cy: "Foglalj autót időben – júliusban és augusztusban elfogynak.", cm: "Délre és a nyugati partra autóval sokkal kényelmesebb. Kérdezz minket WhatsAppon – kötelezettség nélkül.", cn: "Nincs autód? A kirándulások és egy transzfer mindent lefednek.", bs: "A legjobb szállás helye neked: {a}.",
  hu: "Szeretnéd, hogy egy valódi ember is átnézze? Küldd el nekünk a tervet WhatsAppon.", uk: "Ezt még nem tudom – de a közösségünk igen. Vagy válassz alább egy témát.",
  kT: "Program", kG: "Útmutató", kH: "Szállodák", kW: "WhatsApp", kP: "Partnereink", kX: "Transzfer", kE: "eSIM", kC: "Közösség",
  rc: "Autóbérlés – írj nekünk WhatsAppon", pr: "Éttermek és bárok, amiket ajánlunk", tr: "Reptéri transzfer a szállodába", es: "Görög eSIM – internet a landolástól", fb: "Kérdezd a Rhodes Travellers Facebook-csoportot", wm: "Írj nekünk WhatsAppon", sp2: "Tervem elküldése a Rhodes Travellersnek", hi: "Szállodák: {a}", fh: "Szálloda keresése Rodoszon",
  town: "Rodosz városa", faliraki: "Faliraki", kolymbia: "Kolymbia", lindos: "Lindosz",
  "g_best-beaches-in-rhodes": "Rodosz legszebb strandjai", "g_rhodes-boat-trips": "Hajókirándulások Rodoszról", "g_driving-and-parking-in-rhodes": "Vezetés és parkolás", "g_rhodes-scenic-drives": "A legszebb autós útvonalak", "g_rhodes-old-town-guide": "Rodosz óvárosa", "g_lindos-guide": "Lindosz útmutató", "g_where-to-stay-in-rhodes": "Hol szálljunk meg Rodoszon", "g_rhodes-all-inclusive-hotels": "All inclusive szállodák", "g_rhodes-with-kids": "Rodosz gyerekekkel", "g_rhodes-hotels-with-water-parks": "Szállodák élményfürdővel", "g_rhodes-nightlife": "Éjszakai élet Rodoszon", "g_rhodes-airport-car-rental": "Autóbérlés a reptéren", "g_best-time-to-visit-rhodes": "A legjobb utazási időszak", "g_rhodes-on-a-budget": "Rodosz olcsón", "g_shopping-in-rhodes": "Vásárlás Rodoszon", "g_hidden-places-in-rhodes": "Rodosz rejtett helyei", "g_symi-day-trip-from-rhodes": "Egynapos kirándulás Szimire", "g_rhodes-private-boat-hire": "Privát hajóbérlés",
  t_beach: "Hajókirándulás fürdőzéssel", t_symi: "Egynapos kirándulás Szimire", t_lindosb: "Hajóval Lindoszba", t_sunset: "Naplementés hajóút", t_walk: "Gyalogos óvárosi séta", t_water: "Élményfürdő jegyek", t_butter: "Kirándulás a Pillangók völgyébe", t_jeep: "Dzsipszafari", t_dive: "Búvárkodás",
  h_beach: "Legjobb strandok", x_beach: "Kristálytiszta vízért menj keletre: Anthony Quinn Bay, Tsambika és a Szent Pál-öböl Lindoszban. Szélhez és hullámokhoz Prasonisi a legdélebben.",
  h_boat: "Hajókirándulások", x_boat: "A klasszikus az egynapos szimi kirándulás. Lindosz hajóval és egy naplementés hajóút is szuper – vagy bérelj privát hajót.",
  h_car: "Autóbérlés", x_car: "Autóval a legkönnyebb bejárni a délt és a nyugati partot. Küldd el a dátumaidat WhatsAppon, és küldünk ajánlatokat.",
  h_old: "Óváros", x_old: "Kezdd a Lovagok utcájával és a Nagymesteri palotával, aztán tévedj el a sikátorokban. Menj korán vagy naplementekor – hűvösebb és csendesebb.",
  h_lindos: "Lindosz", x_lindos: "Reggel a hőség előtt mássz fel az Akropoliszra, utána fürödj a Szent Pál-öbölben. Autóval (kb. egy óra) vagy hajóval.",
  h_stay: "Hol szálljunk meg", x_stay: "Rodosz városa a történelemért és az éttermekért, Faliraki a bulikért, Lindosz a romantikáért, Kolymbia és Ixia a csendesebb strandokért.",
  h_kids: "Gyerekekkel", x_kids: "A sekély homokos strandok, mint Tsambika, a faliraki élményfürdő és egy hajós nap a gyerekek kedvencei.",
  h_night: "Éjszakai élet", x_night: "Faliraki a bulik városa; az óvárosban és Mandrakiban nyugodt bárok vannak. Partnerbárjaink az Ajánlott oldalon.",
  h_food: "Hol együnk", x_food: "Íme az éttermek és strandbárok, amelyekkel együttműködünk – fotókkal, nyitvatartással és útvonallal.",
  h_air: "Repülőtér", x_air: "Vegyél át autót a reptéren, vagy foglalj transzfert egyenesen a szállodába.",
  h_when: "Mikor utazzunk", x_when: "A június és a szeptember a legjobb: meleg tenger, kevesebb ember. Július és augusztus forró és zsúfolt.",
  h_budget: "Rodosz olcsón", x_budget: "Ingyenes strandok, gyalog az óváros és helyi tavernák – így olcsó marad.",
  h_shop: "Vásárlás", x_shop: "A Mandraki körüli újvárosban vannak a nagy márkák; az óváros a szuvenírek és a bőráruk helye.",
  h_sim: "Internet", x_sim: "eSIM-mel már landoláskor online vagy.",
  h_hidden: "Rejtett Rodosz", x_hidden: "A Pillangók völgye, Monolithos vára és a nyugati part falvai – ide járnak a helyiek.",
  p_old_h: "Óváros és Mandraki", p_old_t: "A Lovagok utcája, a Nagymesteri palota és vacsora a falakon belül.",
  p_lindos_h: "Lindosz és a Szent Pál-öböl", p_lindos_t: "Reggel az Akropolisz, utána fürdés az öbölben.",
  p_east_h: "A keleti part strandjai", p_east_t: "Kallithea-források, Anthony Quinn Bay és Tsambika: úszás, sznorkelezés, ismétlés.",
  p_symi_h: "Egynapos hajóút Szimire", p_symi_t: "Pasztellszínű házak, csendes kikötő és hosszú ebéd a víz mellett.",
  p_south_h: "A vad dél és Prasonisi", p_south_t: "Ahol két tenger találkozik – kiteszörfösök, dűnék és üres strandok.",
  p_sunset_h: "Naplementés hajóút", p_sunset_t: "Nyugodt este a tengeren, itallal a kézben.",
  p_west_h: "Nyugati part és a Pillangók völgye", p_west_t: "Árnyas völgyi séta, az ókori Kamirosz és Monolithos vára naplementekor.",
  p_night_h: "Faliraki éjszakái", p_night_t: "Nappal strand, éjjel bárok és klubok.",
  p_kids_h: "Nap az élményfürdőben", p_kids_t: "Csúszdák a gyerekeknek, árnyék a felnőtteknek.",
  p_dive_h: "Sznorkelezés vagy búvárkodás", p_dive_t: "Próbáld ki a búvárkodást Kallithea tiszta vizében.",
  kw: { plan: "terv|útiterv|napo|hét|útvonal", beach: "strand|fürd|úsz|homok|öböl", boat: "hajó|sétahajó|vitorl|sziget", car: "autó|bérl|vezet|parkol|robogó", old: "óváros|lovag|vár|történel|palota|múzeum", lindos: "lindos|akropolisz", stay: "szálloda|szállás|hotel|aludni|megszáll|környék", kids: "gyerek|család|baba|élményfürdő", night: "éjszak|bár|klub|buli", food: "étel|enni|étterem|vacsor|ebéd|taverna|hal", air: "repülőtér|reptér|transzfer|taxi|érkez|járat", when: "mikor|időjárás|hónap|szezon|meleg|eső", budget: "olcsó|költségvetés|pénz|kerül", shop: "vásárl|bolt|szuvenír|venni", sim: "internet|wifi|adat|roaming", hidden: "rejtett|titkos|csendes|helyi" }
},
el: {
  b1: "Γεια σου! Είμαι ο Καπετάν Νίκος.", b2: "Θέλεις πρόγραμμα για τη Ρόδο; Ρώτα με.", op: "Συνομιλία με τον Καπετάν Νίκο, τον οδηγό σου στη Ρόδο", sub: "Ο οδηγός σου στη Ρόδο · απαντά σε δευτερόλεπτα", cl: "Κλείσιμο", ph: "Ρώτα τον Καπετάν Νίκο ό,τι θέλεις…", snd: "Αποστολή",
  fine: "Κάποιοι σύνδεσμοι είναι συνεργατών: μπορεί να λάβουμε προμήθεια, χωρίς επιπλέον κόστος για σένα.",
  gh: "Γεια σου, καλώς ήρθες στο κατάστρωμα!", gt: "Είμαι ο Καπετάν Νίκος και ταξιδεύω γύρω από τη Ρόδο όλη μου τη ζωή. Ρώτα με ό,τι θέλεις – ή άσε με να σου οργανώσω τις μέρες.",
  pb: "Οργάνωσε το ταξίδι μου", ab: "Έχω μια ερώτηση", ag: "Πες μου – γράψε παρακάτω ή διάλεξε ένα θέμα.",
  plh: "Ας οργανώσουμε το ταξίδι σου", qd: "Πόσο καιρό μένεις;", dd: ["1–2 μέρες", "3–4 μέρες", "5–7 μέρες", "Μία εβδομάδα ή περισσότερο"],
  ql: "Ωραία. Τι σου αρέσει; Διάλεξε όσα θέλεις.", lv: ["Παραλίες", "Ιστορία", "Κρουαζιέρες", "Φύση", "Φαγητό", "Νυχτερινή ζωή", "Παιδιά"], dn: "Έτοιμο", spr: "Ξάφνιασέ με",
  qc: "Θα έχεις αυτοκίνητο;", y: "Ναι", n: "Όχι", mb: "Δεν ξέρω ακόμα",
  pt: "Το πρόγραμμά σου για {n} μέρες στη Ρόδο", ps: "Πάτα μια κάρτα για κράτηση ή περισσότερες πληροφορίες.", dy: "Μέρα",
  eh: "Για να είναι εύκολο", cy: "Κλείσε αυτοκίνητο νωρίς – τον Ιούλιο και τον Αύγουστο εξαντλούνται.", cm: "Για τον νότο και τη δυτική ακτή το αυτοκίνητο είναι πολύ πιο βολικό. Ρώτα μας στο WhatsApp – χωρίς δέσμευση.", cn: "Χωρίς αυτοκίνητο; Οι εκδρομές και ένα transfer καλύπτουν όλα τα παραπάνω.", bs: "Η καλύτερη περιοχή για διαμονή για σένα: {a}.",
  hu: "Θέλεις να το δει και ένας άνθρωπος; Στείλε μας το πρόγραμμα στο WhatsApp.", uk: "Αυτό δεν το ξέρω ακόμα – η κοινότητά μας όμως το ξέρει. Ή διάλεξε ένα θέμα παρακάτω.",
  kT: "Εκδρομή", kG: "Οδηγός", kH: "Ξενοδοχεία", kW: "WhatsApp", kP: "Οι συνεργάτες μας", kX: "Μεταφορά", kE: "eSIM", kC: "Κοινότητα",
  rc: "Ενοικίαση αυτοκινήτου – γράψε μας στο WhatsApp", pr: "Εστιατόρια και μπαρ που προτείνουμε", tr: "Μεταφορά από το αεροδρόμιο στο ξενοδοχείο", es: "eSIM για Ελλάδα – ίντερνετ από την προσγείωση", fb: "Ρώτα στην ομάδα Rhodes Travellers στο Facebook", wm: "Γράψε μας στο WhatsApp", sp2: "Στείλε το πρόγραμμά μου στους Rhodes Travellers", hi: "Ξενοδοχεία: {a}", fh: "Βρες ξενοδοχείο στη Ρόδο",
  town: "Πόλη της Ρόδου", faliraki: "Φαληράκι", kolymbia: "Κολύμπια", lindos: "Λίνδος",
  "g_best-beaches-in-rhodes": "Οι καλύτερες παραλίες της Ρόδου", "g_rhodes-boat-trips": "Κρουαζιέρες από τη Ρόδο", "g_driving-and-parking-in-rhodes": "Οδήγηση και στάθμευση", "g_rhodes-scenic-drives": "Οι πιο όμορφες διαδρομές", "g_rhodes-old-town-guide": "Η Παλιά Πόλη της Ρόδου", "g_lindos-guide": "Οδηγός για τη Λίνδο", "g_where-to-stay-in-rhodes": "Πού να μείνεις στη Ρόδο", "g_rhodes-all-inclusive-hotels": "Ξενοδοχεία all inclusive", "g_rhodes-with-kids": "Ρόδος με παιδιά", "g_rhodes-hotels-with-water-parks": "Ξενοδοχεία με νεροτσουλήθρες", "g_rhodes-nightlife": "Νυχτερινή ζωή στη Ρόδο", "g_rhodes-airport-car-rental": "Ενοικίαση αυτοκινήτου στο αεροδρόμιο", "g_best-time-to-visit-rhodes": "Η καλύτερη εποχή", "g_rhodes-on-a-budget": "Ρόδος οικονομικά", "g_shopping-in-rhodes": "Ψώνια στη Ρόδο", "g_hidden-places-in-rhodes": "Κρυμμένα μέρη της Ρόδου", "g_symi-day-trip-from-rhodes": "Ημερήσια εκδρομή στη Σύμη", "g_rhodes-private-boat-hire": "Ενοικίαση ιδιωτικού σκάφους",
  t_beach: "Κρουαζιέρα με στάσεις για μπάνιο", t_symi: "Ημερήσια εκδρομή στη Σύμη", t_lindosb: "Κρουαζιέρα στη Λίνδο", t_sunset: "Κρουαζιέρα στο ηλιοβασίλεμα", t_walk: "Περιήγηση με τα πόδια στην Παλιά Πόλη", t_water: "Εισιτήρια για το υδάτινο πάρκο", t_butter: "Εκδρομή στην Κοιλάδα των Πεταλούδων", t_jeep: "Τζιπ σαφάρι", t_dive: "Καταδύσεις",
  h_beach: "Οι καλύτερες παραλίες", x_beach: "Για κρυστάλλινα νερά πήγαινε ανατολικά: Άντονι Κουίν, Τσαμπίκα και ο Άγιος Παύλος στη Λίνδο. Για αέρα και κύμα, το Πρασονήσι στον νότο.",
  h_boat: "Κρουαζιέρες", x_boat: "Το κλασικό είναι η ημερήσια εκδρομή στη Σύμη. Η Λίνδος με καράβι και η κρουαζιέρα στο ηλιοβασίλεμα είναι επίσης υπέροχες – ή νοίκιασε ιδιωτικό σκάφος.",
  h_car: "Ενοικίαση αυτοκινήτου", x_car: "Με αυτοκίνητο βλέπεις πιο εύκολα τον νότο και τη δυτική ακτή. Στείλε μας τις ημερομηνίες στο WhatsApp και θα σου στείλουμε επιλογές.",
  h_old: "Παλιά Πόλη", x_old: "Ξεκίνα από την Οδό των Ιπποτών και το Παλάτι του Μεγάλου Μαγίστρου και χάσου στα σοκάκια. Πήγαινε νωρίς ή στο ηλιοβασίλεμα – πιο δροσερά και ήσυχα.",
  h_lindos: "Λίνδος", x_lindos: "Ανέβα στην Ακρόπολη το πρωί πριν τη ζέστη και μετά κολύμπησε στον Άγιο Παύλο. Με αυτοκίνητο (περίπου μία ώρα) ή με καράβι.",
  h_stay: "Πού να μείνεις", x_stay: "Η πόλη της Ρόδου για ιστορία και εστιατόρια, το Φαληράκι για νυχτερινή ζωή, η Λίνδος για ρομαντισμό, η Κολύμπια και η Ιξιά για πιο ήσυχες παραλίες.",
  h_kids: "Με παιδιά", x_kids: "Ρηχές αμμουδιές όπως η Τσαμπίκα, το υδάτινο πάρκο στο Φαληράκι και μια μέρα με καράβι είναι τα αγαπημένα των παιδιών.",
  h_night: "Νυχτερινή ζωή", x_night: "Το Φαληράκι είναι η πόλη του πάρτι· η Παλιά Πόλη και το Μανδράκι έχουν χαλαρά μπαρ. Τα συνεργαζόμενα μπαρ μας είναι στη σελίδα Προτάσεις.",
  h_food: "Πού να φας", x_food: "Αυτά είναι τα εστιατόρια και τα beach bar με τα οποία συνεργαζόμαστε – με φωτογραφίες, ωράριο και οδηγίες.",
  h_air: "Αεροδρόμιο", x_air: "Πάρε αυτοκίνητο στο αεροδρόμιο ή κλείσε μεταφορά κατευθείαν στο ξενοδοχείο.",
  h_when: "Πότε να έρθεις", x_when: "Ο Ιούνιος και ο Σεπτέμβριος είναι ιδανικοί: ζεστή θάλασσα και λιγότερος κόσμος. Ο Ιούλιος και ο Αύγουστος έχουν ζέστη και πολύ κόσμο.",
  h_budget: "Ρόδος οικονομικά", x_budget: "Δωρεάν παραλίες, η Παλιά Πόλη με τα πόδια και τοπικές ταβέρνες κρατούν το κόστος χαμηλά.",
  h_shop: "Ψώνια", x_shop: "Η νέα πόλη γύρω από το Μανδράκι έχει τις μεγάλες μάρκες· η Παλιά Πόλη είναι για σουβενίρ και δερμάτινα.",
  h_sim: "Ίντερνετ", x_sim: "Με eSIM είσαι online από τη στιγμή που προσγειώνεσαι.",
  h_hidden: "Η κρυφή Ρόδος", x_hidden: "Η Κοιλάδα των Πεταλούδων, το κάστρο της Μονολίθου και τα χωριά της δυτικής ακτής – εκεί πάνε οι ντόπιοι.",
  p_old_h: "Παλιά Πόλη και Μανδράκι", p_old_t: "Η Οδός των Ιπποτών, το Παλάτι του Μεγάλου Μαγίστρου και δείπνο μέσα στα τείχη.",
  p_lindos_h: "Λίνδος και Άγιος Παύλος", p_lindos_t: "Η Ακρόπολη το πρωί, μετά μπάνιο στον κόλπο.",
  p_east_h: "Παραλίες της ανατολικής ακτής", p_east_t: "Λουτρά Καλλιθέας, Άντονι Κουίν και Τσαμπίκα: κολύμπι, snorkeling και ξανά.",
  p_symi_h: "Ημερήσια κρουαζιέρα στη Σύμη", p_symi_t: "Σπίτια σε παστέλ χρώματα, ήσυχο λιμάνι και μεγάλο μεσημεριανό δίπλα στο νερό.",
  p_south_h: "Ο άγριος νότος και το Πρασονήσι", p_south_t: "Εκεί που συναντιούνται δύο θάλασσες – kitesurfers, αμμόλοφοι και άδειες παραλίες.",
  p_sunset_h: "Κρουαζιέρα στο ηλιοβασίλεμα", p_sunset_t: "Ένα χαλαρό βράδυ στη θάλασσα με ένα ποτό στο χέρι.",
  p_west_h: "Δυτική ακτή και Κοιλάδα των Πεταλούδων", p_west_t: "Βόλτα σε σκιερή κοιλάδα, η αρχαία Κάμειρος και το κάστρο της Μονολίθου στο ηλιοβασίλεμα.",
  p_night_h: "Νύχτες στο Φαληράκι", p_night_t: "Παραλία τη μέρα, μπαρ και κλαμπ τη νύχτα.",
  p_kids_h: "Μέρα στο υδάτινο πάρκο", p_kids_t: "Νεροτσουλήθρες για τα παιδιά, σκιά για τους μεγάλους.",
  p_dive_h: "Snorkeling ή κατάδυση", p_dive_t: "Δοκίμασε κατάδυση στα καθαρά νερά της Καλλιθέας.",
  kw: { plan: "πρόγραμμα|μέρες|ημέρες|εβδομάδα|διαδρομή", beach: "παραλία|παραλίες|μπάνιο|κολύμπι|άμμο|κόλπο", boat: "καράβι|σκάφος|κρουαζιέρα|βάρκα|σύμη|νησί", car: "αυτοκίνητο|αμάξι|ενοικίαση|νοικιάσω|οδήγηση|πάρκινγκ|μηχανάκι", old: "παλιά πόλη|ιππότ|κάστρο|ιστορία|παλάτι|τείχη|μουσείο", lindos: "λίνδο|ακρόπολη", stay: "ξενοδοχεί|διαμονή|μείνω|κοιμηθ|περιοχή", kids: "παιδ|οικογένεια|μωρό|υδάτινο", night: "νύχτα|νυχτεριν|μπαρ|κλαμπ|πάρτι", food: "φαγητό|φάω|εστιατόριο|ταβέρνα|ψάρι|δείπνο", air: "αεροδρόμιο|μεταφορά|ταξί|άφιξη|πτήση", when: "πότε|καιρός|μήνα|εποχή|ζέστη|βροχή", budget: "φθηνά|φτηνά|οικονομικ|λεφτά|τιμή|κόστος", shop: "ψώνια|μαγαζ|σουβενίρ|αγοράσω", sim: "ίντερνετ|internet|wifi|δεδομένα|roaming", hidden: "κρυφ|μυστικ|ήσυχ|ντόπι" }
}
};
(function () {
  "use strict";
  if (window.__nikos) return; window.__nikos = 1;
  var me = document.currentScript, BASE = me ? me.src.replace(/nikos\.js.*$/, "") : "/";
  // chat language: the page language, unless the visitor picked another one in the chat on a page in this language
  var PAGE = (document.documentElement.lang || "en").slice(0, 2).toLowerCase(), LANG = PAGE, RTL, ROOT, SUB, WA = "306996846590";
  function setLang(l) { LANG = STR[l] ? l : "en"; RTL = LANG === "he"; ROOT = BASE + (LANG === "en" ? "" : LANG + "/"); SUB = "captain" + (LANG === "en" ? "" : "-" + LANG); }
  var saved = ""; try { saved = (localStorage.getItem("nk-lang") || "").split(":"); } catch (e) {}
  setLang(saved[1] === PAGE && STR[saved[0]] ? saved[0] : PAGE);
  var LNAME = { en: "English", he: "עברית", de: "Deutsch", fr: "Français", it: "Italiano", es: "Español", nl: "Nederlands", sv: "Svenska", no: "Norsk", da: "Dansk", fi: "Suomi", pl: "Polski", cs: "Čeština", hu: "Magyar", el: "Ελληνικά" };
  var LWORD = { en: "Language", he: "שפה", de: "Sprache", fr: "Langue", it: "Lingua", es: "Idioma", nl: "Taal", sv: "Språk", no: "Språk", da: "Sprog", fi: "Kieli", pl: "Język", cs: "Jazyk", hu: "Nyelv", el: "Γλώσσα" };
  var HIDE = { en: "Hide the captain", he: "להסתיר את הקפטן", de: "Kapitän ausblenden", fr: "Masquer le capitaine", it: "Nascondi il capitano", es: "Ocultar al capitán", nl: "Kapitein verbergen", sv: "Dölj kaptenen", no: "Skjul kapteinen", da: "Skjul kaptajnen", fi: "Piilota kapteeni", pl: "Ukryj kapitana", cs: "Skrýt kapitána", hu: "Kapitány elrejtése", el: "Απόκρυψη καπετάνιου" };
  function t(k, v) { var s = (STR[LANG] && STR[LANG][k] != null) ? STR[LANG][k] : STR.en[k]; if (v) for (var x in v) s = s.split("{" + x + "}").join(v[x]); return s; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function qs(o) { return Object.keys(o).map(function (k) { return encodeURIComponent(k) + "=" + encodeURIComponent(o[k]); }).join("&"); }
  var GYGL = { de: "de-de", fr: "fr-fr", it: "it-it", es: "es-es", nl: "nl-nl", sv: "sv-se", no: "no-no", da: "da-dk", fi: "fi-fi", pl: "pl-pl", cs: "cs-cz", hu: "hu-hu", el: "el-gr", he: "he-il" };
  var EXPD = { de: "www.expedia.de", fr: "www.expedia.fr", it: "www.expedia.it", es: "www.expedia.es", nl: "www.expedia.nl", sv: "www.expedia.se", no: "www.expedia.no", da: "www.expedia.dk", fi: "www.expedia.fi" };
  function tp(trs, p, c, u) { return "https://tp.media/r?" + qs({ campaign_id: c, marker: "312658", p: p, sub_id: SUB, trs: trs, u: u }); }
  function gyg(q) { return "https://www.getyourguide.com/" + (GYGL[LANG] ? GYGL[LANG] + "/" : "") + "s/?" + qs({ q: q, partner_id: "UFE9XFV", cmp: SUB }); }
  function wa(m) { return "https://wa.me/" + WA + "?text=" + encodeURIComponent(m); }
  var WAHI = "Hi Rhodes Travellers! ";
  function G(slug) { return { k: "kG", c: "", t: t("g_" + slug), u: ROOT + "guides/" + slug + "/" }; }
  function T(id, q) { return { k: "kT", c: "t", t: t("t_" + id), u: gyg(q) }; }
  function H(dest, label) { return { k: "kH", c: "h", t: label, u: tp("489655", "8645", "594", "https://" + (EXPD[LANG] || "www.expedia.com") + "/Hotel-Search?" + qs({ destination: dest, adults: "2" })) }; }
  function CAR() { return { k: "kW", c: "w", t: t("rc"), u: wa(WAHI + "I'd like to rent a car in Rhodes. My dates: ") }; }
  function PART() { return { k: "kP", c: "p", t: t("pr"), u: ROOT + "places/" }; }
  function TRANSFER() { var wl = { fr: "fr/", de: "de/", it: "it/", es: "es/", el: "el/", pl: "pl/", sv: "sv/" }[LANG] || ""; return { k: "kX", c: "", t: t("tr"), u: tp("608671", "8919", "627", "https://www.welcomepickups.com/" + wl) }; }
  function ESIM() { return { k: "kE", c: "", t: t("es"), u: tp("608671", "8310", "541", "https://www.airalo.com/" + (LANG === "en" ? "" : (LANG === "no" ? "nb" : LANG) + "/") + "greece-esim") }; }
  function FB() { return { k: "kC", c: "", t: t("fb"), u: "https://www.facebook.com/groups/691281086357454" }; }
  var TOWN = function () { return t("town"); };

  // what Nikos knows: each topic has English keywords + keywords in the page language (STR[lang].kw)
  var KB = [
    { id: "plan", w: "plan|itinerar|days|week|schedule|route" },
    { id: "beach", w: "beach|swim|sand|snorkel|bay", c: function () { return [G("best-beaches-in-rhodes"), T("beach", "Rhodes boat trip with swimming stops"), CAR()]; } },
    { id: "boat", w: "boat|cruise|sail|yacht|symi|island", c: function () { return [T("symi", "Symi day trip from Rhodes"), T("lindosb", "Rhodes boat trip to Lindos"), T("sunset", "Rhodes sunset cruise"), G("rhodes-boat-trips")]; } },
    { id: "car", w: "car|rent|drive|driving|parking|scooter|quad|jeep", c: function () { return [CAR(), G("driving-and-parking-in-rhodes"), G("rhodes-scenic-drives")]; } },
    { id: "old", w: "old town|knight|medieval|castle|history|museum|palace|wall", c: function () { return [G("rhodes-old-town-guide"), T("walk", "Rhodes Old Town walking tour"), PART()]; } },
    { id: "lindos", w: "lindos|acropolis|st paul", c: function () { return [G("lindos-guide"), T("lindosb", "Rhodes boat trip to Lindos"), H("Lindos, Rhodes, Greece", t("hi", { a: "Lindos" }))]; } },
    { id: "stay", w: "hotel|stay|sleep|area|resort|inclusive", c: function () { return [G("where-to-stay-in-rhodes"), G("rhodes-all-inclusive-hotels"), H("Rhodes, Greece", t("fh"))]; } },
    { id: "kids", w: "kid|child|family|baby|water park|waterpark", c: function () { return [G("rhodes-with-kids"), G("rhodes-hotels-with-water-parks"), T("water", "Rhodes water park")]; } },
    { id: "night", w: "night|bar|club|party|drink|cocktail", c: function () { return [G("rhodes-nightlife"), PART()]; } },
    { id: "food", w: "food|eat|restaurant|dinner|lunch|taverna|sushi|fish", c: function () { return [PART(), G("rhodes-old-town-guide")]; } },
    { id: "air", w: "airport|transfer|taxi|arriv|flight", c: function () { return [CAR(), TRANSFER(), G("rhodes-airport-car-rental")]; } },
    { id: "when", w: "when|weather|month|season|hot|rain|temperature", c: function () { return [G("best-time-to-visit-rhodes")]; } },
    { id: "budget", w: "cheap|budget|money|save|price|cost", c: function () { return [G("rhodes-on-a-budget")]; } },
    { id: "shop", w: "shop|zara|mall|souvenir|buy", c: function () { return [G("shopping-in-rhodes")]; } },
    { id: "sim", w: "sim|internet|wifi|data|roaming", c: function () { return [ESIM()]; } },
    { id: "hidden", w: "hidden|secret|quiet|local|off the beaten", c: function () { return [G("hidden-places-in-rhodes"), T("butter", "Rhodes Valley of the Butterflies")]; } }
  ];
  function find(q) {
    var s = " " + q.toLowerCase() + " ", kw = (STR[LANG] && STR[LANG].kw) || {};
    for (var i = 0; i < KB.length; i++) {
      var words = (KB[i].w + (kw[KB[i].id] ? "|" + kw[KB[i].id] : "")).split("|");
      for (var j = 0; j < words.length; j++) if (words[j] && s.indexOf(words[j]) >= 0) return KB[i];
    }
    return null;
  }

  // the trip planner
  var LOVES = ["beaches", "history", "boats", "nature", "food", "nightlife", "kids"];
  var POOL = [
    { id: "old", tags: ["history", "food"], c: function () { return [G("rhodes-old-town-guide"), T("walk", "Rhodes Old Town walking tour"), PART()]; } },
    { id: "lindos", tags: ["history", "beaches"], c: function (car) { return car ? [G("lindos-guide")] : [T("lindosb", "Rhodes boat trip to Lindos"), G("lindos-guide")]; } },
    { id: "east", tags: ["beaches", "nature"], c: function (car) { return car ? [G("best-beaches-in-rhodes")] : [T("beach", "Rhodes boat trip with swimming stops"), G("best-beaches-in-rhodes")]; } },
    { id: "symi", tags: ["boats"], c: function () { return [T("symi", "Symi day trip from Rhodes"), G("symi-day-trip-from-rhodes")]; } },
    { id: "south", tags: ["beaches", "nature"], c: function (car) { return car ? [G("rhodes-scenic-drives")] : [T("jeep", "Rhodes jeep safari")]; } },
    { id: "sunset", tags: ["boats", "food"], c: function () { return [T("sunset", "Rhodes sunset cruise"), G("rhodes-private-boat-hire")]; } },
    { id: "west", tags: ["nature", "history"], c: function (car) { return car ? [G("hidden-places-in-rhodes")] : [T("butter", "Rhodes Valley of the Butterflies")]; } },
    { id: "night", tags: ["nightlife"], c: function () { return [G("rhodes-nightlife"), PART()]; } },
    { id: "kids", tags: ["kids"], c: function () { return [T("water", "Rhodes water park"), G("rhodes-with-kids")]; } },
    { id: "dive", tags: ["beaches", "boats"], c: function () { return [T("dive", "Rhodes scuba diving")]; } }
  ];

  var CSS = "#nk-cap,#nk-panel{font-family:inherit;-webkit-font-smoothing:antialiased}" +
    "#nk-w{--h:210px;position:fixed;right:14px;bottom:0;z-index:9990;direction:ltr}#nk-w.open #nk-hide{display:none}" +
    "#nk-cap{position:relative;border:0;background:none;padding:0;margin:0;cursor:pointer;display:flex;align-items:flex-end;gap:6px;direction:ltr}" +
    "#nk-hide{position:absolute;right:calc(var(--h) * .19 - 13px);bottom:calc(var(--h) + 4px);width:26px;height:26px;padding:0;border:2px solid #fff;border-radius:50%;background:#14263b;color:#fff;font:700 13px/1 sans-serif;cursor:pointer;display:grid;place-items:center;box-shadow:0 3px 10px rgba(0,20,35,.35);opacity:.9}" +
    "#nk-hide::before{content:'';position:absolute;inset:-9px}#nk-hide:hover{opacity:1;background:#d6336c}" +
    "#nk-cap .fc{display:none;width:58px;height:58px;border-radius:50%;background:#dcf0f4 url(" + BASE + "img/nikos-face.webp) center/cover;border:3px solid #fff;box-shadow:0 6px 18px rgba(0,20,35,.4)}" +
    "#nk-w.min{bottom:18px}#nk-w.min .f,#nk-w.min .s,#nk-w.min #nk-hide{display:none}#nk-w.min .fc{display:block}" +
    "#nk-cap .f{display:block;width:calc(var(--h)*.38);height:var(--h);background:url(" + BASE + "img/nikos-sprite.webp) 0 0/calc(var(--h)*1.9) var(--h) no-repeat;filter:drop-shadow(0 8px 10px rgba(0,20,35,.4));transform-origin:bottom center;animation:nkbob 3.2s ease-in-out infinite}" +
    "#nk-cap .f[data-p='1']{background-position:calc(var(--h)*-.38) 0;transform:scaleX(-1)}#nk-cap .f[data-p='2']{background-position:calc(var(--h)*-.76) 0}#nk-cap .f[data-p='3']{background-position:calc(var(--h)*-1.14) 0}#nk-cap .f[data-p='4']{background-position:calc(var(--h)*-1.52) 0}" +
    "#nk-cap.open .f{animation:none}#nk-cap .f.hop{animation:nkhop .45s ease}" +
    "@keyframes nkbob{0%,100%{translate:0 0}50%{translate:0 -4px}}@keyframes nkhop{40%{translate:0 -8px}}" +
    "#nk-cap .s{margin-bottom:150px;max-width:220px;background:#fff;color:#12313f;padding:10px 14px;border-radius:16px 16px 4px 16px;box-shadow:0 8px 24px rgba(0,25,40,.3);font-size:15px;line-height:1.4;text-align:start;animation:nkpop .5s 1.2s both}" +
    "#nk-cap .s b{display:block;font-weight:700}#nk-cap.open .s,#nk-cap.quiet .s,#nk-cap.wait .s{display:none}" +
    "@keyframes nkpop{from{opacity:0;transform:translateY(8px) scale(.95)}}" +
    "#nk-panel{position:fixed;right:104px;bottom:16px;z-index:9991;width:390px;height:min(640px,calc(100vh - 40px));display:flex;flex-direction:column;background:#fbf7ee;color:#12313f;border-radius:20px;box-shadow:0 24px 60px rgba(0,20,35,.45);overflow:hidden;font-size:16px;line-height:1.5;transform-origin:bottom right;transition:opacity .3s,transform .3s}" +
    "#nk-panel[hidden]{display:flex;opacity:0;transform:scale(.85) translateY(20px);pointer-events:none;visibility:hidden}" +
    "#nk-panel *{box-sizing:border-box}" +
    "#nk-panel .hd{display:flex;align-items:center;gap:12px;padding:12px 14px;background:#14263b;color:#fff}" +
    "#nk-panel .av{flex:none;width:44px;height:44px;border-radius:50%;background:#dcf0f4 url(" + BASE + "img/nikos-face.webp) center/cover;border:2px solid #fff}" +
    "#nk-panel .hd b{display:block;font-size:19px;font-weight:600}#nk-panel .hd small{display:block;font-size:13px;opacity:.8}" +
    "#nk-panel .hd{gap:10px}#nk-panel .hd>div{min-width:0}#nk-panel .hd b{white-space:nowrap}#nk-panel .hd small{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}" +
    "#nk-panel .ls{margin-inline-start:auto;flex:none;position:relative;display:flex;align-items:center}#nk-panel .ls svg{position:absolute;inset-inline-start:9px;pointer-events:none}" +
    "#nk-panel .ls select{appearance:none;-webkit-appearance:none;height:36px;max-width:114px;padding:0 12px;padding-inline-start:30px;border:1px solid rgba(255,255,255,.35);border-radius:99px;background:rgba(255,255,255,.1);color:#fff;font:inherit;font-size:14px;cursor:pointer}" +
    "#nk-panel .ls select option{color:#12313f;background:#fff}" +
    "#nk-panel .x{flex:none;width:44px;height:44px;border:0;border-radius:50%;background:rgba(255,255,255,.14);color:#fff;font-size:20px;cursor:pointer}" +
    "#nk-panel .lg{flex:1;overflow:auto;padding:14px;display:flex;flex-direction:column;gap:10px}" +
    "#nk-panel .m{display:flex;gap:8px;align-items:flex-end;max-width:94%;animation:nkpop .35s both}" +
    "#nk-panel .m .av{width:30px;height:30px;border-width:1px}" +
    "#nk-panel .b{background:#efe9da;padding:10px 13px;border-radius:16px 16px 16px 4px;min-width:0}" +
    "#nk-panel .b h4{font-size:17px;margin:0 0 4px;font-weight:700;color:#14263b}#nk-panel .b p{margin:0}" +
    "#nk-panel .m.me{align-self:flex-end}#nk-panel .m.me .b{background:#0b5d86;color:#fff;border-radius:16px 16px 4px 16px}" +
    "#nk-panel .cd{display:grid;gap:6px;margin-top:8px}" +
    "#nk-panel .lk{display:flex;align-items:center;gap:10px;padding:9px 11px;border-radius:12px;background:#fff;border:1px solid #e3d9c4;color:#12313f;text-decoration:none}" +
    "#nk-panel .lk:hover{border-color:#0b5d86}" +
    "#nk-panel .lk i{flex:none;font-style:normal;font-size:12px;font-weight:700;padding:2px 8px;border-radius:99px;background:#e6f2f7;color:#0b5d86}" +
    "#nk-panel .lk i.t{background:#fde7ef;color:#b8235a}#nk-panel .lk i.w{background:#e3f5ea;color:#167a42}#nk-panel .lk i.h{background:#fff2d9;color:#8a5a00}#nk-panel .lk i.p{background:#efe9fb;color:#5b3aa6}" +
    "#nk-panel .lk span{flex:1;font-size:15px;line-height:1.3}" +
    "#nk-panel .op{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}" +
    "#nk-panel .o{min-height:40px;padding:0 14px;border-radius:99px;border:1px solid #0b5d86;background:#fff;color:#0b5d86;cursor:pointer;font:inherit;font-size:15px;font-weight:600}" +
    "#nk-panel .o.on{background:#0b5d86;color:#fff}#nk-panel .o.go{background:#d6336c;border-color:#d6336c;color:#fff}#nk-panel .op.used{opacity:.55;pointer-events:none}" +
    "#nk-panel .ty .b{display:flex;gap:4px;padding:14px}#nk-panel .ty i{width:7px;height:7px;border-radius:50%;background:#7a8f9a;animation:nkbl 1s infinite}#nk-panel .ty i:nth-child(2){animation-delay:.15s}#nk-panel .ty i:nth-child(3){animation-delay:.3s}" +
    "@keyframes nkbl{0%,100%{opacity:.25}50%{opacity:1}}" +
    "#nk-panel .ch{display:flex;gap:6px;overflow-x:auto;padding:8px 14px 4px;scrollbar-width:none}" +
    "#nk-panel .ch button{flex:none;min-height:36px;padding:0 12px;border-radius:99px;border:1px solid #e3d9c4;background:#fff;color:#12313f;cursor:pointer;font:inherit;font-size:14px}" +
    "#nk-panel form{display:flex;gap:8px;padding:8px 14px 10px;margin:0}" +
    "#nk-panel input{flex:1;min-width:0;min-height:46px;padding:0 14px;border-radius:99px;border:1px solid #e3d9c4;background:#fff;color:#12313f;font:inherit;font-size:16px}" +
    "#nk-panel form button{flex:none;width:46px;height:46px;border-radius:50%;border:0;background:#d6336c;color:#fff;cursor:pointer;display:grid;place-items:center}" +
    "#nk-panel .fn{font-size:12px;color:#62788a;padding:0 14px 10px;margin:0}" +
    "#nk-panel :focus-visible,#nk-cap:focus-visible{outline:3px solid #d6336c;outline-offset:2px}" +
    "@media (max-width:640px){#nk-w.open{display:none}#nk-w{--h:104px;right:6px;bottom:calc(6px + env(safe-area-inset-bottom))}#nk-w.min{right:12px;bottom:calc(14px + env(safe-area-inset-bottom))}" +
    "#nk-cap .s{margin-bottom:58px;max-width:178px;padding:8px 11px;font-size:13px}#nk-cap .fc{width:50px;height:50px}" +
    "#nk-panel .hd{gap:9px;padding:10px 12px}#nk-panel .av{width:38px;height:38px}#nk-panel .hd b{font-size:17px}#nk-panel .ls select{max-width:110px;padding-inline-end:8px}" +
    "#nk-panel{inset:0;width:auto;height:auto;border-radius:0;right:0;bottom:0}#nk-panel[hidden]{transform:translateY(30px)}}" +
    "@media (prefers-reduced-motion:reduce){#nk-cap .f,#nk-cap .s,#nk-panel .m{animation:none!important}#nk-panel{transition:none}}";

  var gen = 0, wrap, cap, hide, fig, panel, lg, busy = Promise.resolve(), poseT = 0, plan = null, greeted = false;
  var ARROW = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M4 2h8v8M12 2 3 11" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
  function cards(c) { return c && c.length ? '<div class="cd">' + c.map(function (x) { return '<a class="lk" href="' + esc(x.u) + '" target="_blank" rel="noopener sponsored"><i class="' + x.c + '">' + esc(t(x.k)) + "</i><span>" + esc(x.t) + "</span>" + ARROW + "</a>"; }).join("") + "</div>" : ""; }
  function add(html, mine) { var m = document.createElement("div"); m.className = "m" + (mine ? " me" : ""); m.innerHTML = (mine ? "" : '<span class="av"></span>') + '<div class="b">' + html + "</div>"; lg.appendChild(m); lg.scrollTop = lg.scrollHeight; return m; }
  function pose(p, hold) { clearTimeout(poseT); if (fig.getAttribute("data-p") !== String(p)) { fig.setAttribute("data-p", p); fig.classList.remove("hop"); void fig.offsetWidth; fig.classList.add("hop"); } if (hold) poseT = setTimeout(function () { pose(0); }, hold); }
  function say(html, delay, p) {
    busy = busy.then(function () { return new Promise(function (r) {
      var ty = add("<i></i><i></i><i></i>"); ty.classList.add("ty"); pose(2);
      var g = gen; setTimeout(function () { ty.remove(); if (g !== gen) { r(); return; } add(html); pose(p != null ? p : (/class="cd"/.test(html) ? 1 : 0), p === 4 ? 0 : 7000); r(); }, delay || 700);
    }); });
  }
  function msg(h, txt, c, p) { say((h ? "<h4>" + esc(h) + "</h4>" : "") + "<p>" + esc(txt) + "</p>" + cards(c), 700, p); }
  function opts(list, multi) { return '<div class="op"' + (multi ? ' data-m="1"' : "") + ">" + list.map(function (o) { return '<button class="o" type="button" data-v="' + esc(o[0]) + '">' + esc(o[1]) + "</button>"; }).join("") + (multi ? '<button class="o go" type="button" data-done="1">' + esc(t("dn")) + "</button>" : "") + "</div>"; }

  function startPlan() { plan = { step: 0 }; say("<h4>" + esc(t("plh")) + "</h4><p>" + esc(t("qd")) + "</p>" + opts([[2, t("dd")[0]], [4, t("dd")[1]], [6, t("dd")[2]], [7, t("dd")[3]]]), 700, 3); }
  function pick(box, v, label) {
    if (!plan) return; box.classList.add("used"); add(esc(label), true);
    if (plan.step === 0) { plan.days = +v; plan.step = 1; say("<p>" + esc(t("ql")) + "</p>" + opts(LOVES.map(function (l, i) { return [l, t("lv")[i]]; }), true), 700, 3); }
    else if (plan.step === 1) { plan.loves = v; plan.step = 2; say("<p>" + esc(t("qc")) + "</p>" + opts([["yes", t("y")], ["no", t("n")], ["maybe", t("mb")]]), 700, 3); }
    else if (plan.step === 2) { plan.car = v; build(); }
  }
  function build() {
    var days = plan.days, loves = plan.loves, car = plan.car, hasCar = car !== "no";
    var score = function (p) { return p.tags.filter(function (x) { return loves.indexOf(x) >= 0; }).length; };
    var rest = POOL.slice(2).map(function (p, i) { return { p: p, i: i, s: score(p) }; }).filter(function (x) { return x.p.id !== "kids" || loves.indexOf("kids") >= 0; })
      .sort(function (a, b) { return b.s - a.s || a.i - b.i; }).map(function (x) { return x.p; });
    var chosen = [POOL[0]].concat(days > 1 ? [POOL[1]] : [], rest).slice(0, days);
    var names = loves.map(function (l) { return t("lv")[LOVES.indexOf(l)]; });
    say("<h4>" + esc(t("pt", { n: days })) + "</h4><p>" + esc((names.length ? names.join(", ") + ". " : "") + t("ps")) + "</p>", 900, 3);
    chosen.forEach(function (d, i) { say("<h4>" + esc(t("dy") + " " + (i + 1) + " · " + t("p_" + d.id + "_h")) + "</h4><p>" + esc(t("p_" + d.id + "_t")) + "</p>" + cards(d.c(hasCar)), 550); });
    var area = loves.indexOf("nightlife") >= 0 ? ["Faliraki, Rhodes, Greece", t("faliraki")] : loves.indexOf("kids") >= 0 ? ["Kolymbia, Rhodes, Greece", t("kolymbia")] : loves.indexOf("history") >= 0 ? ["Rhodes Town, Rhodes, Greece", TOWN()] : ["Lindos, Rhodes, Greece", t("lindos")];
    var extra = [car === "no" ? TRANSFER() : CAR(), H(area[0], t("hi", { a: area[1] })), ESIM()];
    say("<h4>" + esc(t("eh")) + "</h4><p>" + esc((car === "yes" ? t("cy") : car === "maybe" ? t("cm") : t("cn")) + " " + t("bs", { a: area[1] })) + "</p>" + cards(extra), 700);
    var summary = WAHI + "Kapetan Nikos made me a plan: " + chosen.map(function (d, i) { return "Day " + (i + 1) + " " + STR.en["p_" + d.id + "_h"]; }).join("; ") + ". Can you help me book it? My dates: ";
    say("<p>" + esc(t("hu")) + "</p>" + cards([{ k: "kW", c: "w", t: t("sp2"), u: wa(summary) }]), 600, 4);
    plan = null;
  }
  function answer(q) {
    var k = find(q);
    if (!k) { msg("", t("uk"), [FB(), { k: "kW", c: "w", t: t("wm"), u: wa(WAHI + "I have a question: " + q) }]); return; }
    topic(k);
  }
  function topic(k) { if (k.id === "plan") { startPlan(); return; } msg(t("h_" + k.id), t("x_" + k.id), k.c()); }

  function open(on) {
    panel.hidden = !on; cap.classList.toggle("open", on); wrap.classList.toggle("open", on); cap.setAttribute("aria-expanded", on ? "true" : "false");
    if (on && !greeted) { greeted = true; say("<h4>" + esc(t("gh")) + "</h4><p>" + esc(t("gt")) + "</p>" + opts([["plan", t("pb")], ["ask", t("ab")]]), 500); }
    if (on) setTimeout(function () { var i = panel.querySelector("input"); if (i && matchMedia("(min-width:641px)").matches) i.focus({ preventScroll: true }); }, 350);
    else cap.focus({ preventScroll: true });
    try { sessionStorage.setItem("nk-seen", "1"); } catch (e) {}
  }
  function render() {   // (re)draw everything that has words in it, in the current chat language
    cap.setAttribute("aria-label", t("op")); hide.setAttribute("aria-label", HIDE[LANG] || HIDE.en); hide.title = HIDE[LANG] || HIDE.en;
    cap.querySelector(".s").setAttribute("dir", RTL ? "rtl" : "ltr"); cap.querySelector(".s").innerHTML = "<b>" + esc(t("b1")) + "</b>" + esc(t("b2"));
    panel.setAttribute("aria-label", t("op")); panel.setAttribute("dir", RTL ? "rtl" : "ltr"); panel.setAttribute("lang", LANG);
    panel.innerHTML = '<div class="hd"><span class="av"></span><div><b>Kapetan Nikos</b><small>' + esc(t("sub")) + '</small></div>' +
      '<label class="ls"><svg width="15" height="15" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 12h18M12 3c2.5 2.6 3.7 5.6 3.7 9s-1.2 6.4-3.7 9c-2.5-2.6-3.7-5.6-3.7-9S9.5 5.6 12 3z" fill="none" stroke="currentColor" stroke-width="2"/></svg><select aria-label="' + esc(LWORD[LANG] || LWORD.en) + '">' +
      Object.keys(LNAME).map(function (c) { return '<option value="' + c + '"' + (c === LANG ? " selected" : "") + ' lang="' + c + '">' + LNAME[c] + "</option>"; }).join("") + "</select></label>" +
      '<button class="x" type="button" aria-label="' + esc(t("cl")) + '">✕</button></div>' +
      '<div class="lg" aria-live="polite"></div><div class="ch">' + [["plan", t("pb")]].concat(["beach", "boat", "car", "old", "lindos", "stay", "kids", "food", "air"].map(function (id) { return [id, t("h_" + id)]; })).map(function (c) { return '<button type="button" data-k="' + c[0] + '">' + esc(c[1]) + "</button>"; }).join("") + "</div>" +
      '<form><input type="text" autocomplete="off" placeholder="' + esc(t("ph")) + '" aria-label="' + esc(t("ph")) + '"><button type="submit" aria-label="' + esc(t("snd")) + '"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11 21 3l-8 18-2-7z" fill="currentColor"/></svg></button></form><p class="fn">' + esc(t("fine")) + "</p>";
    lg = panel.querySelector(".lg");
  }
  function lift() {   // on phones, stand just above the page's own bottom buttons (if they are showing)
    var top = innerHeight;
    if (innerWidth <= 640) [].forEach.call(document.querySelectorAll(".dock.show,.pl-dock"), function (d) { var r = d.getBoundingClientRect(); if (r.height && r.top < innerHeight && getComputedStyle(d).display !== "none") top = Math.min(top, r.top); });
    wrap.style.bottom = top < innerHeight ? (innerHeight - top + 8) + "px" : "";
  }
  function init() {
    var st = document.createElement("style"); st.textContent = CSS; document.head.appendChild(st);
    wrap = document.createElement("div"); wrap.id = "nk-w";
    cap = document.createElement("button"); cap.type = "button"; cap.id = "nk-cap"; cap.setAttribute("aria-expanded", "false"); cap.setAttribute("aria-controls", "nk-panel");
    cap.innerHTML = '<span class="s"></span><span class="f" data-p="0"></span><span class="fc"></span>';
    hide = document.createElement("button"); hide.type = "button"; hide.id = "nk-hide"; hide.innerHTML = '<span aria-hidden="true">✕</span>';
    fig = cap.querySelector(".f");
    try { if (sessionStorage.getItem("nk-seen")) cap.classList.add("quiet"); if (localStorage.getItem("nk-min")) wrap.classList.add("min"); } catch (e) {}
    if (innerWidth <= 640 && !cap.classList.contains("quiet")) {   // phones: say hello only after the first screen, so the bubble never covers the page's opening
      cap.classList.add("wait");
      var hello = function () { if (scrollY < innerHeight * .8) return; removeEventListener("scroll", hello); cap.classList.remove("wait"); try { sessionStorage.setItem("nk-seen", "1"); } catch (e) {} setTimeout(function () { cap.classList.add("quiet"); }, 7000); };
      addEventListener("scroll", hello, { passive: true });
    } else setTimeout(function () { cap.classList.add("quiet"); }, 14000);
    panel = document.createElement("section"); panel.id = "nk-panel"; panel.hidden = true;
    render();
    wrap.appendChild(cap); wrap.appendChild(hide);
    document.body.appendChild(panel); document.body.appendChild(wrap);
    cap.addEventListener("click", function () { open(panel.hidden); });
    hide.addEventListener("click", function () { wrap.classList.add("min"); cap.classList.add("quiet"); try { localStorage.setItem("nk-min", "1"); } catch (e) {} cap.focus({ preventScroll: true }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) open(false); });
    var raf = 0; function relift() { if (!raf) raf = requestAnimationFrame(function () { raf = 0; lift(); }); }
    addEventListener("scroll", relift, { passive: true }); addEventListener("resize", relift); setTimeout(lift, 600);
    panel.addEventListener("change", function (e) {
      if (e.target.tagName !== "SELECT") return;
      setLang(e.target.value); try { localStorage.setItem("nk-lang", LANG + ":" + PAGE); } catch (x) {}
      gen++; busy = Promise.resolve(); plan = null; greeted = false; render(); open(true);
      var s = panel.querySelector(".ls select"); if (s) s.focus({ preventScroll: true });
    });
    panel.addEventListener("submit", function (e) { e.preventDefault(); var i = panel.querySelector("input"), q = i.value.trim(); if (!q) return; i.value = ""; plan = null; add(esc(q), true); answer(q); });
    panel.addEventListener("click", function (e) {
      if (e.target.closest(".x")) { open(false); return; }
      var c = e.target.closest(".ch button");
      if (c) { plan = null; add(esc(c.textContent), true); for (var i = 0; i < KB.length; i++) if (KB[i].id === c.getAttribute("data-k")) topic(KB[i]); return; }
      var b = e.target.closest(".o"); if (!b) return; var box = b.closest(".op"); if (box.classList.contains("used")) return;
      var v = b.getAttribute("data-v");
      if (!plan && (v === "plan" || v === "ask")) { box.classList.add("used"); add(esc(b.textContent), true); if (v === "plan") startPlan(); else say("<p>" + esc(t("ag")) + "</p>", 500); return; }
      if (box.getAttribute("data-m")) {
        if (b.getAttribute("data-done")) { var on = [].slice.call(box.querySelectorAll(".o.on")); pick(box, on.map(function (x) { return x.getAttribute("data-v"); }), on.length ? on.map(function (x) { return x.textContent; }).join(", ") : t("spr")); }
        else b.classList.toggle("on");
      } else pick(box, v, b.textContent);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
})();
