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
    "beach": "ACE AGP ALC AYT BJV DLM FAO FNC FUE IBZ PMI MAH LCA PFO RHO HER CHQ CFU KGS JTR JMK ZTH EFL SPU DBV TIV PUY "
             "ZAD OLB CAG CTA PMO BRI MLA TFS TFN LPA SSH HRG ETM CUN PVR ACA HKT KBV USM DPS LGK OKA BOJ VAR GZP MIA FLL "
             "SJU PUJ MBJ NAS HNL OGG KOA NCE AYT ECN SID BVC AGA MLE ZNZ GOI CMB TCI DJE RMF NHA PQC DAD SJD PXM ZIH PEN "
             "URT TDX FLN ESU BUS SUF TJQ RIO",
    "city": "LON PAR BCN ROM MIL BER AMS PRG BUD VIE LIS MAD IST KRK WAW ATH DUB EDI CPH BRU MUC FRA HAM ZRH GVA OPO SVQ "
            "VLC FLR VCE NAP TRN BLQ STO OSL HEL RIX TLL VNO BUH SOF BEG TBS BTS LJU ZAG GDN WRO MAN BHX GLA NYC BOS CHI "
            "WAS SFO LAX LAS MSY MIA YTO YMQ YVR MEX BKK TYO OSA SEL HKG SIN KUL TPE DXB AUH DOH TLV CPT RAK CAI AMM BEY "
            "BAH ATL BIO BOD CGN LYS MRS TLS GOT BAK EVN TIA SKP TGD SJJ PRN RMO SKG IZM ANK CMN FEZ RBA TNG TUN ALG KWI "
            "CLJ KUN POZ PSA TRS DTM STR EAP LPL BFS MEL BNE DEN CLT BOM HYD JAI SGN CNX FUK NGO SPK KTM RIO GDL BGO TRD",
    "love": "PAR VCE ROM FLR PRG LIS BUD VIE JTR DBV SPU NCE AMS BCN OPO KRK SVQ NAP CHQ RHO JMK PFO MLA EDI RAK DPS HKT KBV "
            "MLE ZNZ SID CFU TIV",
}
TYPES = {k: v.split() for k, v in TYPES.items()}

