"""/fly/ - "Yalla Fly": cheap return flights in the next 10 days (goal: up to $99) from where the visitor is.

Data: cache/fly_deals.json (fetch_fly.py, hourly in GitHub Actions), copied to site/fly/deals.json and loaded only when
the visitor presses the button. Built in every site language: /fly/ and /<lang>/fly/.
"""
import html
import json
import os
import shutil
import rhodes_articles as RA

esc = lambda s: html.escape(str(s), quote=True)
LANGS = ["en", "de", "fr", "it", "es", "nl", "sv", "no", "da", "fi", "pl", "cs", "hu", "el", "he"]

# Destination types by Travelpayouts city code. "any" = every destination.
TYPES = {
    "beach": "ACE AGP ALC AYT BJV DLM FAO FNC FUE IBZ PMI MAH LCA PFO RHO HER CHQ CFU KGS JTR JMK ZTH EFL SPU DBV TIV PUY ZAD "
             "OLB CAG CTA PMO BRI MLA TFS TFN LPA SSH HRG ETM CUN PVR ACA HKT KBV USM DPS LGK OKA BOJ VAR GZP MIA FLL SJU PUJ "
             "MBJ NAS HNL OGG KOA NCE AYT ECN SID BVC RAK AGA MLE ZNZ GOI CMB",
    "city": "LON PAR BCN ROM MIL BER AMS PRG BUD VIE LIS MAD IST KRK WAW ATH DUB EDI CPH BRU MUC FRA HAM ZRH GVA OPO SVQ VLC "
            "FLR VCE NAP TRN BLQ STO OSL HEL RIX TLL VNO BUH SOF BEG TBS BTS LJU ZAG GDN WRO MAN BHX GLA NYC BOS CHI WAS SFO "
            "LAX LAS MSY MIA YTO YMQ YVR MEX BKK TYO OSA SEL HKG SIN KUL TPE DXB AUH DOH TLV CPT RAK CAI AMM BEY BAH",
    "love": "PAR VCE ROM FLR PRG LIS BUD VIE JTR DBV SPU NCE AMS BCN OPO KRK SVQ NAP CHQ RHO JMK PFO MLA EDI RAK DPS HKT KBV "
            "MLE ZNZ SID CFU TIV",
}
TYPES = {k: v.split() for k, v in TYPES.items()}

