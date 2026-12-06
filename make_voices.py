#!/usr/bin/env python3
"""Kapetan Nikos narration for the 360° tours in every site language.

Runs in GitHub Actions right after build_rhodes.py. Every stop (and the Old Town welcome) that has
no recording yet is spoken with a free Microsoft neural voice (edge-tts) and linked into the built
pages. Clips are kept in cache/voice between runs, so each text is spoken only once; change a text
and only that clip is made again. If the voice service can't be reached the build still goes out:
those stops simply keep the visitor's own device voice (Old Town) or the text (Lindos).

Local test without the voice service:  VOICE_FAKE=some.mp3 python make_voices.py
"""
import asyncio
import glob
import hashlib
import json
import os
import re
import shutil
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
CACHE = os.path.join(ROOT, "cache", "voice")
RATE = "-6%"          # a touch slower than default: a guide, not a news reader
BUDGET = 14 * 60      # seconds; whatever isn't done is picked up by the next run
FAKE = os.environ.get("VOICE_FAKE")

# one calm male voice per language
VOICES = {"en": "en-GB-RyanNeural", "he": "he-IL-AvriNeural", "el": "el-GR-NestorasNeural", "fr": "fr-FR-HenriNeural",
          "de": "de-DE-ConradNeural", "it": "it-IT-DiegoNeural", "es": "es-ES-AlvaroNeural", "nl": "nl-NL-MaartenNeural",
          "pl": "pl-PL-MarekNeural", "cs": "cs-CZ-AntoninNeural", "hu": "hu-HU-TamasNeural", "sv": "sv-SE-MattiasNeural",
          "da": "da-DK-JeppeNeural", "no": "nb-NO-FinnNeural", "fi": "fi-FI-HarriNeural"}

# the Old Town welcome, for languages that have no recorded one
WELCOME = {
    "fr": "Yassou ! Je suis le capitaine Nikos, et c’est moi qui vous guide aujourd’hui. Nous allons traverser la vieille ville de Rhodes, des remparts des chevaliers jusqu’au port de Mandraki. Faites glisser l’image pour regarder autour de vous, et passez à l’étape suivante quand vous êtes prêts.",
    "de": "Yassou! Ich bin Kapitän Nikos und heute Ihr Begleiter. Wir gehen gemeinsam durch die Altstadt von Rhodos, von den Mauern der Ritter bis zum Hafen Mandraki. Ziehen Sie das Bild, um sich umzusehen, und gehen Sie weiter, wann immer Sie bereit sind.",
    "it": "Yassou! Sono il capitano Nikos e oggi sarò la vostra guida. Attraverseremo la città vecchia di Rodi, dalle mura dei cavalieri fino al porto di Mandraki. Trascinate l’immagine per guardarvi intorno e andate avanti quando siete pronti.",
    "es": "¡Yassou! Soy el capitán Nikos y hoy seré vuestro guía. Vamos a recorrer el casco antiguo de Rodas, desde las murallas de los caballeros hasta el puerto de Mandraki. Arrastrad la imagen para mirar alrededor y pasad a la siguiente parada cuando estéis listos.",
    "nl": "Yassou! Ik ben kapitein Nikos en vandaag ben ik je gids. We lopen samen door de oude stad van Rhodos, van de muren van de ridders tot aan de haven van Mandraki. Sleep het beeld om rond te kijken en ga verder wanneer je er klaar voor bent.",
    "pl": "Yassou! Jestem kapitan Nikos i dziś będę waszym przewodnikiem. Przejdziemy razem przez Stare Miasto na Rodos, od murów rycerzy aż do portu Mandraki. Przeciągnijcie obraz, żeby się rozejrzeć, i idźcie dalej, kiedy będziecie gotowi.",
    "cs": "Yassou! Jsem kapitán Nikos a dnes vás provedu. Projdeme spolu staré město na Rhodosu, od hradeb rytířů až k přístavu Mandraki. Táhněte obraz, abyste se rozhlédli, a pokračujte, až budete připraveni.",
    "hu": "Jassu! Nikosz kapitány vagyok, ma én leszek az idegenvezetőd. Végigsétálunk Rodosz óvárosán, a lovagok falaitól egészen Mandraki kikötőjéig. Húzd a képet, hogy körülnézz, és lépj tovább, amikor készen állsz.",
    "sv": "Yassou! Jag är kapten Nikos och i dag är jag din guide. Vi går genom gamla stan på Rhodos, från riddarnas murar ända ner till hamnen Mandraki. Dra i bilden för att se dig omkring, och gå vidare när du är redo.",
    "da": "Yassou! Jeg er kaptajn Nikos, og i dag er jeg din guide. Vi går gennem gamlebyen på Rhodos, fra riddernes mure og helt ned til havnen Mandraki. Træk i billedet for at se dig omkring, og gå videre, når du er klar.",
    "no": "Yassou! Jeg er kaptein Nikos, og i dag er jeg guiden din. Vi går gjennom gamlebyen på Rhodos, fra riddernes murer og helt ned til havnen Mandraki. Dra i bildet for å se deg rundt, og gå videre når du er klar.",
    "fi": "Jassu! Olen kapteeni Nikos, ja tänään olen oppaasi. Kuljemme yhdessä Rodoksen vanhankaupungin läpi, ritarien muureilta aina Mandrakin satamaan asti. Vedä kuvaa katsoaksesi ympärillesi, ja jatka eteenpäin, kun olet valmis.",
}
WELCOME_LABELS = {"fr": "Le mot d’accueil de Nikos", "de": "Begrüßung von Nikos", "it": "Il benvenuto di Nikos", "es": "La bienvenida de Nikos",
                  "nl": "Welkom van Nikos", "pl": "Powitanie od Nikosa", "cs": "Uvítání od Nikose", "hu": "Nikosz köszöntője",
                  "sv": "Välkomnande från Nikos", "da": "Velkomst fra Nikos", "no": "Velkomst fra Nikos", "fi": "Nikosin tervehdys"}