# Text in every site language
T = {
 "en": dict(budget="Budget", upto="up to", pill="Next 10 days · return · up to ${max}", nav="Getaways", h1="Let's get away!", sub="Cheap return flights in the next 10 days, up to ${max}, from where you are.", frm="Flying from", any="Anywhere cheap", beach="Beach holiday", city="City break", love="Romantic for two", go="Find my flight", res="Return flights from {city} in the next 10 days", under="under ${max}", none="No return flights under ${max} from {city} in the next 10 days right now. Try another departure city, or check back soon: prices update every hour.", notype="Nothing in this category right now. Try another one.", direct="Direct", book="See flight", note="Prices found in recent flight searches (updated {t}), not live fares. Check the final price before you book. We may earn a commission, at no extra cost to you.", loading="Looking for flights…", err="Couldn't load the flights. Please try again."),
 "he": dict(budget="תקציב", upto="עד", pill="10 הימים הקרובים · הלוך-חזור · עד ${max}", nav="יאללה לעוף", h1="יאללה, טסים!", sub="טיסות הלוך-חזור זולות ב-10 הימים הקרובים, עד ${max}, מהמקום שבו אתם נמצאים.", frm="טסים מ", any="זול, לא משנה לאן", beach="חופשת חוף", city="טיול בעיר", love="רומנטי לזוגות", go="מצאו לי טיסה", res="טיסות הלוך-חזור מ-{city} ב-10 הימים הקרובים", under="עד ${max}", none="כרגע אין טיסות הלוך-חזור עד ${max} מ-{city} ב-10 הימים הקרובים. נסו עיר יציאה אחרת, או חזרו בקרוב: המחירים מתעדכנים כל שעה.", notype="כרגע אין טיסות בקטגוריה הזו. נסו אחרת.", direct="ישירה", book="לטיסה", note="מחירים שנמצאו בחיפושי טיסות אחרונים (עודכן {t}), לא מחירים חיים. בדקו את המחיר הסופי לפני ההזמנה. ייתכן שנקבל עמלה, בלי עלות נוספת עבורכם.", loading="מחפשים טיסות…", err="לא הצלחנו לטעון את הטיסות. נסו שוב."),
 "de": dict(budget="Budget", upto="bis", pill="Nächste 10 Tage · hin und zurück · bis {max} $", nav="Kurzurlaub", h1="Nichts wie weg!", sub="Günstige Hin- und Rückflüge in den nächsten 10 Tagen, bis {max} $, von dort, wo du bist.", frm="Abflug ab", any="Egal wohin, Hauptsache günstig", beach="Strandurlaub", city="Städtereise", love="Romantisch zu zweit", go="Flug finden", res="Hin- und Rückflüge ab {city} in den nächsten 10 Tagen", under="unter {max} $", none="Gerade keine Hin- und Rückflüge unter {max} $ ab {city} in den nächsten 10 Tagen. Probier eine andere Abflugstadt oder schau bald wieder vorbei: Die Preise werden stündlich aktualisiert.", notype="In dieser Kategorie gibt es gerade nichts. Probier eine andere.", direct="Direkt", book="Zum Flug", note="Preise aus aktuellen Flugsuchen (aktualisiert {t}), keine Live-Preise. Prüfe den Endpreis vor der Buchung. Wir erhalten eventuell eine Provision, ohne Mehrkosten für dich.", loading="Suche Flüge…", err="Flüge konnten nicht geladen werden. Bitte versuche es erneut."),
 "fr": dict(budget="Budget", upto="jusqu'à", pill="10 prochains jours · aller-retour · jusqu'à {max} $", nav="Escapades", h1="On s'évade !", sub="Des vols aller-retour pas chers dans les 10 prochains jours, jusqu'à {max} $, depuis là où vous êtes.", frm="Départ de", any="Peu importe où, pas cher", beach="Vacances à la plage", city="City break", love="Romantique à deux", go="Trouver mon vol", res="Vols aller-retour depuis {city} dans les 10 prochains jours", under="moins de {max} $", none="Aucun aller-retour à moins de {max} $ depuis {city} dans les 10 prochains jours pour l'instant. Essayez une autre ville de départ ou revenez bientôt : les prix sont mis à jour toutes les heures.", notype="Rien dans cette catégorie pour l'instant. Essayez-en une autre.", direct="Direct", book="Voir le vol", note="Prix trouvés lors de recherches de vols récentes (mis à jour {t}), pas en temps réel. Vérifiez le prix final avant de réserver. Nous pouvons toucher une commission, sans frais pour vous.", loading="Recherche de vols…", err="Impossible de charger les vols. Réessayez."),
 "it": dict(budget="Budget", upto="fino a", pill="Prossimi 10 giorni · A/R · fino a {max} $", nav="Fughe", h1="Si parte!", sub="Voli andata e ritorno economici nei prossimi 10 giorni, fino a {max} $, da dove ti trovi.", frm="Partenza da", any="Ovunque, purché economico", beach="Vacanza al mare", city="Città", love="Romantico in coppia", go="Trova il mio volo", res="Voli andata e ritorno da {city} nei prossimi 10 giorni", under="sotto {max} $", none="Al momento nessun volo A/R sotto {max} $ da {city} nei prossimi 10 giorni. Prova un'altra città di partenza o torna presto: i prezzi si aggiornano ogni ora.", notype="Niente in questa categoria al momento. Provane un'altra.", direct="Diretto", book="Vedi il volo", note="Prezzi trovati in ricerche di voli recenti (aggiornati {t}), non in tempo reale. Controlla il prezzo finale prima di prenotare. Potremmo ricevere una commissione, senza costi per te.", loading="Cerco voli…", err="Impossibile caricare i voli. Riprova."),
 "es": dict(budget="Presupuesto", upto="hasta", pill="Próximos 10 días · ida y vuelta · hasta {max} $", nav="Escapadas", h1="¡Nos escapamos!", sub="Vuelos de ida y vuelta baratos en los próximos 10 días, hasta {max} $, desde donde estás.", frm="Salida desde", any="Barato, da igual adónde", beach="Vacaciones de playa", city="Escapada urbana", love="Romántico en pareja", go="Buscar mi vuelo", res="Vuelos de ida y vuelta desde {city} en los próximos 10 días", under="menos de {max} $", none="Ahora no hay vuelos de ida y vuelta por menos de {max} $ desde {city} en los próximos 10 días. Prueba otra ciudad de salida o vuelve pronto: los precios se actualizan cada hora.", notype="Nada en esta categoría ahora. Prueba otra.", direct="Directo", book="Ver vuelo", note="Precios encontrados en búsquedas de vuelos recientes (actualizado {t}), no en tiempo real. Comprueba el precio final antes de reservar. Podemos recibir una comisión, sin coste extra para ti.", loading="Buscando vuelos…", err="No se pudieron cargar los vuelos. Inténtalo de nuevo."),
 "nl": dict(budget="Budget", upto="tot", pill="Komende 10 dagen · retour · tot ${max}", nav="Uitjes", h1="Lekker weg!", sub="Goedkope retourvluchten in de komende 10 dagen, tot ${max}, vanaf waar je bent.", frm="Vertrek vanaf", any="Maakt niet uit waarheen, als het goedkoop is", beach="Strandvakantie", city="Stedentrip", love="Romantisch voor twee", go="Vind mijn vlucht", res="Retourvluchten vanaf {city} in de komende 10 dagen", under="onder ${max}", none="Nu geen retourvluchten onder ${max} vanaf {city} in de komende 10 dagen. Probeer een andere vertrekstad of kom snel terug: de prijzen worden elk uur bijgewerkt.", notype="Nu niets in deze categorie. Probeer een andere.", direct="Direct", book="Bekijk vlucht", note="Prijzen uit recente vluchtzoekopdrachten (bijgewerkt {t}), geen live prijzen. Controleer de eindprijs voor je boekt. We kunnen een commissie ontvangen, zonder extra kosten voor jou.", loading="Vluchten zoeken…", err="Vluchten konden niet worden geladen. Probeer het opnieuw."),
 "sv": dict(budget="Budget", upto="upp till", pill="Närmaste 10 dagarna · t/r · upp till {max} $", nav="Kortresor", h1="Dags att dra!", sub="Billiga tur och retur-flyg de närmaste 10 dagarna, upp till {max} $, från där du är.", frm="Avreser från", any="Billigt, vart som helst", beach="Strandsemester", city="Storstad", love="Romantiskt för två", go="Hitta mitt flyg", res="Tur och retur från {city} de närmaste 10 dagarna", under="under {max} $", none="Just nu inga tur och retur-flyg under {max} $ från {city} de närmaste 10 dagarna. Prova en annan avreseort eller kom tillbaka snart: priserna uppdateras varje timme.", notype="Inget i den här kategorin just nu. Prova en annan.", direct="Direkt", book="Se flyget", note="Priser från nyliga flygsökningar (uppdaterat {t}), inte livepriser. Kontrollera slutpriset innan du bokar. Vi kan få provision, utan extra kostnad för dig.", loading="Söker flyg…", err="Kunde inte ladda flygen. Försök igen."),
 "no": dict(budget="Budsjett", upto="opptil", pill="Neste 10 dager · tur-retur · opptil {max} $", nav="Kortferier", h1="Ut på tur!", sub="Billige tur-retur-flyreiser de neste 10 dagene, opptil {max} $, fra der du er.", frm="Reiser fra", any="Billig, uansett hvor", beach="Strandferie", city="Byferie", love="Romantisk for to", go="Finn flyet mitt", res="Tur-retur fra {city} de neste 10 dagene", under="under {max} $", none="Akkurat nå ingen tur-retur under {max} $ fra {city} de neste 10 dagene. Prøv en annen avreiseby eller kom tilbake snart: prisene oppdateres hver time.", notype="Ingenting i denne kategorien nå. Prøv en annen.", direct="Direkte", book="Se flyet", note="Priser fra nylige flysøk (oppdatert {t}), ikke sanntidspriser. Sjekk sluttprisen før du bestiller. Vi kan få provisjon, uten ekstra kostnad for deg.", loading="Søker etter fly…", err="Kunne ikke laste flyene. Prøv igjen."),
 "da": dict(budget="Budget", upto="op til", pill="Næste 10 dage · retur · op til {max} $", nav="Kortferier", h1="Afsted!", sub="Billige returrejser de næste 10 dage, op til {max} $, fra der hvor du er.", frm="Afrejse fra", any="Billigt, lige meget hvorhen", beach="Strandferie", city="Storbyferie", love="Romantisk for to", go="Find mit fly", res="Returrejser fra {city} de næste 10 dage", under="under {max} $", none="Lige nu ingen returrejser under {max} $ fra {city} de næste 10 dage. Prøv en anden afrejseby eller kig forbi igen snart: priserne opdateres hver time.", notype="Intet i denne kategori lige nu. Prøv en anden.", direct="Direkte", book="Se flyet", note="Priser fra nylige flysøgninger (opdateret {t}), ikke livepriser. Tjek slutprisen før du booker. Vi kan få provision, uden ekstra omkostninger for dig.", loading="Søger efter fly…", err="Kunne ikke hente flyene. Prøv igen."),
 "fi": dict(budget="Budjetti", upto="enintään", pill="Seuraavat 10 päivää · meno-paluu · enintään {max} $", nav="Pikalomat", h1="Lähdetään!", sub="Halpoja meno-paluulentoja seuraavan 10 päivän aikana, enintään {max} $, sieltä missä olet.", frm="Lähtö", any="Halvalla, minne vain", beach="Rantaloma", city="Kaupunkiloma", love="Romanttisesti kahdestaan", go="Etsi lentoni", res="Meno-paluulennot kohteesta {city} seuraavan 10 päivän aikana", under="alle {max} $", none="Juuri nyt ei meno-paluulentoja alle {max} $ kohteesta {city} seuraavan 10 päivän aikana. Kokeile toista lähtökaupunkia tai palaa pian: hinnat päivittyvät tunnin välein.", notype="Tässä luokassa ei nyt ole mitään. Kokeile toista.", direct="Suora", book="Katso lento", note="Hinnat ovat viimeaikaisista lentohauista (päivitetty {t}), eivät reaaliaikaisia. Tarkista lopullinen hinta ennen varausta. Voimme saada palkkion, ilman lisäkuluja sinulle.", loading="Etsitään lentoja…", err="Lentoja ei voitu ladata. Yritä uudelleen."),
 "pl": dict(budget="Budżet", upto="do", pill="Najbliższe 10 dni · w obie strony · do {max} $", nav="Wypady", h1="Lecimy!", sub="Tanie loty w obie strony w ciągu najbliższych 10 dni, do {max} $, z miejsca, w którym jesteś.", frm="Wylot z", any="Tanio, wszystko jedno dokąd", beach="Wakacje na plaży", city="Wypad do miasta", love="Romantycznie we dwoje", go="Znajdź mój lot", res="Loty w obie strony z {city} w ciągu najbliższych 10 dni", under="poniżej {max} $", none="Obecnie brak lotów w obie strony poniżej {max} $ z {city} w ciągu najbliższych 10 dni. Wybierz inne miasto wylotu albo wróć wkrótce: ceny aktualizują się co godzinę.", notype="Na razie nic w tej kategorii. Spróbuj innej.", direct="Bezpośredni", book="Zobacz lot", note="Ceny z ostatnich wyszukiwań lotów (aktualizacja {t}), nie na żywo. Sprawdź cenę końcową przed rezerwacją. Możemy otrzymać prowizję, bez dodatkowych kosztów dla Ciebie.", loading="Szukamy lotów…", err="Nie udało się wczytać lotów. Spróbuj ponownie."),
 "cs": dict(budget="Rozpočet", upto="do", pill="Příštích 10 dní · zpáteční · do {max} $", nav="Výlety", h1="Letíme!", sub="Levné zpáteční lety v příštích 10 dnech, do {max} $, z místa, kde jste.", frm="Odlet z", any="Levně, kamkoli", beach="Dovolená u moře", city="Výlet do města", love="Romanticky ve dvou", go="Najít můj let", res="Zpáteční lety z {city} v příštích 10 dnech", under="pod {max} $", none="Momentálně žádné zpáteční lety pod {max} $ z {city} v příštích 10 dnech. Zkuste jiné město odletu nebo se brzy vraťte: ceny se aktualizují každou hodinu.", notype="V této kategorii teď nic není. Zkuste jinou.", direct="Přímý", book="Zobrazit let", note="Ceny z nedávných vyhledávání letů (aktualizováno {t}), ne aktuální ceny. Před rezervací zkontrolujte konečnou cenu. Můžeme získat provizi, bez dalších nákladů pro vás.", loading="Hledáme lety…", err="Lety se nepodařilo načíst. Zkuste to znovu."),
 "hu": dict(budget="Keret", upto="legfeljebb", pill="Következő 10 nap · retúr · legfeljebb {max} $", nav="Kiruccanások", h1="Irány a nyaralás!", sub="Olcsó retúr repülőjegyek a következő 10 napra, legfeljebb {max} $-ért, onnan, ahol vagy.", frm="Indulás innen", any="Olcsón, bárhová", beach="Tengerparti nyaralás", city="Városlátogatás", love="Romantikusan kettesben", go="Járat keresése", res="Retúr járatok innen: {city}, a következő 10 napban", under="{max} $ alatt", none="Jelenleg nincs {max} $ alatti retúr járat innen: {city}, a következő 10 napban. Próbálj másik indulási várost, vagy nézz vissza hamarosan: az árak óránként frissülnek.", notype="Ebben a kategóriában most nincs semmi. Próbálj egy másikat.", direct="Közvetlen", book="Járat megtekintése", note="Az árak friss járatkeresésekből származnak (frissítve: {t}), nem élő árak. Foglalás előtt ellenőrizd a végső árat. Jutalékot kaphatunk, neked ez nem kerül többe.", loading="Járatok keresése…", err="Nem sikerült betölteni a járatokat. Próbáld újra."),
 "el": dict(budget="Προϋπολογισμός", upto="έως", pill="Επόμενες 10 ημέρες · με επιστροφή · έως {max} $", nav="Αποδράσεις", h1="Πάμε διακοπές!", sub="Φθηνές πτήσεις με επιστροφή τις επόμενες 10 ημέρες, έως {max} $, από εκεί που βρίσκεστε.", frm="Αναχώρηση από", any="Φθηνά, οπουδήποτε", beach="Διακοπές στη θάλασσα", city="Ταξίδι σε πόλη", love="Ρομαντικά για δύο", go="Βρες μου πτήση", res="Πτήσεις με επιστροφή από {city} τις επόμενες 10 ημέρες", under="κάτω από {max} $", none="Αυτή τη στιγμή δεν υπάρχουν πτήσεις με επιστροφή κάτω από {max} $ από {city} τις επόμενες 10 ημέρες. Δοκιμάστε άλλη πόλη αναχώρησης ή ελάτε ξανά σύντομα: οι τιμές ενημερώνονται κάθε ώρα.", notype="Δεν υπάρχει τίποτα σε αυτή την κατηγορία τώρα. Δοκιμάστε άλλη.", direct="Απευθείας", book="Δείτε την πτήση", note="Τιμές από πρόσφατες αναζητήσεις πτήσεων (ενημέρωση {t}), όχι ζωντανές τιμές. Ελέγξτε την τελική τιμή πριν κλείσετε. Μπορεί να λάβουμε προμήθεια, χωρίς επιπλέον κόστος για εσάς.", loading="Αναζήτηση πτήσεων…", err="Δεν ήταν δυνατή η φόρτωση των πτήσεων. Δοκιμάστε ξανά."),
}