# Text in every site language
T = {
 "en": dict(nav="Yalla Fly", h1="Yalla, let's fly!", sub="Cheap return flights in the next 10 days, up to $99, from where you are.", frm="Flying from", any="Anywhere cheap", beach="Beach holiday", city="City break", love="Romantic for two", go="Find my flight", res="Return flights from {city} in the next 10 days", under="under $99", none="No return flights under $99 from {city} in the next 10 days right now. These are the cheapest we found:", notype="Nothing in this category right now. Try another one.", direct="Direct", book="See flight", note="Prices found in recent searches on Aviasales (updated {t}), not live fares. Check the final price before you book. We may earn a commission, at no extra cost to you.", loading="Looking for flights…", err="Couldn't load the flights. Please try again."),
 "he": dict(nav="יאללה לעוף", h1="יאללה, טסים!", sub="טיסות הלוך-חזור זולות ב-10 הימים הקרובים, עד $99, מהמקום שבו אתם נמצאים.", frm="טסים מ", any="זול, לא משנה לאן", beach="חופשת חוף", city="טיול בעיר", love="רומנטי לזוגות", go="מצאו לי טיסה", res="טיסות הלוך-חזור מ{city} ב-10 הימים הקרובים", under="עד $99", none="כרגע אין טיסות הלוך-חזור עד $99 מ{city} ב-10 הימים הקרובים. אלה הזולות ביותר שמצאנו:", notype="כרגע אין טיסות בקטגוריה הזו. נסו אחרת.", direct="ישירה", book="לטיסה", note="מחירים שנמצאו בחיפושים אחרונים ב-Aviasales (עודכן {t}), לא מחירים חיים. בדקו את המחיר הסופי לפני ההזמנה. ייתכן שנקבל עמלה, בלי עלות נוספת עבורכם.", loading="מחפשים טיסות…", err="לא הצלחנו לטעון את הטיסות. נסו שוב."),
 "de": dict(nav="Yalla Fly", h1="Yalla, ab in den Flieger!", sub="Günstige Hin- und Rückflüge in den nächsten 10 Tagen, bis 99 $, von dort, wo du bist.", frm="Abflug ab", any="Egal wohin, Hauptsache günstig", beach="Strandurlaub", city="Städtereise", love="Romantisch zu zweit", go="Flug finden", res="Hin- und Rückflüge ab {city} in den nächsten 10 Tagen", under="unter 99 $", none="Gerade keine Hin- und Rückflüge unter 99 $ ab {city} in den nächsten 10 Tagen. Das sind die günstigsten:", notype="In dieser Kategorie gibt es gerade nichts. Probier eine andere.", direct="Direkt", book="Zum Flug", note="Preise aus aktuellen Suchen auf Aviasales (aktualisiert {t}), keine Live-Preise. Prüfe den Endpreis vor der Buchung. Wir erhalten eventuell eine Provision, ohne Mehrkosten für dich.", loading="Suche Flüge…", err="Flüge konnten nicht geladen werden. Bitte versuche es erneut."),
 "fr": dict(nav="Yalla Fly", h1="Yalla, on s'envole !", sub="Des vols aller-retour pas chers dans les 10 prochains jours, jusqu'à 99 $, depuis là où vous êtes.", frm="Départ de", any="Peu importe où, pas cher", beach="Vacances à la plage", city="City break", love="Romantique à deux", go="Trouver mon vol", res="Vols aller-retour depuis {city} dans les 10 prochains jours", under="moins de 99 $", none="Aucun aller-retour à moins de 99 $ depuis {city} dans les 10 prochains jours pour l'instant. Voici les moins chers :", notype="Rien dans cette catégorie pour l'instant. Essayez-en une autre.", direct="Direct", book="Voir le vol", note="Prix trouvés lors de recherches récentes sur Aviasales (mis à jour {t}), pas en temps réel. Vérifiez le prix final avant de réserver. Nous pouvons toucher une commission, sans frais pour vous.", loading="Recherche de vols…", err="Impossible de charger les vols. Réessayez."),
 "it": dict(nav="Yalla Fly", h1="Yalla, si vola!", sub="Voli andata e ritorno economici nei prossimi 10 giorni, fino a 99 $, da dove ti trovi.", frm="Partenza da", any="Ovunque, purché economico", beach="Vacanza al mare", city="Città", love="Romantico in coppia", go="Trova il mio volo", res="Voli andata e ritorno da {city} nei prossimi 10 giorni", under="sotto 99 $", none="Al momento nessun volo A/R sotto 99 $ da {city} nei prossimi 10 giorni. Ecco i più economici:", notype="Niente in questa categoria al momento. Provane un'altra.", direct="Diretto", book="Vedi il volo", note="Prezzi trovati in ricerche recenti su Aviasales (aggiornati {t}), non in tempo reale. Controlla il prezzo finale prima di prenotare. Potremmo ricevere una commissione, senza costi per te.", loading="Cerco voli…", err="Impossibile caricare i voli. Riprova."),
 "es": dict(nav="Yalla Fly", h1="¡Yalla, a volar!", sub="Vuelos de ida y vuelta baratos en los próximos 10 días, hasta 99 $, desde donde estás.", frm="Salida desde", any="Barato, da igual adónde", beach="Vacaciones de playa", city="Escapada urbana", love="Romántico en pareja", go="Buscar mi vuelo", res="Vuelos de ida y vuelta desde {city} en los próximos 10 días", under="menos de 99 $", none="Ahora no hay vuelos de ida y vuelta por menos de 99 $ desde {city} en los próximos 10 días. Estos son los más baratos:", notype="Nada en esta categoría ahora. Prueba otra.", direct="Directo", book="Ver vuelo", note="Precios encontrados en búsquedas recientes en Aviasales (actualizado {t}), no en tiempo real. Comprueba el precio final antes de reservar. Podemos recibir una comisión, sin coste extra para ti.", loading="Buscando vuelos…", err="No se pudieron cargar los vuelos. Inténtalo de nuevo."),
 "nl": dict(nav="Yalla Fly", h1="Yalla, we vliegen!", sub="Goedkope retourvluchten in de komende 10 dagen, tot $99, vanaf waar je bent.", frm="Vertrek vanaf", any="Maakt niet uit waarheen, als het goedkoop is", beach="Strandvakantie", city="Stedentrip", love="Romantisch voor twee", go="Vind mijn vlucht", res="Retourvluchten vanaf {city} in de komende 10 dagen", under="onder $99", none="Nu geen retourvluchten onder $99 vanaf {city} in de komende 10 dagen. Dit zijn de goedkoopste:", notype="Nu niets in deze categorie. Probeer een andere.", direct="Direct", book="Bekijk vlucht", note="Prijzen uit recente zoekopdrachten op Aviasales (bijgewerkt {t}), geen live prijzen. Controleer de eindprijs voor je boekt. We kunnen een commissie ontvangen, zonder extra kosten voor jou.", loading="Vluchten zoeken…", err="Vluchten konden niet worden geladen. Probeer het opnieuw."),
 "sv": dict(nav="Yalla Fly", h1="Yalla, nu flyger vi!", sub="Billiga tur och retur-flyg de närmaste 10 dagarna, upp till 99 $, från där du är.", frm="Avreser från", any="Billigt, vart som helst", beach="Strandsemester", city="Storstad", love="Romantiskt för två", go="Hitta mitt flyg", res="Tur och retur från {city} de närmaste 10 dagarna", under="under 99 $", none="Just nu inga tur och retur-flyg under 99 $ från {city} de närmaste 10 dagarna. Här är de billigaste:", notype="Inget i den här kategorin just nu. Prova en annan.", direct="Direkt", book="Se flyget", note="Priser från nyliga sökningar på Aviasales (uppdaterat {t}), inte livepriser. Kontrollera slutpriset innan du bokar. Vi kan få provision, utan extra kostnad för dig.", loading="Söker flyg…", err="Kunde inte ladda flygen. Försök igen."),
 "no": dict(nav="Yalla Fly", h1="Yalla, nå flyr vi!", sub="Billige tur-retur-flyreiser de neste 10 dagene, opptil 99 $, fra der du er.", frm="Reiser fra", any="Billig, uansett hvor", beach="Strandferie", city="Byferie", love="Romantisk for to", go="Finn flyet mitt", res="Tur-retur fra {city} de neste 10 dagene", under="under 99 $", none="Akkurat nå ingen tur-retur under 99 $ fra {city} de neste 10 dagene. Her er de billigste:", notype="Ingenting i denne kategorien nå. Prøv en annen.", direct="Direkte", book="Se flyet", note="Priser fra nylige søk på Aviasales (oppdatert {t}), ikke sanntidspriser. Sjekk sluttprisen før du bestiller. Vi kan få provisjon, uten ekstra kostnad for deg.", loading="Søker etter fly…", err="Kunne ikke laste flyene. Prøv igjen."),
 "da": dict(nav="Yalla Fly", h1="Yalla, nu flyver vi!", sub="Billige returrejser de næste 10 dage, op til 99 $, fra der hvor du er.", frm="Afrejse fra", any="Billigt, lige meget hvorhen", beach="Strandferie", city="Storbyferie", love="Romantisk for to", go="Find mit fly", res="Returrejser fra {city} de næste 10 dage", under="under 99 $", none="Lige nu ingen returrejser under 99 $ fra {city} de næste 10 dage. Her er de billigste:", notype="Intet i denne kategori lige nu. Prøv en anden.", direct="Direkte", book="Se flyet", note="Priser fra nylige søgninger på Aviasales (opdateret {t}), ikke livepriser. Tjek slutprisen før du booker. Vi kan få provision, uden ekstra omkostninger for dig.", loading="Søger efter fly…", err="Kunne ikke hente flyene. Prøv igen."),
 "fi": dict(nav="Yalla Fly", h1="Yalla, lennetään!", sub="Halpoja meno-paluulentoja seuraavan 10 päivän aikana, enintään 99 $, sieltä missä olet.", frm="Lähtö", any="Halvalla, minne vain", beach="Rantaloma", city="Kaupunkiloma", love="Romanttisesti kahdestaan", go="Etsi lentoni", res="Meno-paluulennot kohteesta {city} seuraavan 10 päivän aikana", under="alle 99 $", none="Juuri nyt ei meno-paluulentoja alle 99 $ kohteesta {city} seuraavan 10 päivän aikana. Tässä halvimmat:", notype="Tässä luokassa ei nyt ole mitään. Kokeile toista.", direct="Suora", book="Katso lento", note="Hinnat ovat Aviasalesin viimeaikaisista hauista (päivitetty {t}), eivät reaaliaikaisia. Tarkista lopullinen hinta ennen varausta. Voimme saada palkkion, ilman lisäkuluja sinulle.", loading="Etsitään lentoja…", err="Lentoja ei voitu ladata. Yritä uudelleen."),
 "pl": dict(nav="Yalla Fly", h1="Yalla, lecimy!", sub="Tanie loty w obie strony w ciągu najbliższych 10 dni, do 99 $, z miejsca, w którym jesteś.", frm="Wylot z", any="Tanio, wszystko jedno dokąd", beach="Wakacje na plaży", city="Wypad do miasta", love="Romantycznie we dwoje", go="Znajdź mój lot", res="Loty w obie strony z {city} w ciągu najbliższych 10 dni", under="poniżej 99 $", none="Obecnie brak lotów w obie strony poniżej 99 $ z {city} w ciągu najbliższych 10 dni. Oto najtańsze:", notype="Na razie nic w tej kategorii. Spróbuj innej.", direct="Bezpośredni", book="Zobacz lot", note="Ceny z ostatnich wyszukiwań w Aviasales (aktualizacja {t}), nie na żywo. Sprawdź cenę końcową przed rezerwacją. Możemy otrzymać prowizję, bez dodatkowych kosztów dla Ciebie.", loading="Szukamy lotów…", err="Nie udało się wczytać lotów. Spróbuj ponownie."),
 "cs": dict(nav="Yalla Fly", h1="Yalla, letíme!", sub="Levné zpáteční lety v příštích 10 dnech, do 99 $, z místa, kde jste.", frm="Odlet z", any="Levně, kamkoli", beach="Dovolená u moře", city="Výlet do města", love="Romanticky ve dvou", go="Najít můj let", res="Zpáteční lety z {city} v příštích 10 dnech", under="pod 99 $", none="Momentálně žádné zpáteční lety pod 99 $ z {city} v příštích 10 dnech. Tady jsou nejlevnější:", notype="V této kategorii teď nic není. Zkuste jinou.", direct="Přímý", book="Zobrazit let", note="Ceny z nedávných vyhledávání na Aviasales (aktualizováno {t}), ne aktuální ceny. Před rezervací zkontrolujte konečnou cenu. Můžeme získat provizi, bez dalších nákladů pro vás.", loading="Hledáme lety…", err="Lety se nepodařilo načíst. Zkuste to znovu."),
 "hu": dict(nav="Yalla Fly", h1="Yalla, repülünk!", sub="Olcsó retúr repülőjegyek a következő 10 napra, legfeljebb 99 $-ért, onnan, ahol vagy.", frm="Indulás innen", any="Olcsón, bárhová", beach="Tengerparti nyaralás", city="Városlátogatás", love="Romantikusan kettesben", go="Járat keresése", res="Retúr járatok innen: {city}, a következő 10 napban", under="99 $ alatt", none="Jelenleg nincs 99 $ alatti retúr járat innen: {city}, a következő 10 napban. Ezek a legolcsóbbak:", notype="Ebben a kategóriában most nincs semmi. Próbálj egy másikat.", direct="Közvetlen", book="Járat megtekintése", note="Az árak az Aviasales friss kereséseiből származnak (frissítve: {t}), nem élő árak. Foglalás előtt ellenőrizd a végső árat. Jutalékot kaphatunk, neked ez nem kerül többe.", loading="Járatok keresése…", err="Nem sikerült betölteni a járatokat. Próbáld újra."),
 "el": dict(nav="Yalla Fly", h1="Yalla, πετάμε!", sub="Φθηνές πτήσεις με επιστροφή τις επόμενες 10 ημέρες, έως 99 $, από εκεί που βρίσκεστε.", frm="Αναχώρηση από", any="Φθηνά, οπουδήποτε", beach="Διακοπές στη θάλασσα", city="Ταξίδι σε πόλη", love="Ρομαντικά για δύο", go="Βρες μου πτήση", res="Πτήσεις με επιστροφή από {city} τις επόμενες 10 ημέρες", under="κάτω από 99 $", none="Αυτή τη στιγμή δεν υπάρχουν πτήσεις με επιστροφή κάτω από 99 $ από {city} τις επόμενες 10 ημέρες. Αυτές είναι οι φθηνότερες:", notype="Δεν υπάρχει τίποτα σε αυτή την κατηγορία τώρα. Δοκιμάστε άλλη.", direct="Απευθείας", book="Δείτε την πτήση", note="Τιμές από πρόσφατες αναζητήσεις στο Aviasales (ενημέρωση {t}), όχι ζωντανές τιμές. Ελέγξτε την τελική τιμή πριν κλείσετε. Μπορεί να λάβουμε προμήθεια, χωρίς επιπλέον κόστος για εσάς.", loading="Αναζήτηση πτήσεων…", err="Δεν ήταν δυνατή η φόρτωση των πτήσεων. Δοκιμάστε ξανά."),
}

