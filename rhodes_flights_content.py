"""Content for /flights/ (checked 30 Nov 2026). Routes: airline sites, airports, press releases and FlightConnections.
Schedules change every season, so the page tells readers to check the airline. Unverified routes are left out."""

DESC = ("Flights to Rhodes: cheap prices found recently, direct flights from the UK, Germany, the Netherlands, "
        "Scandinavia, Israel and more, plus the airport and how to reach your hotel.")

LEAD = ("Rhodes has direct flights from much of Europe and from Israel between spring and autumn, and connections via "
        "Athens all year. Here are the cheapest prices found recently, the direct routes, and how to get from the airport to your hotel.")

ROUTES_INTRO = ("Most international flights to Rhodes run from about April or May to October. Outside the season, "
                "fly via Athens: Aegean and Sky Express fly Athens to Rhodes all year, in about an hour.")

ROUTES_NOTE = ("Based on summer 2026 schedules and routes already announced for 2027. Airlines change routes every season, "
               "and some flights are sold only as part of a package holiday, so check the airline's own website before you plan.")

# (country, [(airport, airlines, note)])
ROUTES = [
    ("United Kingdom", [
        ("London Gatwick", "British Airways, easyJet, Jet2", ""),
        ("London Stansted", "Jet2, Ryanair", ""),
        ("London Luton", "easyJet, Jet2, Wizz Air", ""),
        ("London Southend", "easyJet", "new for summer 2027"),
        ("Manchester", "easyJet, Jet2, Ryanair", ""),
        ("Birmingham", "easyJet, Jet2, Ryanair", ""),
        ("Bristol", "easyJet, Jet2", ""),
        ("East Midlands", "Jet2, Ryanair", ""),
        ("Leeds Bradford", "Jet2", ""),
        ("Liverpool", "Jet2", ""),
        ("Newcastle", "easyJet, Jet2", "Ryanair from summer 2027"),
        ("Glasgow", "Jet2", ""),
        ("Edinburgh", "easyJet, Jet2, Ryanair", ""),
        ("Belfast International", "easyJet, Jet2", ""),
        ("Exeter", "TUI", "summer 2027"),
    ]),
    ("Ireland", [
        ("Dublin", "Ryanair", ""),
        ("Cork", "Ryanair", ""),
    ]),
    ("Germany", [
        ("Frankfurt", "Condor, Discover, TUI fly", ""),
        ("Munich", "Condor, Discover, TUI fly", ""),
        ("Düsseldorf", "Condor, Eurowings, TUI fly", ""),
        ("Berlin", "Condor, Eurowings, easyJet", ""),
        ("Hamburg", "Condor, Eurowings", ""),
        ("Cologne/Bonn", "Eurowings", ""),
        ("Stuttgart", "Eurowings, TUI fly", ""),
    ]),
    ("Austria and Switzerland", [
        ("Vienna", "Austrian, Ryanair", ""),
        ("Zurich", "Condor, Edelweiss", ""),
        ("Geneva", "easyJet, Swiss", ""),
        ("Basel-Mulhouse", "easyJet", ""),
    ]),
    ("Netherlands, Belgium and France", [
        ("Amsterdam", "Transavia, easyJet, TUI fly", ""),
        ("Eindhoven", "Transavia, TUI fly", "check 2027 plans, the airport has works planned"),
        ("Brussels", "Brussels Airlines, TUI fly", ""),
        ("Paris Charles de Gaulle", "Air France", "July and August"),
        ("Paris Orly", "Transavia", ""),
    ]),
    ("Italy", [
        ("Rome Fiumicino", "ITA Airways, Ryanair, Neos, Wizz Air", ""),
        ("Milan Linate", "ITA Airways", ""),
        ("Milan Malpensa", "easyJet, Neos", ""),
        ("Milan Bergamo", "Ryanair, Neos", ""),
        ("Bologna", "Ryanair, Neos", ""),
        ("Naples", "easyJet, Ryanair", ""),
    ]),
    ("Scandinavia and Finland", [
        ("Oslo", "SAS, Norwegian", ""),
        ("Stockholm Arlanda", "SAS, Norwegian", ""),
        ("Copenhagen", "SAS, Norwegian", ""),
        ("Helsinki", "Finnair", ""),
    ]),
    ("Central Europe", [
        ("Kraków", "Wizz Air, Ryanair", ""),
        ("Warsaw Chopin", "Wizz Air", ""),
        ("Prague", "Smartwings, Ryanair", ""),
        ("Budapest", "Wizz Air, Ryanair", ""),
    ]),
    ("Israel", [
        ("Tel Aviv", "El Al, Arkia, Israir", "seasonal, about 1.5 hours"),
    ]),
    ("Within Greece", [
        ("Athens", "Aegean, Sky Express", "all year"),
        ("Thessaloniki", "Aegean, Sky Express", ""),
        ("Heraklion (Crete)", "Aegean, Sky Express", ""),
        ("Kos", "Sky Express", ""),
        ("Karpathos and Kastellorizo", "Olympic Air", ""),
    ]),
]

AIRPORT_HTML = """
<p><b>Rhodes International Airport "Diagoras" (RHO)</b> is on the west coast next to the village of Paradisi, about 14 km from Rhodes Town. It is open all year, and by far busiest in July and August.</p>
<p><b>Rental car:</b> the easiest way to reach the east-coast resorts such as Faliraki, Kolymbia, Lindos and Kiotari, and to explore the island. The local company <a href="../car-rental/">MY WAY Rent a Car</a> delivers cars free to the airport or your hotel, and you book on WhatsApp.</p>
<p><b>Bus:</b> a public bus runs between the airport and Rhodes Town. The stop is between the old and new terminal buildings. Buses are frequent in summer and fewer in winter, so check the current timetable. For the east-coast resorts, change in Rhodes Town to the KTEL buses.</p>
<p><b>Taxi:</b> the official taxi rank is in front of Arrivals. Agree the fare or check it with the driver before you set off.</p>
<p><b>Pre-booked transfer:</b> a driver waiting at Arrivals with your name and a fixed price, handy late at night or with children. See the transfer options on our <a href="../#arrive">trip planner</a>.</p>
"""

FAQ = [
    ("When are the cheapest flights to Rhodes?",
     "Usually in spring and autumn, roughly April to early June and late September to October, when direct flights are running but demand is lower. July and August are the busiest and most expensive months, so book early for summer."),
    ("Are there direct flights to Rhodes in winter?",
     "Very few international ones. Most direct flights from Europe and Israel run from about April or May to October. In winter, fly to Athens and connect: Aegean and Sky Express fly Athens to Rhodes all year in about an hour."),
    ("How long is the flight to Rhodes?",
     "Roughly 4 hours from London, 3 to 3.5 hours from Frankfurt or Munich, about 4 hours from Amsterdam, about 2.5 hours from Vienna, and about 1.5 hours from Tel Aviv. Athens to Rhodes takes about an hour."),
    ("Which airport do you fly into for Rhodes?",
     "Rhodes International Airport \"Diagoras\" (RHO), on the west coast near Paradisi, about 14 km from Rhodes Town."),
    ("How do I get from Rhodes airport to my hotel?",
     "By rental car, public bus to Rhodes Town, taxi from the rank in front of Arrivals, or a pre-booked transfer. For resorts on the east coast, a car or transfer is the easiest option."),
    ("Are the prices on this page live?",
     "No. They are the lowest prices other travellers found in recent searches, updated regularly. Fares change quickly, so always check the final price on the booking page."),
]