# Result filters and the hotel button ({city} = destination)
X = {
 "en": ("Direct only", "Weekend trips", "Hotels in {city}", "No flights match these filters right now. Try turning one off."),
 "he": ("רק טיסות ישירות", "סופי שבוע", "מלונות ב-{city}", "כרגע אין טיסות שמתאימות לסינון. נסו לבטל אחד מהם."),
 "de": ("Nur Direktflüge", "Wochenendtrips", "Hotels in {city}", "Gerade passen keine Flüge zu diesen Filtern. Schalte einen aus."),
 "fr": ("Vols directs", "Week-ends", "Hôtels à {city}", "Aucun vol ne correspond à ces filtres pour l'instant. Désactivez-en un."),
 "it": ("Solo diretti", "Weekend", "Hotel a {city}", "Al momento nessun volo corrisponde ai filtri. Prova a disattivarne uno."),
 "es": ("Solo directos", "Fines de semana", "Hoteles en {city}", "Ahora no hay vuelos con estos filtros. Prueba a quitar uno."),
 "nl": ("Alleen direct", "Weekendtrips", "Hotels in {city}", "Nu geen vluchten met deze filters. Zet er een uit."),
 "sv": ("Bara direktflyg", "Helgresor", "Hotell i {city}", "Inga flyg matchar filtren just nu. Prova att stänga av ett."),
 "no": ("Bare direktefly", "Helgeturer", "Hoteller i {city}", "Ingen fly passer filtrene akkurat nå. Prøv å slå av ett."),
 "da": ("Kun direkte fly", "Weekendture", "Hoteller i {city}", "Ingen fly passer til filtrene lige nu. Prøv at slå et fra."),
 "fi": ("Vain suorat", "Viikonloppumatkat", "Hotellit: {city}", "Suodattimiin ei nyt sovi lentoja. Kokeile poistaa yksi."),
 "pl": ("Tylko bezpośrednie", "Weekendowe wypady", "Hotele: {city}", "Teraz żaden lot nie pasuje do filtrów. Wyłącz jeden z nich."),
 "cs": ("Jen přímé lety", "Víkendové výlety", "Hotely: {city}", "Teď filtrům neodpovídá žádný let. Zkuste jeden vypnout."),
 "hu": ("Csak közvetlen", "Hétvégi utak", "Szállodák: {city}", "Most egy járat sem felel meg a szűrőknek. Kapcsolj ki egyet."),
 "el": ("Μόνο απευθείας", "Σαββατοκύριακα", "Ξενοδοχεία: {city}", "Καμία πτήση δεν ταιριάζει τώρα με τα φίλτρα. Απενεργοποιήστε ένα."),
}
for _l, _v in X.items():
    T[_l].update(dict(zip(("fdirect", "fweekend", "hotel", "nofit"), _v)))