# time zone -> origin code (best match among the origins we collect)
TZ = {"Asia/Jerusalem": "TLV", "Asia/Tel_Aviv": "TLV", "Europe/London": "LON", "Europe/Belfast": "LON", "Europe/Dublin": "DUB",
      "Europe/Paris": "PAR", "Europe/Berlin": "BER", "Europe/Busingen": "FRA", "Europe/Amsterdam": "AMS", "Europe/Brussels": "BRU",
      "Europe/Luxembourg": "BRU", "Europe/Madrid": "MAD", "Atlantic/Canary": "MAD", "Europe/Lisbon": "LIS", "Europe/Rome": "ROM",
      "Europe/Vatican": "ROM", "Europe/Malta": "ROM", "Europe/Vienna": "VIE", "Europe/Zurich": "ZRH", "Europe/Prague": "PRG",
      "Europe/Bratislava": "VIE", "Europe/Budapest": "BUD", "Europe/Warsaw": "WAW", "Europe/Copenhagen": "CPH", "Europe/Stockholm": "STO",
      "Europe/Oslo": "OSL", "Europe/Helsinki": "HEL", "Europe/Athens": "ATH", "Europe/Istanbul": "IST", "Europe/Bucharest": "BUH",
      "Europe/Sofia": "SOF", "Asia/Dubai": "DXB", "Asia/Muscat": "DXB", "Asia/Qatar": "DXB", "Asia/Bahrain": "DXB",
      "America/New_York": "NYC", "America/Detroit": "NYC", "America/Toronto": "YTO", "America/Montreal": "YTO",
      "America/Chicago": "CHI", "America/Los_Angeles": "LAX", "America/Phoenix": "LAX", "America/Vancouver": "LAX",
      "America/Mexico_City": "MEX", "America/Sao_Paulo": "SAO", "Asia/Bangkok": "BKK", "Asia/Tokyo": "TYO", "Australia/Sydney": "SYD",
      "Australia/Melbourne": "SYD", "Asia/Singapore": "SIN", "Asia/Kuala_Lumpur": "SIN", "Asia/Kolkata": "DEL", "Asia/Calcutta": "DEL",
      "America/Denver": "CHI", "Europe/Vilnius": "WAW", "Europe/Riga": "WAW", "Europe/Tallinn": "HEL", "Europe/Ljubljana": "VIE",
      "Europe/Zagreb": "VIE", "Europe/Belgrade": "BUD", "Asia/Nicosia": "ATH", "Asia/Famagusta": "ATH"}