def key(lang, text):
    return hashlib.sha1(("%s|%s|%s" % (VOICES[lang], RATE, text)).encode("utf-8")).hexdigest()[:16]


async def speak(lang, text, path):
    if FAKE:
        shutil.copyfile(FAKE, path)
        return
    import edge_tts
    tmp = path + ".part"
    await asyncio.wait_for(edge_tts.Communicate(text, VOICES[lang], rate=RATE).save(tmp), timeout=90)
    if os.path.getsize(tmp) < 2000:
        raise RuntimeError("empty clip")
    os.replace(tmp, path)


async def make_all(jobs):
    """jobs: {key: (lang, text)} -> set of keys whose clip is in the cache."""
    os.makedirs(CACHE, exist_ok=True)
    done, start, sem = set(), time.time(), asyncio.Semaphore(4)
    made = []

    async def one(k, lang, text):
        path = os.path.join(CACHE, k + ".mp3")
        if os.path.exists(path):
            done.add(k)
            return
        async with sem:
            for attempt in range(3):
                if time.time() - start > BUDGET:
                    return
                try:
                    await speak(lang, text, path)
                    done.add(k)
                    made.append(k)
                    return
                except Exception as e:   # noqa: BLE001 - one bad clip must not stop the others
                    print("  voice %s (%s) attempt %d failed: %s" % (k, lang, attempt + 1, e))
                    await asyncio.sleep(2 + attempt * 3)

    await asyncio.gather(*(one(k, l, t) for k, (l, t) in jobs.items()))
    out = os.environ.get("GITHUB_OUTPUT")   # tells the workflow whether the clip cache needs saving
    if out:
        with open(out, "a") as fh:
            fh.write("new=%d\n" % len(made))
    return done


def duration(path):
    try:
        from mutagen.mp3 import MP3
        return round(MP3(path).info.length, 2)
    except Exception:   # noqa: BLE001
        return 0


def publish(k, tour):
    folder = os.path.join(SITE, "guides", tour, "voice")
    os.makedirs(folder, exist_ok=True)
    dst = os.path.join(folder, k + ".mp3")
    if not os.path.exists(dst):
        shutil.copyfile(os.path.join(CACHE, k + ".mp3"), dst)
    return "/guides/%s/voice/%s.mp3" % (tour, k)


def local_file(url):
    return os.path.join(SITE, url.lstrip("/")) if url and url.startswith("/guides/") else None