# price label on each card, and the extra line under the results
Y = {
 "en": ("per person, return", "Low-cost fares usually include only a small bag, and prices can change quickly."),
 "he": ("לאדם, הלוך-חזור", "בטיסות לואו-קוסט המחיר כולל בדרך כלל רק תיק קטן, והמחירים יכולים להשתנות מהר."),
 "de": ("pro Person, hin und zurück", "Billigtarife enthalten meist nur ein kleines Gepäckstück, und die Preise können sich schnell ändern."),
 "fr": ("par personne, aller-retour", "Les tarifs low-cost n'incluent souvent qu'un petit sac, et les prix peuvent vite changer."),
 "it": ("a persona, andata e ritorno", "Le tariffe low cost di solito includono solo una borsa piccola, e i prezzi possono cambiare in fretta."),
 "es": ("por persona, ida y vuelta", "Las tarifas low cost suelen incluir solo un bolso pequeño, y los precios pueden cambiar rápido."),
 "nl": ("per persoon, retour", "Budgettarieven bevatten meestal alleen een kleine tas, en prijzen kunnen snel veranderen."),
 "sv": ("per person, tur och retur", "Lågprisbiljetter ingår oftast bara en liten väska, och priserna kan ändras snabbt."),
 "no": ("per person, tur-retur", "Lavprisbilletter inkluderer som regel bare en liten veske, og prisene kan endre seg raskt."),
 "da": ("pr. person, retur", "Lavprisbilletter inkluderer som regel kun en lille taske, og priserne kan ændre sig hurtigt."),
 "fi": ("hlö, meno-paluu", "Halpalentojen hintaan kuuluu yleensä vain pieni laukku, ja hinnat voivat muuttua nopeasti."),
 "pl": ("za osobę, w obie strony", "Tanie bilety zwykle obejmują tylko mały bagaż, a ceny mogą szybko się zmieniać."),
 "cs": ("za osobu, zpáteční", "Nízkonákladové letenky obvykle zahrnují jen malé zavazadlo a ceny se mohou rychle měnit."),
 "hu": ("fejenként, retúr", "A fapados jegyek általában csak egy kis táskát tartalmaznak, és az árak gyorsan változhatnak."),
 "el": ("ανά άτομο, με επιστροφή", "Τα low-cost εισιτήρια συνήθως περιλαμβάνουν μόνο μια μικρή τσάντα, και οι τιμές αλλάζουν γρήγορα."),
}
for _l, _v in Y.items():
    T[_l].update(pp=_v[0], bag=_v[1])
PKG = {"en": "Flight + hotel", "he": "טיסה + מלון", "de": "Flug + Hotel", "fr": "Vol + hôtel", "it": "Volo + hotel", "es": "Vuelo + hotel", "nl": "Vlucht + hotel", "sv": "Flyg + hotell", "no": "Fly + hotell", "da": "Fly + hotel", "fi": "Lento + hotelli", "pl": "Lot + hotel", "cs": "Let + hotel", "hu": "Repülő + szálloda", "el": "Πτήση + ξενοδοχείο"}
for _l, _v in PKG.items():
    T[_l]["pkg"] = _v
PRICE_AGE = {
 "en": [
  "Price found",
  "Prices change often, especially on low-cost airlines, and the price on the booking site may be different. You'll see the final price there before you pay."
 ],
 "he": [
  "המחיר נמצא",
  "מחירי טיסות משתנים לעתים קרובות, במיוחד בחברות הלואו-קוסט, והמחיר באתר ההזמנה יכול להיות שונה. את המחיר הסופי תראו שם לפני התשלום."
 ],
 "de": [
  "Preis gefunden",
  "Flugpreise ändern sich oft, vor allem bei Billigairlines, und der Preis auf der Buchungsseite kann abweichen. Den Endpreis siehst du dort vor dem Bezahlen."
 ],
 "fr": [
  "Prix trouvé",
  "Les prix des vols changent souvent, surtout chez les low-cost, et le prix sur le site de réservation peut être différent. Le prix final s'affiche avant le paiement."
 ],
 "it": [
  "Prezzo trovato",
  "I prezzi dei voli cambiano spesso, soprattutto con le low cost, e il prezzo sul sito di prenotazione può essere diverso. Il prezzo finale lo vedi lì prima di pagare."
 ],
 "es": [
  "Precio encontrado",
  "Los precios de los vuelos cambian a menudo, sobre todo en las low cost, y el precio en la web de reserva puede ser distinto. Verás el precio final allí antes de pagar."
 ],
 "nl": [
  "Prijs gevonden",
  "Vliegprijzen veranderen vaak, vooral bij budgetmaatschappijen, en de prijs op de boekingssite kan afwijken. De eindprijs zie je daar voordat je betaalt."
 ],
 "sv": [
  "Pris hittat",
  "Flygpriser ändras ofta, särskilt hos lågprisbolag, och priset på bokningssidan kan vara ett annat. Slutpriset ser du där innan du betalar."
 ],
 "no": [
  "Pris funnet",
  "Flypriser endrer seg ofte, særlig hos lavprisselskaper, og prisen på bestillingssiden kan være en annen. Sluttprisen ser du der før du betaler."
 ],
 "da": [
  "Pris fundet",
  "Flypriser ændrer sig ofte, især hos lavprisselskaber, og prisen på bookingsiden kan være en anden. Slutprisen ser du dér, før du betaler."
 ],
 "fi": [
  "Hinta löydetty",
  "Lentojen hinnat muuttuvat usein, varsinkin halpalentoyhtiöillä, ja varaussivun hinta voi olla eri. Lopullisen hinnan näet siellä ennen maksua."
 ],
 "pl": [
  "Cena znaleziona",
  "Ceny lotów często się zmieniają, zwłaszcza w tanich liniach, a cena na stronie rezerwacji może być inna. Ostateczną cenę zobaczysz tam przed zapłatą."
 ],
 "cs": [
  "Cena nalezena",
  "Ceny letenek se často mění, hlavně u nízkonákladových aerolinek, a cena na rezervační stránce se může lišit. Konečnou cenu uvidíte tam před zaplacením."
 ],
 "hu": [
  "Ár megtalálva",
  "A repülőjegyárak gyakran változnak, főleg a fapadosoknál, és a foglalási oldalon más lehet az ár. A végső árat ott látod fizetés előtt."
 ],
 "el": [
  "Η τιμή βρέθηκε",
  "Οι τιμές των πτήσεων αλλάζουν συχνά, ειδικά στις low-cost εταιρείες, και η τιμή στη σελίδα κράτησης μπορεί να διαφέρει. Την τελική τιμή θα τη δείτε εκεί πριν πληρώσετε."
 ]
}
for _l, _v in PRICE_AGE.items():
    T[_l].update(age=_v[0], chg=_v[1])