LANG_ORIGIN = {"en": "LON", "de": "BER", "fr": "PAR", "it": "ROM", "es": "MAD", "nl": "AMS", "sv": "STO", "no": "OSL", "da": "CPH",
               "fi": "HEL", "pl": "WAW", "cs": "PRG", "hu": "BUD", "el": "ATH", "he": "TLV"}

CSS = """
  .fly-hero { position: relative; min-height: calc(100vh - 56px); display: grid; place-items: center; padding: 40px 16px; color: #fff; overflow: hidden; }
  .fly-hero picture, .fly-hero > img { position: absolute; inset: 0; }
  .fly-hero img.bg { width: 100%; height: 100%; object-fit: cover; }
  .fly-hero::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,28,50,.25), rgba(8,28,50,.55)); }
  .fly-card { position: relative; z-index: 1; width: min(640px, 100%); text-align: center; }
  .fly-card h1 { font-family: var(--display); font-weight: 400; font-size: clamp(44px, 8vw, 84px); line-height: 1; margin: 0 0 10px; text-shadow: 0 4px 24px rgba(0,0,0,.35); }
  .fly-card .sub { font-size: clamp(17px, 2.2vw, 21px); margin: 0 0 22px; text-shadow: 0 2px 12px rgba(0,0,0,.4); }
  .fly-from { display: inline-flex; align-items: center; gap: 10px; background: rgba(255,255,255,.16); backdrop-filter: blur(8px); border-radius: 999px; padding: 6px 8px 6px 18px; margin-bottom: 18px; font-weight: 600; }
  .fly-from select { font: 700 16px var(--text); color: #0B2A4A; background: #fff; border: 0; border-radius: 999px; padding: 8px 14px; }
  .fly-types { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin: 0 0 22px; }
  .fly-types button { display: grid; justify-items: center; gap: 6px; background: rgba(255,255,255,.16); backdrop-filter: blur(8px); color: #fff; border: 2px solid rgba(255,255,255,.35); border-radius: 20px; padding: 14px 8px; font: 700 14.5px var(--text); cursor: pointer; }
  .fly-types button span { font-size: 30px; line-height: 1; }
  .fly-types button[aria-pressed="true"] { background: #fff; color: #0B2A4A; border-color: #fff; }
  .fly-go { display: inline-flex; align-items: center; justify-content: center; gap: 10px; width: min(420px, 100%); background: var(--bloom); color: #fff; border: 0; border-radius: 999px; padding: 20px 28px; font: 800 22px var(--text); cursor: pointer; box-shadow: 0 14px 34px rgba(184,50,106,.45); }
  .fly-go:hover { filter: brightness(1.08); transform: translateY(-1px); }
  .fly-card button:focus-visible, .fly-card select:focus-visible, .fly-res a:focus-visible { outline: 3px solid #ffbf00; outline-offset: 3px; }
  .fly-res { max-width: 1080px; margin: 0 auto; padding: 32px 20px 10px; }
  .fly-res[hidden] { display: none; }
  .fly-res h2 { font-family: var(--display); font-weight: 400; font-size: clamp(26px, 3.2vw, 36px); margin: 0 0 6px; }
  .fly-res .msg { color: var(--muted); margin: 0 0 16px; }
  .fly-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 12px; }
  .fly-item { display: grid; gap: 2px; background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 18px; padding: 16px; text-decoration: none; color: inherit; }
  .fly-item:hover { box-shadow: inset 0 0 0 2px var(--bloom); }
  .fly-item b { font-size: 18px; }
  .fly-item .p { font-family: var(--display); font-size: 32px; color: var(--sea); line-height: 1.1; }
  .fly-item small { color: var(--muted); font-size: 14px; }
  .fly-item .tag { justify-self: start; background: var(--sea-tint); color: var(--aegean); border-radius: 999px; padding: 2px 9px; font-size: 12.5px; font-weight: 700; margin-top: 4px; }
  .fly-item .go2 { color: var(--bloom); font-weight: 700; font-size: 14.5px; margin-top: 6px; }
  .fly-note { font-size: 13.5px; color: var(--muted); margin: 18px 0 0; }
  @media (max-width: 600px) { .fly-types { grid-template-columns: 1fr 1fr; } .fly-go { font-size: 20px; padding: 18px 22px; } .fly-list { grid-template-columns: 1fr 1fr; gap: 8px; } .fly-item { padding: 12px; } .fly-item .p { font-size: 26px; } }
"""