def main():
    old_town = os.path.join(SITE, "guides", "rhodes-immersive-360", "index.html")
    jobs = {}
    pages = {}

    if os.path.isfile(old_town):
        page = open(old_town, encoding="utf-8").read()
        m = re.search(r'(<script id="clips" type="application/json">)(.+?)(</script>)', page, re.S)
        w = re.search(r"const welcomeTracks = (\{[^\n]*?\});", page)
        clips, welcome = json.loads(m[2]), json.loads(w[1]) if w else {}
        for lang, v in clips.items():
            if lang not in VOICES:
                continue
            for i, text in enumerate(v["captions"]):
                if i < len(v["audio"]) and not v["audio"][i] and text:
                    jobs[key(lang, text)] = (lang, text)
            if lang not in welcome and lang in WELCOME:
                jobs[key(lang, WELCOME[lang])] = (lang, WELCOME[lang])
        pages["old"] = (page, clips, welcome)

    tours = {}   # Lindos and every tour built by rhodes_tours.py keep their texts in a "tour-i18n" block
    for path in sorted(glob.glob(os.path.join(SITE, "guides", "*", "index.html"))   # English, then /<lang>/guides/<slug>/
                       + glob.glob(os.path.join(SITE, "*", "guides", "*", "index.html"))):
        if path == old_town:
            continue
        page = open(path, encoding="utf-8").read()
        m = re.search(r'<script id="tour-i18n" type="application/json">(.+?)</script>', page, re.S)
        if not m:
            continue
        texts = json.loads(m[1].replace("<\\/", "</"))
        for lang, v in texts.items():
            for row in v["stops"]:
                if not row.get("audio") and row.get("story") and lang in VOICES:
                    jobs[key(lang, row["story"])] = (lang, row["story"])
        tours[path] = (page, texts)

    print("narration: %d clips needed" % len(jobs))
    if not FAKE:
        try:
            import edge_tts  # noqa: F401
        except ImportError:
            print("edge-tts is not installed - skipping narration")
            return
    done = asyncio.run(make_all(jobs)) if jobs else set()
    print("narration: %d of %d clips ready" % (len(done), len(jobs)))

    if "old" in pages:
        page, clips, welcome = pages["old"]
        tour = "rhodes-immersive-360"
        for lang, v in clips.items():
            if lang not in VOICES:
                continue
            for i, text in enumerate(v["captions"]):
                k = key(lang, text)
                if i < len(v["audio"]) and not v["audio"][i] and k in done:
                    v["audio"][i] = publish(k, tour)
            # real lengths, so the progress bar works for every stop
            v["durations"] = [duration(local_file(a)) if local_file(a) and os.path.exists(local_file(a)) else 0 for a in v["audio"]]
            if lang not in welcome and lang in WELCOME and key(lang, WELCOME[lang]) in done:
                welcome[lang] = publish(key(lang, WELCOME[lang]), tour)
        blob = json.dumps(clips, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        page = re.sub(r'(<script id="clips" type="application/json">)(.+?)(</script>)', lambda m: m[1] + blob + m[3], page, count=1, flags=re.S)
        page = re.sub(r"const welcomeTracks = \{[^\n]*?\};", lambda m: "const welcomeTracks = " + json.dumps(welcome) + ";", page, count=1)
        labels = re.search(r"const welcomeLabels = (\{.*?\});", page, re.S)
        if labels:
            have = dict(re.findall(r"(\w+):\s*'([^']*)'", labels[1]))
            have.update({k: v for k, v in WELCOME_LABELS.items() if k not in have})
            page = page.replace(labels[0], "const welcomeLabels = " + json.dumps(have, ensure_ascii=False) + ";", 1)
        open(old_town, "w", encoding="utf-8").write(page)

    for path, (page, texts) in tours.items():
        slug = os.path.basename(os.path.dirname(path))
        for lang, v in texts.items():
            for row in v["stops"]:
                if not row.get("audio") and row.get("story") and lang in VOICES and key(lang, row["story"]) in done:
                    row["audio"] = publish(key(lang, row["story"]), slug)
        blob = json.dumps(texts, ensure_ascii=False).replace("</", "<\\/")
        page = re.sub(r'(<script id="tour-i18n" type="application/json">)(.+?)(</script>)', lambda m: m[1] + blob + m[3], page, count=1, flags=re.S)
        open(path, "w", encoding="utf-8").write(page)
    print("narration: pages updated")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:   # noqa: BLE001 - never block the site from going out
        print("narration skipped: %s" % e)
        sys.exit(0)