EXP_DOM = {"de": "www.expedia.de", "fr": "www.expedia.fr", "it": "www.expedia.it", "es": "www.expedia.es", "nl": "www.expedia.nl",
           "sv": "www.expedia.se", "no": "www.expedia.no", "da": "www.expedia.dk", "fi": "www.expedia.fi"}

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
      "America/Denver": "CHI", "America/Miami": "MIA", "America/Kentucky/Louisville": "NYC", "America/Indiana/Indianapolis": "CHI", "America/Edmonton": "YTO", "America/Winnipeg": "YTO", "Australia/Brisbane": "SYD", "Australia/Perth": "SYD", "Europe/Vilnius": "WAW", "Europe/Riga": "WAW", "Europe/Tallinn": "HEL", "Europe/Ljubljana": "VIE",
      "Europe/Zagreb": "VIE", "Europe/Belgrade": "BUD", "Asia/Nicosia": "ATH", "Asia/Famagusta": "ATH"}
COUNTRY_ORIGIN = {"IL": "TLV", "GB": "LON", "IE": "DUB", "FR": "PAR", "DE": "BER", "NL": "AMS", "BE": "BRU", "LU": "BRU", "ES": "MAD",
                  "PT": "LIS", "IT": "ROM", "MT": "ROM", "AT": "VIE", "CH": "ZRH", "CZ": "PRG", "SK": "VIE", "SI": "VIE", "HR": "VIE",
                  "HU": "BUD", "RS": "BUD", "PL": "WAW", "LT": "WAW", "LV": "WAW", "EE": "HEL", "DK": "CPH", "SE": "STO", "NO": "OSL",
                  "IS": "LON", "FI": "HEL", "GR": "ATH", "CY": "ATH", "TR": "IST", "RO": "BUH", "BG": "SOF", "AE": "DXB", "QA": "DXB",
                  "BH": "DXB", "OM": "DXB", "KW": "DXB", "SA": "DXB", "US": "NYC", "CA": "YTO", "MX": "MEX", "BR": "SAO", "TH": "BKK",
                  "JP": "TYO", "AU": "SYD", "NZ": "SYD", "SG": "SIN", "MY": "SIN", "ID": "SIN", "IN": "DEL"}
ORIGIN_COUNTRY = {"TLV": "IL", "LON": "GB", "MAN": "GB", "DUB": "IE", "PAR": "FR", "BER": "DE", "FRA": "DE", "MUC": "DE", "HAM": "DE",
                  "AMS": "NL", "BRU": "BE", "MAD": "ES", "BCN": "ES", "LIS": "PT", "ROM": "IT", "MIL": "IT", "VIE": "AT", "ZRH": "CH",
                  "PRG": "CZ", "BUD": "HU", "WAW": "PL", "KRK": "PL", "CPH": "DK", "STO": "SE", "OSL": "NO", "HEL": "FI", "ATH": "GR",
                  "IST": "TR", "BUH": "RO", "SOF": "BG", "DXB": "AE", "NYC": "US", "LAX": "US", "CHI": "US", "MIA": "US", "YTO": "CA",
                  "MEX": "MX", "SAO": "BR", "BKK": "TH", "TYO": "JP", "SYD": "AU", "SIN": "SG", "DEL": "IN"}
LANG_ORIGIN = {"en": "LON", "de": "BER", "fr": "PAR", "it": "ROM", "es": "MAD", "nl": "AMS", "sv": "STO", "no": "OSL", "da": "CPH",
               "fi": "HEL", "pl": "WAW", "cs": "PRG", "hu": "BUD", "el": "ATH", "he": "TLV"}