def page(lang, origins, root):
    t = T[lang]
    opts = "".join('<option value="%s">%s</option>' % (esc(c), esc(n)) for c, n in sorted(origins.items(), key=lambda x: x[1]))
    js_cfg = json.dumps({"t": t, "types": TYPES, "tz": TZ, "def": LANG_ORIGIN[lang], "data": root + "fly/deals.json",
                         "lang": "nb" if lang == "no" else lang}, ensure_ascii=False).replace("</", "<\\/")
    body = """<main id="main">
<section class="fly-hero">
  <picture><source media="(max-width: 700px)" srcset="%(root)simg/fly-cover-m.jpg"><img class="bg" src="%(root)simg/fly-cover.jpg" alt="" width="2000" height="1333" fetchpriority="high"></picture>
  <div class="fly-card">
    <h1>%(h1)s</h1>
    <p class="sub">%(sub)s</p>
    <label class="fly-from">%(frm)s <select id="fly-from">%(opts)s</select></label>
    <div class="fly-types" role="group" aria-label="%(nav)s" id="fly-types">
      <button type="button" aria-pressed="true" data-t="any"><span aria-hidden="true">🌍</span>%(any)s</button>
      <button type="button" aria-pressed="false" data-t="beach"><span aria-hidden="true">🏖️</span>%(beach)s</button>
      <button type="button" aria-pressed="false" data-t="city"><span aria-hidden="true">🏙️</span>%(city)s</button>
      <button type="button" aria-pressed="false" data-t="love"><span aria-hidden="true">❤️</span>%(love)s</button>
    </div>
    <button type="button" class="fly-go" id="fly-go"><span aria-hidden="true">✈</span> %(go)s</button>
  </div>
</section>
<section class="fly-res" id="fly-res" hidden aria-live="polite">
  <h2 id="fly-h"></h2>
  <p class="msg" id="fly-msg"></p>
  <div class="fly-list" id="fly-list"></div>
  <p class="fly-note" id="fly-note"></p>
</section>
</main>
<script>
(function () {
  var C = %(cfg)s, t = C.t, data = null, type = "any";
  var sel = document.getElementById("fly-from"), list = document.getElementById("fly-list");
  var saved = null; try { saved = localStorage.getItem("fly-from"); } catch (e) {}
  var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  var guess = saved || C.tz[tz] || C.def;
  if ([].some.call(sel.options, function (o) { return o.value === guess; })) sel.value = guess;
  sel.addEventListener("change", function () { try { localStorage.setItem("fly-from", sel.value); } catch (e) {} if (data) show(); });
  document.getElementById("fly-types").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return; type = b.dataset.t;
    [].forEach.call(this.children, function (c) { c.setAttribute("aria-pressed", String(c === b)); });
    if (data) show();
  });
  function fmt(d) { try { return new Date(d + "T12:00:00").toLocaleDateString(C.lang, { day: "numeric", month: "short" }); } catch (e) { return d; } }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function show() {
    var o = data.origins[sel.value]; if (!o) return;
    var city = sel.options[sel.selectedIndex].text;
    var offers = o.offers.filter(function (x) { return type === "any" || (C.types[type] || []).indexOf(x.to) > -1; });
    var cheap = offers.filter(function (x) { return x.p <= data.max; });
    document.getElementById("fly-h").textContent = t.res.replace("{city}", city);
    var msg = document.getElementById("fly-msg");
    var shown = cheap.length >= 4 ? cheap : cheap.concat(offers.filter(function (x) { return x.p > data.max; }).slice(0, 8 - cheap.length));
    msg.textContent = !offers.length ? t.notype : (cheap.length ? t.under : t.none.replace("{city}", city));
    list.textContent = "";
    shown.forEach(function (x) {
      var a = el("a", "fly-item"); a.href = x.url; a.target = "_blank"; a.rel = "sponsored noopener";
      a.appendChild(el("b", null, x.city)); a.appendChild(el("span", "p", "$" + x.p));
      a.appendChild(el("small", null, fmt(x.d) + " – " + fmt(x.r)));
      if (x.direct) a.appendChild(el("span", "tag", t.direct));
      a.appendChild(el("span", "go2", t.book)); list.appendChild(a);
    });
    document.getElementById("fly-note").textContent = t.note.replace("{t}", data.updated);
    var res = document.getElementById("fly-res"); res.hidden = false;
  }
  document.getElementById("fly-go").addEventListener("click", function () {
    var res = document.getElementById("fly-res");
    if (data) { show(); res.scrollIntoView({ behavior: "smooth" }); return; }
    res.hidden = false; document.getElementById("fly-h").textContent = t.loading; list.textContent = "";
    fetch(C.data).then(function (r) { return r.json(); }).then(function (d) { data = d; show(); res.scrollIntoView({ behavior: "smooth" }); })
      .catch(function () { document.getElementById("fly-h").textContent = t.err; });
  });
})();
</script>""" % dict(root=root, h1=esc(t["h1"]), sub=esc(t["sub"]), frm=esc(t["frm"]), opts=opts, nav=esc(t["nav"]), any=esc(t["any"]),
                     beach=esc(t["beach"]), city=esc(t["city"]), love=esc(t["love"]), go=esc(t["go"]), cfg=js_cfg)
    return body


def build_fly(css, site, site_dir, cache_dir):
    src = os.path.join(cache_dir, "fly_deals.json")
    if not os.path.exists(src):
        print("fly: no data yet, page skipped")
        return []
    d = os.path.join(site_dir, "fly")
    os.makedirs(d, exist_ok=True)
    shutil.copyfile(src, os.path.join(d, "deals.json"))
    origins = {c: v["name"] for c, v in json.load(open(src, encoding="utf-8"))["origins"].items()}
    urls = []
    for lang in LANGS:
        root = "../" if lang == "en" else "../../"
        out = d if lang == "en" else os.path.join(site_dir, lang, "fly")
        os.makedirs(out, exist_ok=True)
        url = site + ("/fly/" if lang == "en" else "/%s/fly/" % lang)
        t = T[lang]
        html_page = RA.page_shell(css + CSS, "%s | Rhodes Travellers" % t["h1"], t["sub"], url, "", page(lang, origins, root), root)
        html_page = html_page.replace('<html lang="en" dir="ltr">', '<html lang="%s" dir="%s">' % (lang, "rtl" if lang == "he" else "ltr"), 1)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html_page)
        urls.append(url)
    return urls
