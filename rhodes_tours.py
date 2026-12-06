"""360° tours built from templates/tours/<slug>.json (Butterfly Valley, Seven Springs, Filerimos, villages...).

Each tour is one page at /guides/<slug>/ with real Google panoramas, texts in all 15 site languages
(?lang=xx picks one), a language picker, booking cards and links to the other tours. Narration
clips are added after the build by make_voices.py (free neural voices), like the Lindos tour.
"""
import base64
import glob
import html
import json
import os
from urllib.parse import urlencode

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
TOUR_DIR = os.path.join(ROOT_DIR, "templates", "tours")
SITE = "https://rhodestravelers.com"
LANG_ORDER = ["en", "he", "el", "fr", "de", "it", "es", "nl", "pl", "cs", "hu", "sv", "da", "no", "fi"]
# the two older tours, shown in "More 360° tours" next to the ones built here
OLDER_TOURS = [("rhodes-immersive-360", {"en": "Old Town 360°", "he": "העיר העתיקה 360°", "el": "Παλιά Πόλη 360°", "fr": "Vieille ville 360°", "de": "Altstadt 360°", "it": "Città vecchia 360°", "es": "Casco antiguo 360°", "nl": "Oude stad 360°", "pl": "Stare Miasto 360°", "cs": "Staré město 360°", "hu": "Óváros 360°", "sv": "Gamla stan 360°", "da": "Gamlebyen 360°", "no": "Gamlebyen 360°", "fi": "Vanhakaupunki 360°"}),
               ("lindos-immersive-360", {"en": "Lindos 360°", "he": "לינדוס 360°", "el": "Λίνδος 360°", "fi": "Lindos 360°"})]
esc = html.escape


def embed_url(stop):
    pid = stop["pano"]
    if stop.get("kind") == "photo":   # photo spheres are passed as a small protobuf, base64 with "." for "="
        pid = base64.b64encode(b"\x08\x0a\x12" + bytes([len(pid)]) + pid.encode()).decode().replace("=", ".")
    return ("https://www.google.com/maps/embed?pb=!4v1796496250851!6m8!1m7!1s%s!2m2!1d%s!2d%s!3f%s!4f%s!5f0.4"
            % (pid, stop["lat"], stop["lon"], stop.get("heading", 0), stop.get("pitch", 0)))


def load_tours():
    tours = []
    for path in sorted(glob.glob(os.path.join(TOUR_DIR, "*.json"))):
        if os.path.basename(path).startswith("_"):
            continue
        with open(path, encoding="utf-8") as fh:
            tours.append(json.load(fh))
    return tours


PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__TITLE__ | Rhodes Travellers</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__URL__">
<meta property="og:type" content="website"><meta property="og:site_name" content="Rhodes Travellers">
<meta property="og:title" content="__TITLE__"><meta property="og:description" content="__DESC__">
<meta property="og:url" content="__URL__"><meta property="og:image" content="__IMAGE__">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon-64.png">
<style>
:root{color-scheme:light;--ink:#102f46;--sea:#12677a;--paper:#f4f7f5;--light:#fff;--line:#d6e2e1;--sun:#f3c784;font:16px/1.5 Inter,system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink)}a{color:var(--sea)}
button{font:inherit;color:inherit;cursor:pointer}button:focus-visible,a:focus-visible,select:focus-visible{outline:3px solid #c57921;outline-offset:3px}
.top{display:flex;align-items:center;justify-content:space-between;gap:.5rem 1rem;flex-wrap:wrap;background:#0d2f4c;color:#fff;padding:.55rem clamp(.8rem,3vw,3rem)}
.top a{color:#fff;text-decoration:none;font-weight:650;font-size:.9rem}.home{display:flex;align-items:center;gap:.5rem;font-size:1rem!important}.home img{border-radius:50%}
.top nav{display:flex;gap:.25rem .9rem;flex-wrap:wrap;margin-inline-start:auto}.top nav a{opacity:.88}.top nav a:hover{opacity:1;text-decoration:underline}
.title{display:flex;align-items:center;justify-content:space-between;gap:.6rem;max-width:1560px;margin:auto;padding:.8rem clamp(.8rem,3vw,3rem) .3rem}
h1,h2{font-family:Georgia,serif;font-weight:normal;line-height:1.15;margin:0;letter-spacing:-.03em}h1{font-size:clamp(1.35rem,2.6vw,2.1rem)}
.lang{font:inherit;font-size:.88rem;padding:.4rem .7rem;border:1px solid #ffffff55;border-radius:100px;background:#ffffff14;color:#fff;cursor:pointer}.lang option{color:var(--ink);background:#fff}
main{max-width:1560px;margin:auto;padding:clamp(.55rem,1.8vw,1.5rem)}
.viewer{background:#0c3045;overflow:hidden;border-radius:1.25rem;color:#fff;position:relative;box-shadow:0 22px 60px #173a4b20}
.scene{position:relative;height:clamp(410px,72svh,880px)}.scene iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#193b48}
.controls{display:flex;gap:.4rem;flex-wrap:wrap;align-items:center;padding:.65rem .85rem;background:#102f46}
.controls button{background:#173f56;border:1px solid #678696;border-radius:100px;min-height:44px;padding:.4rem .85rem}
.controls button:disabled{opacity:.45;cursor:default}.controls button:hover,.controls button[aria-expanded=true]{background:#2c5b72}
.controls .listen{background:var(--sun);color:#16364b;border-color:var(--sun);font-weight:680}.controls .listen:hover{background:#ffeabf}
.hint{margin-inline-end:auto;font-size:.8rem}
.map{position:absolute;bottom:.5rem;left:.5rem;width:min(265px,73vw);background:#fff;color:var(--ink);padding:.55rem;border-radius:.65rem;box-shadow:0 5px 18px #001a30aa}
.map p{margin:.15rem .2rem .4rem;font-weight:650}.map iframe{width:100%;height:150px;border:0;border-radius:.4rem;display:block}
.route{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.5rem;padding:0;margin:1rem 0;list-style:none}
.route button{width:100%;height:100%;text-align:start;border:1px solid var(--line);padding:.65rem .8rem;border-radius:1rem;background:linear-gradient(145deg,#fff,#f7fbfa);line-height:1.3;font-weight:650;box-shadow:0 4px 16px #193c4d0a}
.route button:hover{border-color:#7faab0}.route button[aria-current=step]{background:#e3f1ef;border-color:#287787;box-shadow:0 0 0 2px #28778720}
.route small{display:block;color:#5b7884;margin-bottom:.2rem;letter-spacing:.04em;text-transform:uppercase;font-size:.72rem}
.story{background:var(--light);border-radius:1rem;box-shadow:0 10px 35px #193c4d0d;padding:clamp(1rem,3vw,2rem)}
.story h2{font-size:clamp(1.5rem,3vw,2.1rem)}.story p{max-width:75ch;color:#314d5a}
.story nav{display:flex;flex-wrap:wrap;align-items:center;gap:.8rem;padding-top:.8rem;border-top:1px solid var(--line)}
.story nav button{min-height:44px;padding:.4rem .85rem;border-radius:100px;border:1px solid #cbdedb;background:#edf5f3;font-weight:600}.story nav button:disabled{opacity:.5;cursor:default}
.book,.more{margin:1.4rem 0 0}.book>p{margin:.1rem 0 .8rem;color:#4d6573}
.cards{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.7rem}
.cards a{display:flex;flex-direction:column;gap:.2rem;height:100%;padding:.9rem 1rem;border:1px solid var(--line);border-radius:1rem;background:var(--light);text-decoration:none;color:var(--ink)}
.cards a:hover{border-color:var(--sea);box-shadow:0 6px 20px #0c304518}.cards b{font-size:1.02rem}.cards small{color:#4d6573}
.cards i{font-style:normal;font-weight:700;font-size:.72rem;letter-spacing:.04em;text-transform:uppercase;color:var(--sea)}
.more ul{list-style:none;padding:0;margin:.6rem 0 0;display:flex;flex-wrap:wrap;gap:.5rem}
.more a{display:inline-block;padding:.5rem .95rem;border-radius:100px;border:1px solid var(--line);background:var(--light);text-decoration:none;font-weight:650;color:var(--ink)}.more a:hover{border-color:var(--sea)}
footer{font-size:.85rem;margin:1.5rem 0 .5rem;text-align:center;color:#617681}
[hidden]{display:none!important}.viewer:fullscreen{display:flex;flex-direction:column;border-radius:0}.viewer:fullscreen .scene{height:auto;flex:1}
@media(max-width:650px){.top nav{order:3;width:100%;justify-content:space-between;margin:0}main{padding:0 0 1rem}.title{padding-inline:.7rem}.viewer{border-radius:0 0 1rem 1rem}.scene{height:62svh;min-height:320px}
.controls{position:sticky;bottom:0;z-index:3;justify-content:space-between;padding:.6rem max(.6rem,env(safe-area-inset-left)) calc(.6rem + env(safe-area-inset-bottom))}.controls .listen{flex:1}.hint{display:none}
.route{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:minmax(140px,44%);overflow-x:auto;scroll-snap-type:x proximity;padding:.3rem .05rem;margin-inline:.7rem}.route li{scroll-snap-align:start}
.story,.book,.more{margin-inline:.7rem}}
</style>
</head>
<body>
<header class="top"><a class="home" href="/"><img src="/img/logo-160.webp" alt="" width="32" height="32">Rhodes Travellers</a>
<nav aria-label="Rhodes Travellers"><a id="n-old" href="/guides/rhodes-immersive-360/">Old Town 360°</a><a id="n-lindos" href="/guides/lindos-immersive-360/">Lindos 360°</a><a id="n-car" href="/car-rental/">Rent a car</a><a id="n-guides" href="/guides/">Guides</a></nav><select id="lang" class="lang" aria-label="Language"></select></header>
<div class="title"><h1 id="h1">__TITLE__</h1></div>
<main>
<section class="viewer" id="viewer" aria-label="Panorama viewer">
  <div class="scene"><iframe id="pano" title="Panorama" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    <aside class="map" id="map" hidden><p id="map-title"></p><iframe id="map-frame" title="Map"></iframe></aside></div>
  <div class="controls">
    <span class="hint" id="hint">Drag to look around</span>
    <button class="listen" id="listen" type="button">▶ Listen to Nikos</button>
    <button id="map-button" type="button" aria-controls="map" aria-expanded="false">Map</button>
    <button id="full" type="button">Fullscreen</button>
    <button id="prev-scene" type="button" aria-label="Previous stop">←</button>
    <button id="next-scene" type="button" aria-label="Next stop">→</button>
  </div>
</section>
<ol class="route" id="route" aria-label="Tour stops"></ol>
<article class="story">
  <h2 id="name" aria-live="polite"></h2>
  <p id="narration"></p>
  <p id="message" role="status" hidden></p>
  <p><small><span id="by">Panorama</span>: Google Maps · <a id="source" target="_blank" rel="noopener">Open in Google Maps</a></small></p>
  <nav aria-label="Move between stops"><button id="prev" type="button">← Previous</button><button id="next" type="button">Next stop →</button></nav>
</article>
<section class="book" aria-labelledby="book-h"><h2 id="book-h">Plan your visit</h2><p id="book-p"></p><ul class="cards" id="cards"></ul></section>
<section class="more" aria-labelledby="more-h"><h2 id="more-h">More 360° tours</h2><ul id="more"></ul></section>
<footer>Panoramas © their authors on Google Maps · <a href="/">rhodestravelers.com</a></footer>
</main>
<audio id="voice" preload="none"></audio>
<script id="tour-data" type="application/json">__DATA__</script>
<script id="tour-i18n" type="application/json">__I18N__</script>
<script>
(function(){
const byId=id=>document.getElementById(id), D=JSON.parse(byId('tour-data').textContent), I=JSON.parse(byId('tour-i18n').textContent);
const q=new URLSearchParams(location.search).get('lang'), L=I[q]?q:'en', T=I[L], U=T.ui, rtl=L==='he';
document.documentElement.lang=L; document.documentElement.dir=rtl?'rtl':'ltr';
const voice=byId('voice'), stops=D.stops.map((s,i)=>Object.assign({},s,T.stops[i]||I.en.stops[i]));
let current=0;
const set=(id,v)=>{const e=byId(id); if(e&&v!=null) e.textContent=v;};
set('h1',T.title); document.title=T.title+' | Rhodes Travellers';
set('hint',U.drag); set('listen',U.listen); set('map-button',U.map); set('full',U.full); set('prev',U.prev); set('next',U.next); set('by',U.by.replace(/[:：]\s*$/,'')); set('source',U.open);
byId('prev-scene').setAttribute('aria-label',U.prevStop); byId('next-scene').setAttribute('aria-label',U.nextStop);
if(rtl){byId('prev-scene').textContent='→'; byId('next-scene').textContent='←';}
set('n-old',U.oldTown); set('n-car',U.car); set('n-guides',U.guides); set('n-lindos',T.lindos||'Lindos 360°');
const lk=T.links||{}; byId('n-old').href='/guides/rhodes-immersive-360/?lang='+L; byId('n-lindos').href='/guides/lindos-immersive-360/?lang='+L;
if(lk.car) byId('n-car').href=lk.car; if(lk.guides) byId('n-guides').href=lk.guides;
const sel=byId('lang'); sel.setAttribute('aria-label',U.lang);
Object.keys(I).forEach(c=>{const o=document.createElement('option'); o.value=c; o.lang=c; o.textContent=I[c].name; if(c===L) o.selected=true; sel.appendChild(o);});
sel.onchange=()=>{const u=new URL(location.href); u.searchParams.set('lang',sel.value); location.href=u.toString();};
set('book-h',U.bookH); set('book-p',U.bookP); set('more-h',U.more);
T.cards.forEach(c=>{const li=document.createElement('li'), a=document.createElement('a'); a.href=c.url; if(c.ext){a.target='_blank'; a.rel='sponsored noopener';}
  const i=document.createElement('i'), b=document.createElement('b'), s=document.createElement('small'); i.textContent=c.k; b.textContent=c.t; s.textContent=c.d; a.append(i,b,s); li.append(a); byId('cards').append(li);});
D.more.forEach(m=>{const li=document.createElement('li'), a=document.createElement('a'); a.href='/guides/'+m.slug+'/?lang='+L; a.textContent=m.title[L]||m.title.en; li.append(a); byId('more').append(li);});
const markers=stops.map((stop,index)=>{const li=document.createElement('li'), b=document.createElement('button'), t=document.createElement('small');
  t.textContent=(index+1)+' · '+stop.tag; b.type='button'; b.append(t, stop.name); b.onclick=()=>select(index); li.append(b); byId('route').append(li); return b;});
function syncMap(){ if(byId('map').hidden) return; const s=stops[current]; set('map-title',s.name);
  const p=new URLSearchParams({bbox:[s.lon-.004,s.lat-.0025,s.lon+.004,s.lat+.0025].join(','),layer:'mapnik',marker:s.lat+','+s.lon}); byId('map-frame').src='https://www.openstreetmap.org/export/embed.html?'+p; }
function select(index){ const s=stops[index]; if(!s) return; voice.pause(); current=index;
  set('name',s.name); set('narration',s.story); byId('source').href='https://www.google.com/maps/@?api=1&map_action=pano&viewpoint='+s.lat+','+s.lon+'&heading='+s.heading;
  byId('pano').title=s.name+' · Google Maps'; byId('pano').src=s.embed;
  byId('prev').disabled=byId('prev-scene').disabled=index===0; byId('next').disabled=byId('next-scene').disabled=index===stops.length-1;
  markers.forEach((m,i)=>i===index?m.setAttribute('aria-current','step'):m.removeAttribute('aria-current'));
  const rt=byId('route'), mk=markers[index]; if(rt.scrollWidth>rt.clientWidth){ let x=mk.offsetLeft-(rt.clientWidth-mk.offsetWidth)/2; if(rtl) x-=rt.scrollWidth-rt.clientWidth; rt.scrollTo({left:x,behavior:'smooth'}); }
  if(s.audio) voice.src=s.audio; else voice.removeAttribute('src'); byId('message').hidden=true; syncMap(); }
const toViewer=()=>byId('viewer').scrollIntoView({block:'start'});
byId('next').onclick=()=>{select(current+1); toViewer();}; byId('prev').onclick=()=>{select(current-1); toViewer();};
byId('prev-scene').onclick=()=>select(current-1); byId('next-scene').onclick=()=>select(current+1);
byId('map-button').onclick=()=>{const m=byId('map'); m.hidden=!m.hidden; byId('map-button').setAttribute('aria-expanded',String(!m.hidden)); syncMap();};
const full=byId('full'); full.hidden=!document.fullscreenEnabled;
full.onclick=async()=>{try{ if(document.fullscreenElement) await document.exitFullscreen(); else await byId('viewer').requestFullscreen(); }catch{ full.hidden=true; }};
document.addEventListener('fullscreenchange',()=>{full.textContent=document.fullscreenElement?U.exitFull:U.full;});
const listen=byId('listen');
listen.onclick=async()=>{ if(!voice.paused){voice.pause(); return;} const at=current;
  try{ if(!voice.getAttribute('src')) throw new Error('none'); await voice.play(); }
  catch(e){ if(at!==current||e.name==='AbortError') return; set('message',U.noAudio); byId('message').hidden=false; } };
for(const ev of ['play','pause','ended','emptied']) voice.addEventListener(ev,()=>{listen.textContent=voice.paused||voice.ended?U.listen:U.pause;});
select(0);
})();
</script>
</body>
</html>
"""


def build_tours(rh_dir, gyg_url, car_langs, languages):
    """Write every tour page; returns the list of page URLs (for the sitemap)."""
    tours = load_tours()
    if not tours:
        return []
    with open(os.path.join(TOUR_DIR, "_ui.json"), encoding="utf-8") as fh:
        extra = json.load(fh)
    with open(os.path.join(ROOT_DIR, "templates", "lindos-tour-i18n.json"), encoding="utf-8") as fh:
        base_ui = {k: v["ui"] for k, v in json.load(fh).items()}
    names = {k: v for k, v in languages}
    more_all = [{"slug": s, "title": t} for s, t in OLDER_TOURS] + [{"slug": t["slug"], "title": t["title"]} for t in tours]
    urls = []
    for tour in tours:
        slug = tour["slug"]
        data = {"slug": slug, "stops": [{"embed": embed_url(s), "lat": s["lat"], "lon": s["lon"], "heading": s.get("heading", 0)} for s in tour["stops"]],
                "more": [m for m in more_all if m["slug"] != slug]}
        i18n = {}
        for code in LANG_ORDER:
            rows = tour["text"].get(code)
            if not rows or code not in base_ui:
                continue
            ui = dict(base_ui["en"]); ui.update(base_ui[code])
            ui.update({k: extra.get(code, extra["en"])[k] for k in ("bookH", "bookP", "more")})
            ex = extra.get(code, extra["en"])
            place = tour["place"].get(code, tour["place"]["en"])
            links = {}
            if code != "en" and code in car_langs:
                links["car"] = "/%s/car-rental/" % code
            if code != "en" and os.path.isfile(os.path.join(rh_dir, code, "guides", "index.html")):
                links["guides"] = "/%s/guides/" % code
            guide = "/guides/%s/" % tour["guide"]
            if code != "en" and os.path.isfile(os.path.join(rh_dir, code, "guides", tour["guide"], "index.html")):
                guide = "/%s/guides/%s/" % (code, tour["guide"])
            cards = [{"k": ex["tour"][0], "t": ex["tour"][1].replace("{place}", place), "d": ex["tour"][2], "url": gyg_url(tour["gyg"], slug, code), "ext": True},
                     {"k": ex["car"][0], "t": ex["car"][1], "d": ex["car"][2], "url": links.get("car", "/car-rental/"), "ext": False},
                     {"k": ex["guide"][0], "t": ex["guide"][1], "d": ex["guide"][2], "url": guide, "ext": False}]
            i18n[code] = {"name": names.get(code, code), "title": tour["title"].get(code, tour["title"]["en"]), "ui": ui, "links": links, "cards": cards,
                          "lindos": dict(OLDER_TOURS)["lindos-immersive-360"].get(code, "Lindos 360°"),
                          "stops": [{"name": n, "tag": g, "story": s, "audio": None} for n, g, s in rows]}
        page = (PAGE.replace("__TITLE__", esc(tour["title"]["en"])).replace("__DESC__", esc(tour["desc"]))
                .replace("__URL__", "%s/guides/%s/" % (SITE, slug)).replace("__IMAGE__", "%s/%s" % (SITE, tour["image"]))
                .replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
                .replace("__I18N__", json.dumps(i18n, ensure_ascii=False).replace("</", "<\\/")))
        folder = os.path.join(rh_dir, "guides", slug)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page)
        urls.append("guides/%s/" % slug)
    return urls


# --- home page: one section that gathers every 360° tour -------------------------------------
HOME_TXT = {
    "en": ("Rhodes in 360°", "Step into real 360° panoramas with Kapetan Nikos as your guide. Free, on any phone, in 15 languages.", "{n} stops", "Audio guide", "New"),
    "he": ("רודוס ב־360°", "נכנסים לפנורמות 360° אמיתיות, וקפטן ניקוס מדריך. בחינם, מכל טלפון, ב־15 שפות.", "{n} תחנות", "הדרכה קולית", "חדש"),
    "el": ("Η Ρόδος σε 360°", "Μπείτε σε αληθινά πανοράματα 360° με ξεναγό τον καπετάν Νίκο. Δωρεάν, από κάθε κινητό, σε 15 γλώσσες.", "{n} στάσεις", "Ηχητική ξενάγηση", "Νέο"),
    "fr": ("Rhodes à 360°", "Entrez dans de vrais panoramas à 360° avec le capitaine Nikos pour guide. Gratuit, sur tout téléphone, en 15 langues.", "{n} étapes", "Audioguide", "Nouveau"),
    "de": ("Rhodos in 360°", "Tauchen Sie in echte 360°-Panoramen ein, mit Kapitän Nikos als Guide. Kostenlos, auf jedem Handy, in 15 Sprachen.", "{n} Stationen", "Audioguide", "Neu"),
    "it": ("Rodi a 360°", "Entra in veri panorami a 360° con il capitano Nikos come guida. Gratis, da qualsiasi telefono, in 15 lingue.", "{n} tappe", "Audioguida", "Nuovo"),
    "es": ("Rodas en 360°", "Entra en auténticos panoramas de 360° con el capitán Nikos como guía. Gratis, desde cualquier móvil, en 15 idiomas.", "{n} paradas", "Audioguía", "Nuevo"),
    "nl": ("Rhodos in 360°", "Stap in echte 360°-panorama's met kapitein Nikos als gids. Gratis, op elke telefoon, in 15 talen.", "{n} stops", "Audiogids", "Nieuw"),
    "pl": ("Rodos w 360°", "Wejdź w prawdziwe panoramy 360° z kapitanem Nikosem jako przewodnikiem. Za darmo, na każdym telefonie, w 15 językach.", "Przystanki: {n}", "Audioprzewodnik", "Nowość"),
    "cs": ("Rhodos v 360°", "Vstupte do skutečných 360° panoramat s kapitánem Nikosem jako průvodcem. Zdarma, na každém telefonu, v 15 jazycích.", "Zastávky: {n}", "Audioprůvodce", "Nové"),
    "hu": ("Rodosz 360°-ban", "Lépj be valódi 360°-os panorámákba, Nikosz kapitánnyal mint idegenvezetővel. Ingyen, bármilyen telefonon, 15 nyelven.", "{n} megálló", "Hangos idegenvezetés", "Új"),
    "sv": ("Rhodos i 360°", "Kliv in i riktiga 360°-panoramor med kapten Nikos som guide. Gratis, i alla mobiler, på 15 språk.", "{n} stopp", "Ljudguide", "Nytt"),
    "da": ("Rhodos i 360°", "Træd ind i ægte 360°-panoramaer med kaptajn Nikos som guide. Gratis, på enhver mobil, på 15 sprog.", "{n} stop", "Lydguide", "Nyt"),
    "no": ("Rhodos i 360°", "Gå inn i ekte 360°-panoramaer med kaptein Nikos som guide. Gratis, på alle mobiler, på 15 språk.", "{n} stopp", "Lydguide", "Nytt"),
    "fi": ("Rodos 360°-kuvina", "Astu aitoihin 360°-panoraamoihin kapteeni Nikoksen opastuksella. Ilmaiseksi, millä tahansa puhelimella, 15 kielellä.", "{n} pysähdystä", "Ääniopas", "Uusi"),
}
OLDER_STOPS = {"rhodes-immersive-360": 13, "lindos-immersive-360": 7}
HOME_THEME = {   # a colour per tour, so the tiles read apart without photos
    "rhodes-immersive-360": ("#7E5A26", "#C9974F"), "lindos-immersive-360": ("#0B4F80", "#3F9AD6"),
    "butterfly-valley-360": ("#2C5A35", "#6E9F4A"), "seven-springs-360": ("#0D5C58", "#2E9E93"),
    "filerimos-360": ("#4F4470", "#8C78B5"), "rhodes-villages-360": ("#8A3A26", "#D0774F"),
    "monolithos-360": ("#5B2A4E", "#E0864A"),
}
HOME_CSS = """
.t360-head{display:flex;gap:14px;align-items:center}
.t360-head img{width:56px;height:56px;border-radius:50%;border:2px solid var(--stone-tint);flex:none}
.t360{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.t360 a:first-child{grid-column:span 2}
@media (max-width:1000px){.t360{grid-template-columns:repeat(2,minmax(0,1fr))}}
.t360 a{position:relative;display:grid;align-content:end;gap:6px;min-height:168px;padding:18px 18px 16px;border-radius:18px;color:#fff;text-decoration:none;overflow:hidden;background:linear-gradient(135deg,var(--c1),var(--c2));box-shadow:0 1px 2px rgba(0,0,0,.08)}
.t360 a::before{content:"360°";position:absolute;inset-inline-end:-6px;top:-18px;font:700 84px/1 Georgia,serif;letter-spacing:-.04em;color:rgba(255,255,255,.13);pointer-events:none}
.t360 a svg{position:absolute;top:16px;inset-inline-start:18px;width:34px;height:34px;opacity:.95}
.t360 a b{font-size:21px;line-height:1.2}
.t360 a small{font-size:14px;opacity:.92}
.t360 a .t360-new{position:absolute;top:18px;inset-inline-end:16px;background:#fff;color:var(--ink);font-size:11px;font-weight:700;border-radius:999px;padding:2px 9px}
.t360 a:hover,.t360 a:focus-visible{transform:translateY(-2px);box-shadow:0 8px 22px rgba(0,0,0,.18)}
.t360 a{transition:transform .15s,box-shadow .15s}
@media (max-width:760px){.t360 a:first-child{grid-column:auto}.t360{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:72%;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}.t360 a{scroll-snap-align:start;min-height:150px}}
@media (prefers-reduced-motion:reduce){.t360 a{transition:none}.t360 a:hover{transform:none}}
"""
RING = ('<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2"><ellipse cx="17" cy="17" rx="15" ry="6.5"/>'
        '<path d="M17 4v8M14 9l3 3 3-3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="17" cy="17" r="2.2" fill="#fff" stroke="none"/></svg>')


def home_section(lang, root):
    """The 'Rhodes in 360°' section for the home page in one language (root is '' or '../')."""
    h2, sub, stops_t, audio, new = HOME_TXT.get(lang, HOME_TXT["en"])
    tiles = [(s, t, OLDER_STOPS[s], False) for s, t in OLDER_TOURS] + [(t["slug"], t["title"], len(t["stops"]), True) for t in load_tours()]
    cards = []
    for slug, title, n, is_new in tiles:
        c1, c2 = HOME_THEME.get(slug, ("#0B2A4A", "#1B6C9E"))
        cards.append('<a href="%sguides/%s/?lang=%s" style="--c1:%s;--c2:%s">%s%s<b>%s</b><small>%s · %s</small></a>'
                     % (root, slug, lang, c1, c2, RING, '<span class="t360-new">%s</span>' % esc(new) if is_new else "",
                        esc(title.get(lang, title["en"])), esc(stops_t.replace("{n}", str(n))), esc(audio)))
    return ('  <section class="section wrap" id="tours-360">\n    <div class="section-head"><div class="t360-head"><img src="%simg/nikos-face.webp" alt="" width="56" height="56" loading="lazy">'
            '<div><h2>%s</h2><p>%s</p></div></div></div>\n    <div class="t360">%s</div>\n  </section>\n<style>%s</style>\n'
            % (root, esc(h2), esc(sub), "".join(cards), HOME_CSS))