CSS = """
  .fly-page { background: linear-gradient(180deg, #CDEBFF 0%, #EAF6FF 48%, var(--bg) 100%); }
  .fly-hero { position: relative; overflow: hidden; }
  .fly-hero::before, .fly-hero::after { content: ""; position: absolute; border-radius: 50%; filter: blur(2px); pointer-events: none; }
  .fly-hero::before { width: 520px; height: 180px; top: 40px; inset-inline-start: -120px; background: radial-gradient(closest-side, rgba(255,255,255,.95), rgba(255,255,255,0)); }
  .fly-hero::after { width: 640px; height: 220px; bottom: 60px; inset-inline-end: -160px; background: radial-gradient(closest-side, rgba(255,255,255,.9), rgba(255,255,255,0)); }
  .fly-wrap { position: relative; z-index: 1; max-width: 1180px; margin: 0 auto; padding: clamp(28px, 5vh, 56px) 20px 40px; display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: 32px; align-items: center; min-height: calc(100vh - 56px); }
  .fly-pill { display: inline-flex; align-items: center; gap: 8px; background: #fff; color: #0B2A4A; border-radius: 999px; padding: 7px 14px; font-weight: 700; font-size: 14px; box-shadow: 0 6px 18px rgba(11,42,74,.10); }
  .fly-pill b { color: var(--bloom); }
  .fly-copy h1 { font: 800 clamp(46px, 7vw, 88px)/1.08 var(--text); letter-spacing: -.035em; margin: 14px 0 8px; padding-bottom: .1em; background: linear-gradient(100deg, #0B2A4A 10%, #1B6C9E 55%, #B8326A 95%); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .fly-copy .sub { font-size: clamp(17px, 1.8vw, 20px); color: #33465C; margin: 0 0 20px; max-width: 34ch; }
  .fly-from { display: inline-flex; align-items: center; gap: 10px; background: #fff; border-radius: 999px; padding: 6px 6px 6px 16px; margin-bottom: 18px; font-weight: 700; color: #0B2A4A; box-shadow: 0 6px 18px rgba(11,42,74,.10); }
  .fly-from select { font: 700 16px var(--text); color: #fff; background: #0B2A4A; border: 0; border-radius: 999px; padding: 9px 14px; }
  .fly-row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 18px; }
  .fly-row .fly-from { margin-bottom: 0; }
  .fly-budget { display: inline-flex; align-items: center; gap: 4px; background: #fff; border-radius: 999px; padding: 5px; box-shadow: 0 6px 18px rgba(11,42,74,.10); }
  .fly-budget span { font-weight: 700; color: #0B2A4A; padding: 0 6px 0 10px; }
  .fly-budget button { border: 0; background: none; color: #0B2A4A; font: 800 15px var(--text); padding: 8px 12px; border-radius: 999px; cursor: pointer; }
  .fly-budget button[aria-pressed="true"] { background: linear-gradient(100deg, #B8326A, #E0558E); color: #fff; }
  .fly-budget button:focus-visible { outline: 3px solid #0B2A4A; outline-offset: 2px; }
  .fly-types { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin: 0 0 20px; }
  .fly-types button { position: relative; display: block; padding: 0; border: 0; border-radius: 18px; overflow: hidden; cursor: pointer; aspect-ratio: 4 / 5; background: #0B2A4A; box-shadow: 0 8px 22px rgba(11,42,74,.16); transition: transform .25s ease, box-shadow .25s ease; }
  .fly-types img { width: 100%; height: 100%; object-fit: cover; transition: transform .5s ease; }
  .fly-types button::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,28,50,0) 35%, rgba(8,28,50,.82)); }
  .fly-types .lbl { position: absolute; z-index: 1; inset: auto 8px 10px 8px; color: #fff; font: 800 14.5px/1.2 var(--text); text-align: center; }
  .fly-types .ic { position: absolute; z-index: 1; top: 8px; inset-inline-start: 8px; font-size: 20px; line-height: 1; background: rgba(255,255,255,.9); border-radius: 999px; padding: 5px 7px; }
  .fly-types button:hover { transform: translateY(-3px); }
  .fly-types button:hover img { transform: scale(1.06); }
  .fly-types button[aria-pressed="true"] { box-shadow: 0 0 0 3px #fff, 0 0 0 6px var(--bloom), 0 12px 28px rgba(184,50,106,.3); }
  .fly-types button[aria-pressed="true"]::before { content: "✓"; position: absolute; z-index: 2; top: 8px; inset-inline-end: 8px; width: 26px; height: 26px; border-radius: 50%; background: var(--bloom); color: #fff; font: 800 15px/26px var(--text); text-align: center; }
  .fly-go { display: inline-flex; align-items: center; justify-content: center; gap: 12px; width: 100%; max-width: 460px; border: 0; border-radius: 999px; padding: 20px 30px; font: 800 22px var(--text); color: #fff; cursor: pointer; background: linear-gradient(100deg, #B8326A, #E0558E 55%, #F08A4B); box-shadow: 0 16px 36px rgba(184,50,106,.38); transition: transform .2s ease, box-shadow .2s ease; }
  .fly-go:hover { transform: translateY(-2px); box-shadow: 0 20px 44px rgba(184,50,106,.45); }
  .fly-go .pl { display: inline-block; transition: transform .3s ease; }
  .fly-go:hover .pl { transform: translateX(6px) rotate(-8deg); }
  [dir="rtl"] .fly-go .pl { transform: scaleX(-1); }
  [dir="rtl"] .fly-go:hover .pl { transform: scaleX(-1) translateX(6px) rotate(-8deg); }
  .fly-art { position: relative; }
  .fly-art img { width: 100%; height: auto; filter: drop-shadow(0 24px 30px rgba(11,42,74,.18)); animation: fly-float 7s ease-in-out infinite; }
  .fly-art svg { position: absolute; inset: -6% -4% auto auto; width: 70%; overflow: visible; }
  .fly-art svg path { fill: none; stroke: #1B6C9E; stroke-width: 2.5; stroke-dasharray: 2 10; stroke-linecap: round; opacity: .55; }
  @keyframes fly-float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-12px); } }
  @media (prefers-reduced-motion: reduce) { .fly-art img { animation: none; } }
  .fly-card button:focus-visible, .fly-card select:focus-visible, .fly-res a:focus-visible { outline: 3px solid #0B2A4A; outline-offset: 3px; }
  .fly-res { max-width: 1180px; margin: 0 auto; padding: 8px 20px 20px; }
  .fly-res[hidden] { display: none; }
  .fly-res h2 { font: 800 clamp(26px, 3.2vw, 38px)/1.1 var(--text); letter-spacing: -.02em; margin: 0 0 6px; color: #0B2A4A; }
  .fly-res .msg { color: var(--muted); margin: 0 0 18px; font-weight: 600; }
  .fly-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 14px; }
  .fly-item { display: flex; flex-direction: column; background: var(--surface); border-radius: 22px; overflow: hidden; text-decoration: none; color: inherit; box-shadow: 0 10px 28px rgba(11,42,74,.10); transition: transform .2s ease, box-shadow .2s ease; }
  .fly-main { display: grid; flex: 1; text-decoration: none; color: inherit; }
  .fly-more { display: grid; grid-template-columns: 1fr; gap: 8px; margin: 0 16px 16px; }
  .fly-pkg { display: block; padding: 9px 12px; border-radius: 999px; text-align: center; text-decoration: none; background: #0B2A4A; color: #fff; font-weight: 800; font-size: 14.5px; }
  .fly-pkg::before { content: "✈ + 🏨 "; }
  .fly-pkg:hover { background: #1B6C9E; }
  .fly-hotel { display: block; margin: 0; padding: 9px 12px; border: 1.5px solid var(--line); border-radius: 999px; text-align: center; text-decoration: none; color: var(--aegean); font-weight: 800; font-size: 14.5px; }
  .fly-hotel::before { content: "🏨 "; }
  .fly-hotel:hover { border-color: var(--sea); background: var(--sea-tint); }
  .fly-filters { display: flex; flex-wrap: wrap; gap: 8px; margin: 4px 0 10px; }
  .fly-filters button { border: 1.5px solid #0B2A4A; background: #fff; color: #0B2A4A; font: 800 14.5px var(--text); padding: 8px 16px; border-radius: 999px; cursor: pointer; }
  .fly-filters button[aria-pressed="true"] { background: #0B2A4A; color: #fff; }
  .fly-filters button[aria-pressed="true"]::before { content: "✓ "; }
  .fly-filters button:focus-visible { outline: 3px solid var(--bloom); outline-offset: 2px; }
  .fly-item:hover { transform: translateY(-4px); box-shadow: 0 18px 40px rgba(11,42,74,.18); }
  .fly-item .ph { position: relative; display: block; aspect-ratio: 16 / 10; overflow: hidden; background: var(--sea-tint); }
  .fly-item .ph img { width: 100%; height: 100%; object-fit: cover; transition: transform .5s ease; }
  .fly-item:hover .ph img { transform: scale(1.06); }
  .fly-item .p { position: absolute; bottom: 10px; inset-inline-end: 10px; background: linear-gradient(100deg, #B8326A, #E0558E); color: #fff; font: 800 21px var(--text); border-radius: 999px; padding: 6px 14px; box-shadow: 0 6px 16px rgba(0,0,0,.25); }
  .fly-item .cr { position: absolute; top: 0; inset-inline-start: 0; max-width: 80%; background: rgba(0,0,0,.55); color: #fff; font-size: 10.5px; line-height: 1.3; padding: 3px 7px; border-end-end-radius: 8px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .fly-item .bd { display: grid; gap: 4px; padding: 14px 16px 16px; }
  .fly-item b { font: 800 20px var(--text); color: var(--ink); }
  .fly-item small { color: var(--muted); font-size: 14.5px; }
  .fly-item small.pp { font-size: 12.5px; margin-top: -3px; }
  .fly-item small.age { font-size: 12px; }
  .fly-chg { background: #FFF6E5; color: #6B4A12; border-radius: 12px; padding: 10px 14px; margin: 0 0 14px; font-size: 14.5px; font-weight: 600; }
  .fly-chg[hidden] { display: none; }
  .fly-item .tag { justify-self: start; background: var(--sea-tint); color: var(--aegean); border-radius: 999px; padding: 3px 10px; font-size: 12.5px; font-weight: 800; }
  .fly-item .go2 { color: var(--sea); font-weight: 800; font-size: 15px; margin-top: 4px; }
  .fly-note { font-size: 13.5px; color: var(--muted); margin: 18px 0 0; }
  @media (max-width: 900px) {
    .fly-wrap { grid-template-columns: 1fr; min-height: 0; gap: 8px; padding-top: 18px; }
    .fly-art { order: -1; max-width: 340px; margin: 0 auto; }
    .fly-copy { text-align: center; } .fly-copy .sub { margin-inline: auto; } .fly-row { justify-content: center; }
  }
  @media (max-width: 600px) {
    .fly-types { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; } .fly-types button { aspect-ratio: 16 / 10; } .fly-copy h1 { margin-top: 10px; } .fly-copy .sub { margin-bottom: 14px; } .fly-from { margin-bottom: 12px; }
    .fly-go { font-size: 20px; padding: 18px 22px; }
    .fly-list { grid-template-columns: 1fr 1fr; gap: 10px; } .fly-item b { font-size: 16px; } .fly-item .p { font-size: 17px; padding: 4px 10px; } .fly-item .bd { padding: 10px 12px 12px; } .fly-more { margin: 0 10px 12px; gap: 6px; } .fly-hotel, .fly-pkg { font-size: 13px; padding: 8px 6px; } .fly-art { max-width: 180px; } .fly-art svg { display: none; } .fly-row { margin-bottom: 12px; gap: 8px; }
  }
"""


def page(lang, origins, root):
    t = T[lang]
    opts = "".join('<option value="%s">%s</option>' % (esc(c), esc(n)) for c, n in sorted(origins.items(), key=lambda x: x[1]))
    js_cfg = json.dumps({"t": t, "types": TYPES, "tz": TZ, "cc": COUNTRY_ORIGIN, "oc": ORIGIN_COUNTRY, "def": LANG_ORIGIN[lang], "data": root + "fly/deals.json", "img": root + "img/", "exp": EXP_DOM.get(lang, "www.expedia.com"), "sub": "fly" + ("" if lang == "en" else "-" + lang), "kl": "nb" if lang == "no" else lang,
                         "lang": "nb" if lang == "no" else lang}, ensure_ascii=False).replace("</", "<\\/")
    body = """<main id="main" class="fly-page">
<section class="fly-hero">
  <div class="fly-wrap">
    <div class="fly-copy fly-card">
      <span class="fly-pill"><span aria-hidden="true">✈</span> <span id="fly-pill">%(pill)s</span></span>
      <h1>%(h1)s</h1>
      <p class="sub" id="fly-sub">%(sub)s</p>
      <div class="fly-row">
        <label class="fly-from">%(frm)s <select id="fly-from">%(opts)s</select></label>
        <div class="fly-budget" role="group" aria-label="%(budget)s" id="fly-budget"><span>%(upto)s</span><button type="button" aria-pressed="true" data-v="99">$99</button><button type="button" aria-pressed="false" data-v="149">$149</button><button type="button" aria-pressed="false" data-v="199">$199</button></div>
      </div>
      <div class="fly-types" role="group" aria-label="%(nav)s" id="fly-types">
        <button type="button" aria-pressed="true" data-t="any"><img src="%(root)simg/fly-t-any.jpg" alt="" width="640" height="480"><span class="ic" aria-hidden="true">🌍</span><span class="lbl">%(any)s</span></button>
        <button type="button" aria-pressed="false" data-t="beach"><img src="%(root)simg/fly-t-beach.jpg" alt="" width="640" height="480"><span class="ic" aria-hidden="true">🏖️</span><span class="lbl">%(beach)s</span></button>
        <button type="button" aria-pressed="false" data-t="city"><img src="%(root)simg/fly-t-city.jpg" alt="" width="640" height="480"><span class="ic" aria-hidden="true">🏙️</span><span class="lbl">%(city)s</span></button>
        <button type="button" aria-pressed="false" data-t="love"><img src="%(root)simg/fly-t-love.jpg" alt="" width="640" height="480"><span class="ic" aria-hidden="true">❤️</span><span class="lbl">%(love)s</span></button>
      </div>
      <button type="button" class="fly-go" id="fly-go"><span class="pl" aria-hidden="true">✈</span> %(go)s</button>
    </div>
    <div class="fly-art" aria-hidden="true">
      <svg viewBox="0 0 300 120"><path d="M10 110 C 80 20, 180 10, 290 30"/><text x="270" y="34" font-size="26" transform="rotate(12 280 28)">✈</text></svg>
      <img src="%(root)simg/fly-hero.webp" alt="" width="1248" height="992" fetchpriority="high">
    </div>
  </div>
</section>
<section class="fly-res" id="fly-res" hidden aria-live="polite">
  <h2 id="fly-h"></h2>
  <div class="fly-filters" id="fly-filters"><button type="button" aria-pressed="false" data-f="direct">%(fdirect)s</button><button type="button" aria-pressed="false" data-f="weekend">%(fweekend)s</button></div>
  <p class="msg" id="fly-msg"></p>
  <p class="fly-chg" id="fly-chg"></p>
  <div class="fly-list" id="fly-list"></div>
  <p class="fly-note" id="fly-note"></p>
</section>
</main>
<script>
(function () {
  var C = %(cfg)s, t = C.t, data = null, type = "any", budget = 99, direct = false, wknd = false;
  function M(txt) { return txt.split("{max}").join(String(budget)); }
  document.getElementById("fly-budget").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return; budget = +b.dataset.v;
    [].forEach.call(this.querySelectorAll("button"), function (c) { c.setAttribute("aria-pressed", String(c === b)); });
    document.getElementById("fly-pill").textContent = M(t.pill); document.getElementById("fly-sub").textContent = M(t.sub);
    if (data) show();
  });
  var sel = document.getElementById("fly-from"), list = document.getElementById("fly-list");
  var KEY = "fly-from-picked", saved = null; try { saved = localStorage.getItem(KEY); localStorage.removeItem("fly-from"); } catch (e) {}
  var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  function has(code) { return [].some.call(sel.options, function (o) { return o.value === code; }); }
  function pick(code) { if (code && has(code)) sel.value = code; }
  pick(C.tz[tz] || C.def);
  if (saved) pick(saved);
  else {
    // the visitor's country (Cloudflare, no cookies); the time zone refines it in big countries
    var ctl = window.AbortController ? new AbortController() : null; if (ctl) setTimeout(function () { ctl.abort(); }, 2500);
    fetch("https://www.cloudflare.com/cdn-cgi/trace", ctl ? { signal: ctl.signal } : {}).then(function (r) { return r.text(); }).then(function (txt) {
      var m = /loc=([A-Z]{2})/.exec(txt); if (!m) return;
      var cc = m[1], tzc = C.tz[tz], tzCountry = tzc && C.oc[tzc];
      pick(tzCountry === cc ? tzc : C.cc[cc]);
      if (data) show();
    }).catch(function () {});
  }
  sel.addEventListener("change", function () { try { localStorage.setItem(KEY, sel.value); } catch (e) {} if (data) show(); });
  document.getElementById("fly-types").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return; type = b.dataset.t;
    [].forEach.call(this.children, function (c) { c.setAttribute("aria-pressed", String(c === b)); });
    if (data) show();
  });
  function fmt(d) { try { return new Date(d + "T12:00:00").toLocaleDateString(C.lang, { day: "numeric", month: "short" }); } catch (e) { return d; } }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function avia(x) {
    var u = "https://www.aviasales.com" + x.l + (x.l.indexOf("?") > -1 ? "&" : "?") + "currency=usd";
    return "https://tp.media/r?" + new URLSearchParams({ campaign_id: "100", marker: "312658", p: "4114", sub_id: C.sub, trs: "608671", u: u });
  }
  document.getElementById("fly-filters").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    var on = b.getAttribute("aria-pressed") !== "true"; b.setAttribute("aria-pressed", String(on));
    if (b.dataset.f === "direct") direct = on; else wknd = on;
    if (data) show();
  });
  // "Price found: yesterday" from the search date in the Aviasales link
  function found(l) {
    var m = /search_date=(\d{2})(\d{2})(\d{4})/.exec(l || ""); if (!m) return "";
    var then = new Date(+m[3], +m[2] - 1, +m[1]), now = new Date(); now.setHours(0, 0, 0, 0);
    var n = Math.max(0, Math.round((now - then) / 864e5));
    try { return t.age + ": " + new Intl.RelativeTimeFormat(C.lang, { numeric: "auto" }).format(-n, "day"); } catch (e) { return ""; }
  }
  function day(d) { return new Date(d + "T12:00:00"); }
  // out on Thu, Fri or Sat, back on Sat, Sun or Mon, at most 4 nights
  function weekend(x) { var a = day(x.d), b = day(x.r), n = Math.round((b - a) / 864e5); return [4, 5, 6].indexOf(a.getDay()) > -1 && [6, 0, 1].indexOf(b.getDay()) > -1 && n >= 1 && n <= 4; }
  // "City, Country" so Expedia finds the right place (plain "Rhodes" can open Rhodes in France)
  function place(x) { var c = ""; try { c = x.cc ? new Intl.DisplayNames(["en"], { type: "region" }).of(x.cc) : ""; } catch (e) {} return x.city + (c ? ", " + c : ""); }
  function expedia(u, tag) { return "https://tp.media/r?" + new URLSearchParams({ campaign_id: "594", marker: "312658", p: "8645", sub_id: C.sub + "-" + tag, trs: "489655", u: u }); }
  function hotel(x) {
    return expedia("https://" + C.exp + "/Hotel-Search?" + new URLSearchParams({ destination: place(x), startDate: x.d, endDate: x.r, adults: "2" }), "hotel");
  }
  // Expedia flight + hotel package search, same dates, from the visitor's city
  function pkg(x) {
    return expedia("https://" + C.exp + "/go/package/search/FlightHotel/" + x.d + "/" + x.r + "?" + new URLSearchParams({ FromAirport: sel.value, Destination: place(x), NumAdult: "2", NumRoom: "1" }), "pkg");
  }
  function show() {
    var o = data.origins[sel.value]; if (!o) return;
    var city = sel.options[sel.selectedIndex].text;
    var offers = o.offers.filter(function (x) { return x.l && x.p <= budget && (type === "any" || (C.types[type] || []).indexOf(x.to) > -1); });
    var any = offers.filter(function (x) { return !x.alt; }).length;
    offers = offers.filter(function (x) { return (direct ? x.direct : !x.alt) && (!wknd || weekend(x)); });
    document.getElementById("fly-h").textContent = t.res.replace("{city}", city);
    document.getElementById("fly-msg").textContent = offers.length ? M(t.under) : any ? t.nofit : (type === "any" ? M(t.none).replace("{city}", city) : t.notype);
    list.textContent = "";
    offers.forEach(function (x, n) {
      var card = el("div", "fly-item"), a = el("a", "fly-main"); a.href = avia(x); a.target = "_blank"; a.rel = "sponsored noopener";
      var ph = el("span", "ph"), im = el("img"); im.src = x.img || (C.img + (n %% 2 ? "fly-t-beach.jpg" : "fly-t-any.jpg")); im.alt = ""; im.loading = "lazy"; im.width = 480; im.height = 300;
      ph.appendChild(im); ph.appendChild(el("span", "p", "$" + x.p));
      if (x.img) ph.appendChild(el("span", "cr", "\u00A9 " + x.by + " · " + x.lic + " · Wikimedia"));
      a.appendChild(ph);
      var bd = el("span", "bd");
      bd.appendChild(el("b", null, x.city)); bd.appendChild(el("small", null, fmt(x.d) + " – " + fmt(x.r))); bd.appendChild(el("small", "pp", t.pp)); var ag = found(x.l); if (ag) bd.appendChild(el("small", "age", ag));
      if (x.direct) bd.appendChild(el("span", "tag", t.direct));
      bd.appendChild(el("span", "go2", t.book)); a.appendChild(bd); card.appendChild(a);
      var row = el("span", "fly-more");
      var h = el("a", "fly-hotel", t.hotel.replace("{city}", x.city)); h.href = hotel(x); h.target = "_blank"; h.rel = "sponsored noopener"; row.appendChild(h);
      var pk = el("a", "fly-pkg", t.pkg); pk.href = pkg(x); pk.target = "_blank"; pk.rel = "sponsored noopener"; row.appendChild(pk);
      card.appendChild(row);
      list.appendChild(card);
    });
    document.getElementById("fly-note").textContent = t.note.replace("{t}", data.updated) + " " + t.bag;
    var cg = document.getElementById("fly-chg"); cg.textContent = t.chg; cg.hidden = !offers.length;
    document.getElementById("fly-res").hidden = false;
  }
  document.getElementById("fly-go").addEventListener("click", function () {
    var res = document.getElementById("fly-res");
    if (data) { show(); res.scrollIntoView({ behavior: "smooth" }); return; }
    res.hidden = false; document.getElementById("fly-h").textContent = t.loading; list.textContent = "";
    fetch(C.data).then(function (r) { return r.json(); }).then(function (d) { data = d; show(); res.scrollIntoView({ behavior: "smooth" }); })
      .catch(function () { document.getElementById("fly-h").textContent = t.err; });
  });
})();
</script>""" % dict(root=root, budget=esc(t["budget"]), upto=esc(t["upto"]), pill=esc(t["pill"]).replace("{max}", "99"), h1=esc(t["h1"]), sub=esc(t["sub"]).replace("{max}", "99"), frm=esc(t["frm"]), opts=opts, nav=esc(t["nav"]), any=esc(t["any"]),
                     beach=esc(t["beach"]), city=esc(t["city"]), love=esc(t["love"]), go=esc(t["go"]), fdirect=esc(t["fdirect"]), fweekend=esc(t["fweekend"]), cfg=js_cfg)
    return body


def build_fly(css, site, site_dir, cache_dir):
    src = os.path.join(cache_dir, "fly_deals.json")
    if not os.path.exists(src):
        print("fly: no data yet, page skipped")
        return []
    d = os.path.join(site_dir, "fly")
    os.makedirs(d, exist_ok=True)
    deals = json.load(open(src, encoding="utf-8"))
    try:
        photos = json.load(open(os.path.join(os.path.dirname(cache_dir), "templates", "fly_images.json"), encoding="utf-8"))
    except Exception:
        photos = {}
    for o in deals["origins"].values():
        for x in o["offers"]:
            ph = photos.get(x["to"]) or {}
            if ph.get("img"):
                x["img"], x["by"], x["lic"] = ph["img"], ph.get("by", ""), ph.get("lic", "")
    json.dump(deals, open(os.path.join(d, "deals.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    origins = {c: v["name"] for c, v in json.load(open(src, encoding="utf-8"))["origins"].items()}
    urls = []
    for lang in LANGS:
        root = "../" if lang == "en" else "../../"
        out = d if lang == "en" else os.path.join(site_dir, lang, "fly")
        os.makedirs(out, exist_ok=True)
        url = site + ("/fly/" if lang == "en" else "/%s/fly/" % lang)
        t = T[lang]
        html_page = RA.page_shell(css + CSS, "%s | Rhodes Travellers" % t["h1"], t["sub"].replace("{max}", "99"), url, "", page(lang, origins, root), root)
        html_page = html_page.replace('<html lang="en" dir="ltr">', '<html lang="%s" dir="%s">' % (lang, "rtl" if lang == "he" else "ltr"), 1)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html_page)
        urls.append(url)
    return urls
