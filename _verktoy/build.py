"""Bygger index.html og meny.html for Sushi2 (forken-style) fra _verktoy/meny.json.
Kjør fra prosjektmappen:  python -I _verktoy/build.py"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MENY = json.load(open(ROOT / '_verktoy/meny.json', encoding='utf-8'))
e = html.escape

ORDER = 'https://order.ninito.no/en/group/sushi2/bergen'
BOOK = 'https://booking.gastroplanner.no/sushi2/t'
MAPS = 'https://maps.app.goo.gl/b6N7S3zr8RM7bj786'
WOLT = 'https://wolt.com/nb/nor/bergen/restaurant/sushi2'  # verifisert: Eikeveien 2
FOODORA = 'https://www.foodora.no/restaurant/hjq0/sushi2'  # verifisert: Eikeveien 2 (Googles «Bestill»-lenke)
GMAPS = 'https://www.google.com/maps?cid=9077382725470069736&hl=no'  # verifisert: Sushi 2, Eikeveien 2
RATING, N_REV = '4,6', 142  # Google, hentet 17.12.2026
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
STAR = '<svg viewBox="0 0 20 20"><path d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L10 14.8l-5.2 2.8 1-5.8L1.5 7.7l5.9-.8z" fill="currentColor"/></svg>'

def partners(prefix='Også på'):
    return (f'<p class="partners">{prefix} <a href="{WOLT}" target="_blank" rel="noopener">Wolt</a>'
            f' og <a href="{FOODORA}" target="_blank" rel="noopener">foodora</a></p>')

def stars(n=5):
    return '<span class="stars" aria-hidden="true">' + STAR * n + '</span>'

ANMELDELSER = [
    ('Even B.', 'Bergens BESTE sushi? Uten tvil en opplevelse alle burde få med seg.'),
    ('G.', 'Fantastisk service og nydelig sushi! […] Sushi2 anbefales på det varmeste!'),
    ('Martin K.', 'Svært høyt nivå! Ikke billig men verdt det.'),
]

FAQ = [
    ('Leverer dere mat?', f'Ja. Bestill i nettbutikken vår for levering eller henting – der er levering gratis ved kjøp over 300 kr. Du finner oss også på <a href="{WOLT}" target="_blank" rel="noopener">Wolt</a> og <a href="{FOODORA}" target="_blank" rel="noopener">foodora</a>.'),
    ('Når har dere åpent?', 'Vi har åpent alle dager fra 15:00 til 21:00.'),
    ('Kan jeg reservere bord?', f'Ja, du kan reservere bord på nett. <a href="{BOOK}" target="_blank" rel="noopener">Reserver bord her</a>.'),
    ('Hva med allergier?', 'Allergenene står ved hver rett i <a href="meny.html">menyen</a>, og rettene kan tilpasses etter behov. Si ifra når du bestiller.'),
    ('Har dere vegetarretter?', 'Ja. Menyen har en egen vegetar-kategori, i tillegg til blant annet vegetar poke bowl og veg temaki.'),
    ('Hvor ligger dere?', f'I Eikeveien 2 på Wergeland, 45 sekunder fra Wergeland-stoppet med buss og Bybanen. <a href="{MAPS}" target="_blank" rel="noopener">Åpne i Google Maps</a>.'),
]
IG = 'https://www.instagram.com/sushi2.no/'
FB = 'https://www.facebook.com/sushi2.no'
KATEGORIER = ['Deals', 'Deluxe maki', 'Classic Makis', 'Tempura', 'Hoso maki', 'Futo maki', 'Vegetar',
              'Temaki', 'Poke bowls', 'Sushi-kombo', 'Nigiri', 'Sashimi', 'Småretter', 'Sauser', 'Tilbehør', 'Drikke']

def slug(s):
    return (s.lower().replace('æ', 'ae').replace('ø', 'o').replace('å', 'a').replace(' ', '-'))

def kr(p):
    return f'{p} kr'

ICON = {
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>',
 'bag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
 'ig': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 'fb': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v7h4v-7h3l1-4h-4V8z"/></svg>',
}

def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="no">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="images/foto-img_3398.webp">
<meta property="og:locale" content="nb_NO">
<link rel="icon" href="images/favicon.png">
<link rel="apple-touch-icon" href="images/webclip.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400&display=swap" rel="stylesheet">
<link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
'''

def header(active):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == active else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    links = [('index.html#om-oss', 'Om oss', 'om'), ('meny.html', 'Meny', 'meny'),
             ('index.html#galleri', 'Galleri', 'galleri'), ('index.html#besok', 'Besøk oss', 'besok')]
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Sushi2 – til forsiden"><img src="images/logo-dark.svg" alt="Sushi2" width="182" height="42"></a>
    <nav class="main-nav" aria-label="Hovedmeny">{''.join(nav(*l) for l in links)}</nav>
    <a class="btn header-cta" href="{ORDER}" target="_blank" rel="noopener">Bestill</a>
    <button class="burger" aria-label="Åpne meny" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="drawer" role="dialog" aria-label="Meny">
  <div class="drawer-top">
    <a class="logo" href="index.html"><img src="images/logo-dark.svg" alt="Sushi2" width="182" height="42"></a>
    <button class="drawer-close" aria-label="Lukk meny">&times;</button>
  </div>
  <nav>{''.join(nav(*l) for l in links)}</nav>
  <div class="actions">
    <a class="btn" href="{ORDER}" target="_blank" rel="noopener">Bestill på nett</a>
    <a class="btn btn--outline" href="{BOOK}" target="_blank" rel="noopener">Reserver bord</a>
  </div>
  <p class="drawer-meta">Alle dager 15:00 – 21:00<br>Eikeveien 2, 5063 Bergen<br><a href="tel:55295555">55 29 55 55</a></p>
  {partners('Bestill også via')}
</div>
'''

def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <a class="logo" href="index.html"><img src="images/logo-dark.svg" alt="Sushi2" width="182" height="42"></a>
    <p class="tag">Moderne sushi-restaurant på Wergeland i Bergen.</p>
    <nav class="foot-nav" aria-label="Bunnmeny">
      <a href="meny.html">Meny</a><a href="index.html#om-oss">Om oss</a><a href="index.html#galleri">Galleri</a>
      <a href="index.html#besok">Besøk oss</a><a href="{ORDER}" target="_blank" rel="noopener">Bestill</a>
      <a href="{BOOK}" target="_blank" rel="noopener">Reserver bord</a>
    </nav>
    <div class="socials">
      <a href="{IG}" target="_blank" rel="noopener" aria-label="Sushi2 på Instagram">{ICON['ig']}</a>
      <a href="{FB}" target="_blank" rel="noopener" aria-label="Sushi2 på Facebook">{ICON['fb']}</a>
    </div>
    <p class="foot-contact"><a href="{MAPS}" target="_blank" rel="noopener">Eikeveien 2, 5063 Bergen</a><span class="dot">•</span><a href="tel:55295555">55 29 55 55</a><span class="dot">•</span><a href="mailto:post@sushi2.no">post@sushi2.no</a></p>
    {partners('Bestill også via')}
    <p class="fine">© Sushi2<span class="dot">•</span>Nettside levert av <a href="https://etdconsulting.no/" target="_blank" rel="noopener">ETD Consulting</a></p>
  </div>
</footer>
<script src="main.js" defer></script>
</body>
</html>
'''

def label(n, text):
    return f'<div class="label"><span>{n:02d}</span><i></i><span>{e(text)}</span></div>'

def img(src, alt, w=None, h=None, lazy=True):
    wh = f' width="{w}" height="{h}"' if w else ''
    return f'<img src="{src}" alt="{e(alt)}"{wh}{" loading=\"lazy\"" if lazy else ""} decoding="async">'

JSONLD = {
  "@context": "https://schema.org", "@type": "Restaurant", "name": "Sushi2",
  "image": "images/foto-img_3398.webp", "servesCuisine": "Sushi",
  "telephone": "+47 55 29 55 55", "email": "post@sushi2.no",
  "address": {"@type": "PostalAddress", "streetAddress": "Eikeveien 2", "postalCode": "5063",
              "addressLocality": "Bergen", "addressCountry": "NO"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
     "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
     "opens": "15:00", "closes": "21:00"}],
  "acceptsReservations": BOOK, "hasMenu": "meny.html", "sameAs": [IG, FB],
}

# ---------- Forside ----------
def build_index():
    by = {d['slug']: d for d in MENY}
    duck = by['crazy-duck']
    utvalgt_slugs = ['sushi2-dynamite', 'samurai', 'rainbow', 'hot-phily-flambe', 'omg-oh-my-god',
                     'spicy-salmon', 'salmon-poke', 'nigiri-mix', 'tropical-crunch', 'kylling-karage']
    utvalgt = [by[s] for s in utvalgt_slugs if s in by and by[s]['bilde']]
    if len(utvalgt) < 8:
        utvalgt += [d for d in MENY if d['bilde'] and d not in utvalgt and d['Type'] != 'Drikke'][:8 - len(utvalgt)]
    n_kat = len({d['Type'] for d in MENY})
    rev_cards = ''.join(f'''
      <figure class="rev reveal">
        <span class="q" aria-hidden="true">“</span>{stars()}
        <blockquote>«{e(t)}»</blockquote>
        <i></i><figcaption>{e(n)}<span>Google-anmeldelse</span></figcaption>
      </figure>''' for n, t in ANMELDELSER)
    faq_html = ''.join(f'''
      <details><summary>{e(q)}<span class="pm" aria-hidden="true"></span></summary><p>{a}</p></details>''' for q, a in FAQ)
    rail = ''.join(f'''
      <a class="dish" href="meny.html#{slug(d['Type'])}">
        <div class="ph">{img(d['bilde'], d['name'], d['w'], d['h'])}</div>
        <div class="row"><h3>{e(d['name'])}</h3><span class="price">{kr(d['Pris'])}</span></div>
        <div class="cat">{e(d['Type'])}{' · ' + d['Antall biter'] + ' biter' if d.get('Antall biter') else ''}</div>
      </a>''' for d in utvalgt)

    out = head('Sushi2 – Moderne sushi-restaurant på Wergeland, Bergen',
               'Sushi2 er en moderne sushi-restaurant på Wergeland i Bergen. Spis hos oss, hent selv eller bestill på nett – åpent alle dager 15:00–21:00.',
               f'<script type="application/ld+json">{json.dumps(JSONLD, ensure_ascii=False)}</script>\n')
    out += header('')
    out += f'''<main>
<section class="hero">
  <div class="wrap">
    <div class="hero-text">
      <p class="hero-kicker"><b></b>Wergeland, Bergen</p>
      <h1>Moderne sushi&#8209;restaurant på Wergeland</h1>
      <p class="lead">Ferske råvarer og lidenskapelig håndverk – med både nye og tradisjonelle smaker. Spis hos oss, hent selv eller få maten levert.</p>
      <div class="actions hero-actions">
        <a class="btn btn--lg" href="{ORDER}" target="_blank" rel="noopener">Bestill på nett {ARROW}</a>
        <a class="btn btn--lg btn--ghost" href="{BOOK}" target="_blank" rel="noopener">Reserver bord</a>
      </div>
      <a class="hero-rating" href="{GMAPS}" target="_blank" rel="noopener">{stars()}<span><b>{RATING} av 5</b> på Google · {N_REV} anmeldelser</span></a>
      {partners('Bestill også via')}
      <dl class="hero-meta">
        <div><dt>Åpningstid</dt><dd>Alle dager, 15:00 – 21:00</dd></div>
        <div><dt>Levering</dt><dd>Gratis ved kjøp over 300 kr i nettbutikken</dd></div>
      </dl>
    </div>
    <div class="hero-img">{img('images/foto-img_3398.webp', 'Laksetoppet sushirull med vårløk og chilimayo', 1440, 1440, lazy=False)}</div>
  </div>
</section>

<div class="trust" aria-label="Fordeler">
  <div class="wrap">
    <p><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span><b>Gratis levering</b>Ved kjøp over 300 kr i nettbutikken</span></p>
    <p><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span><b>Åpent alle dager</b>15:00 – 21:00</span></p>
    <p><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span><b>45 sek. fra Bybanen</b>Wergeland-stoppet, buss og bybane</span></p>
  </div>
</div>

<section class="band-white" aria-label="Slik nyter du Sushi2">
  <div class="wrap">
    <div class="offers">
      <article class="offer reveal">
        <div class="num">01</div>
        <div class="ph"><video src="images/levering.mp4" muted loop playsinline autoplay preload="metadata" aria-hidden="true"></video></div>
        <h3>Bestill på nett</h3>
        <p>Hent selv eller få maten levert – gratis levering ved kjøp over 300 kr i nettbutikken. Også på <a class="inline" href="{WOLT}" target="_blank" rel="noopener">Wolt</a> og <a class="inline" href="{FOODORA}" target="_blank" rel="noopener">foodora</a>.</p>
        <a class="tlink" href="{ORDER}" target="_blank" rel="noopener">Til nettbutikken</a>
      </article>
      <article class="offer reveal">
        <div class="num">02</div>
        <div class="ph">{img('images/foto-img_e0193.webp', 'Gjest spiser sushi i restauranten', 1440, 1800)}</div>
        <h3>Spis hos oss</h3>
        <p>Nyt maten i restauranten vår, 45 sekunder fra Wergeland-stoppet.</p>
        <a class="tlink" href="{BOOK}" target="_blank" rel="noopener">Reserver bord</a>
      </article>
      <article class="offer reveal">
        <div class="num">03</div>
        <div class="ph">{img('images/foto-img_3019_min.webp', 'Flambert sushi', 960, 960)}</div>
        <h3>Utforsk menyen</h3>
        <p>Maki, nigiri, sashimi, poke bowls, småretter og mye mer.</p>
        <a class="tlink" href="meny.html">Se menyen</a>
      </article>
    </div>
  </div>
</section>

<section class="story" id="om-oss">
  <div class="wrap">
    <div class="reveal">
      {label(2, 'Om oss')}
      <h2>5 gode grunner til å besøke Sushi2</h2>
      <ol class="reasons">
        <li><span class="n">01</span><div><strong>Stor lidenskap</strong><span>Ferske råvarer og lidenskapelig håndverk</span></div></li>
        <li><span class="n">02</span><div><strong>Nyskapende meny</strong><span>Både nye og tradisjonelle smaker</span></div></li>
        <li><span class="n">03</span><div><strong>Gratis levering</strong><span>Ved kjøp over 300 kr i nettbutikken</span></div></li>
        <li><span class="n">04</span><div><strong>Dine-in restaurant</strong><span>Nyt maten hos oss</span></div></li>
        <li><span class="n">05</span><div><strong>Buss og Bybanen</strong><span>45 sek. fra Wergeland-stoppet</span></div></li>
      </ol>
      <div class="actions">
        <a class="btn btn--accent" href="meny.html">Se menyen</a>
        <a class="tlink" href="#besok">Finn frem</a>
      </div>
    </div>
    <div class="collage reveal">
      <div class="big">{img('images/foto-img_2998.webp', 'Kokk skjærer en sushirull hos Sushi2', 1440, 1800)}</div>
      <div class="sm sm1">{img('images/foto-img_5550.webp', 'Sushi med laks og tunfisk', 540, 540)}</div>
      <div class="sm sm2">{img('images/foto-img_5551.webp', 'Tempura-sushi', 540, 540)}</div>
    </div>
  </div>
</section>

<section class="band-white" id="meny">
  <div class="wrap">
    <div class="menu-head head-block reveal">
      <div>
        {label(3, 'Meny')}
        <h2>Utvalgt fra menyen</h2>
        <p class="lead" style="margin-top:20px">Et utvalg av favorittene våre. Hele menyen har {len(MENY)} retter og drikker.</p>
      </div>
      <div class="stats">
        <div class="stat"><b>{len(MENY)}</b><span>Retter og drikker<br>på menyen</span></div>
        <div class="stat"><b>{n_kat}</b><span>Kategorier – fra maki<br>til poke bowls</span></div>
      </div>
    </div>
    <div class="rail" tabindex="0" aria-label="Utvalgte retter">{rail}
    </div>
    <div class="rail-foot">
      <div class="rail-nav">
        <div class="rail-dots" role="group" aria-label="Velg retter"></div>
        <div class="rail-arrows">
          <button class="rail-btn rail-prev" type="button" aria-label="Forrige retter">{ARROW}</button>
          <button class="rail-btn rail-next" type="button" aria-label="Neste retter">{ARROW}</button>
        </div>
      </div>
      <a class="btn" href="meny.html">Se hele menyen</a>
    </div>
  </div>
</section>

<section class="feature">
  <div class="wrap">
    <div class="ph reveal">{img('images/foto-crazy-duck.webp', 'Crazy Duck – fritert sushi med and', 1440, 1799)}</div>
    <div class="reveal">
      {label(4, 'Fremhevet')}
      <h3>{e(duck['name'])}</h3>
      <p class="meta">{e(duck['Type'])} · {duck['Antall biter']} biter · {kr(duck['Pris'])}</p>
      <p>{e(duck['desc'])}</p>
      <div class="actions">
        <a class="btn btn--accent" href="{ORDER}" target="_blank" rel="noopener">Bestill</a>
        <a class="tlink" href="meny.html#futo-maki">Flere futo maki</a>
      </div>
    </div>
  </div>
</section>

<section class="band-white" id="anmeldelser">
  <div class="wrap">
    <div class="rev-head head-block reveal">
      <div>
        {label(5, 'Anmeldelser')}
        <h2>Hva gjestene sier</h2>
        <a class="rev-score" href="{GMAPS}" target="_blank" rel="noopener"><b>{RATING}</b>{stars()}<span>{N_REV} anmeldelser på Google</span></a>
      </div>
      <a class="btn btn--outline" href="{GMAPS}" target="_blank" rel="noopener">Se alle på Google</a>
    </div>
    <div class="reviews">{rev_cards}
    </div>
  </div>
</section>

<section id="galleri">
  <div class="wrap">
    <div class="head-block reveal">
      {label(6, 'Galleri')}
      <h2>Fra kjøkkenet på Wergeland</h2>
    </div>
    <div class="gallery reveal">
      <figure class="g1">{img('images/foto-img_3032_min.webp', 'Sushirull på sort skiferfat', 1440, 960)}</figure>
      <figure>{img('images/foto-img_3897_min.webp', 'Vegetar-maki med avokado og mango', 480, 480)}</figure>
      <figure>{img('images/rett-kylling-gyoza.webp', 'Kylling gyoza', 1000, 1000)}</figure>
      <figure>{img('images/rett-aka.webp', 'Aka – nigiri og maki', 1000, 800)}</figure>
      <figure>{img('images/rett-chili-cheese-nuggets.webp', 'Chili cheese nuggets', 1000, 1000)}</figure>
      <figure>{img('images/foto-img_3777_min.webp', 'Rad med flambert sushi', 1440, 960)}</figure>
      <figure>{img('images/rett-bergens-favoritter.webp', 'Bergens favoritter – sushikombo', 1000, 667)}</figure>
      <figure>{img('images/rett-tempura-box.webp', 'Tempura box', 1000, 801)}</figure>
      <figure>{img('images/rett-tropical-crunch.webp', 'Tropical Crunch', 1000, 667)}</figure>
    </div>
  </div>
</section>

<section class="band-white" id="faq">
  <div class="wrap faq-wrap">
    <div class="head-block center reveal">
      {label(7, 'Spørsmål og svar')}
      <h2>Lurer du på noe?</h2>
    </div>
    <div class="faq reveal">{faq_html}
    </div>
  </div>
</section>

<section id="besok">
  <div class="wrap">
    <div class="head-block center reveal">
      {label(8, 'Besøk oss')}
      <h2>Planlegg besøket</h2>
    </div>
    <div class="visit-table reveal">
      <div class="visit-row"><h3>{ICON['pin']}Adresse</h3><div class="data">Eikeveien 2<br>5063 Bergen<p class="note">45 sek. fra Wergeland-stoppet – buss og Bybanen · <a href="{MAPS}" target="_blank" rel="noopener">Google Maps</a></p></div></div>
      <div class="visit-row"><h3>{ICON['clock']}Åpningstid</h3><div class="data">Alle dager, 15:00 – 21:00</div></div>
      <div class="visit-row"><h3>{ICON['phone']}Kontakt</h3><div class="data"><a href="tel:55295555">55 29 55 55</a><br><a href="mailto:post@sushi2.no">post@sushi2.no</a></div></div>
      <div class="visit-row"><h3>{ICON['bag']}Bestilling</h3><div class="data">Bestill takeaway eller levering i <a href="{ORDER}" target="_blank" rel="noopener">nettbutikken</a>, eller via <a href="{WOLT}" target="_blank" rel="noopener">Wolt</a> og <a href="{FOODORA}" target="_blank" rel="noopener">foodora</a>. Bord reserverer du <a href="{BOOK}" target="_blank" rel="noopener">på nett</a>.<p class="note">Gratis levering ved kjøp over 300 kr i Sushi2-nettbutikken.</p></div></div>
    </div>
    <div class="actions visit-cta">
      <a class="btn" href="{ORDER}" target="_blank" rel="noopener">Bestill på nett</a>
      <a class="tlink" href="{BOOK}" target="_blank" rel="noopener">Reserver bord</a>
    </div>
  </div>
</section>
</main>
'''
    out += footer()
    (ROOT / 'index.html').write_text(out, encoding='utf-8')

# ---------- Menyside ----------
DATERTE_BILDER = {'sake-chamer-deal', 'tempura-deal'}  # bildene har påtrykt «13.–16. oktober»

def build_meny():
    groups = {k: [d for d in MENY if d['Type'] == k] for k in KATEGORIER}
    extra = [k for k in {d['Type'] for d in MENY} if k not in KATEGORIER]
    for k in extra:
        groups[k] = [d for d in MENY if d['Type'] == k]
    groups = {k: v for k, v in groups.items() if v}

    def item(d):
        if d['slug'] in DATERTE_BILDER:
            d = {**d, 'bilde': None}
        ph = f'<div class="ph">{img(d["bilde"], d["name"], d["w"], d["h"])}</div>' if d['bilde'] else ''
        pcs = f'<div class="pcs">{d["Antall biter"]} biter</div>' if d.get('Antall biter') and d['Antall biter'] not in ('0', '') else ''
        txt = d['desc'] or d['long']
        al = f'<p class="allerg"><b>Allergener:</b> {e(", ".join(d["allergener"]))}</p>' if d['allergener'] else ''
        return f'''<article class="mitem{'' if d['bilde'] else ' noimg'}">{ph}<div>
          <div class="row"><h3>{e(d['name'])}</h3><span class="price">{kr(d['Pris'])}</span></div>{pcs}
          {f'<p>{e(txt)}</p>' if txt else ''}{al}</div></article>'''

    nav = ''.join(f'<a href="#{slug(k)}">{e(k)}</a>' for k in groups)
    secs = ''
    for i, (k, items) in enumerate(groups.items(), start=2):
        secs += f'''<section class="menu-cat" id="{slug(k)}">
  <div class="wrap">
    <div class="head-block">{label(i, f"{len(items)} {'rett' if len(items)==1 else 'retter'}" if k!='Drikke' else f'{len(items)} drikker')}<h2>{e(k)}</h2></div>
    <div class="menu-grid">{''.join(item(d) for d in items)}</div>
  </div>
</section>
'''
    out = head('Meny – Sushi2, Wergeland Bergen',
               f'Hele menyen til Sushi2: {len(MENY)} retter og drikker – maki, nigiri, sashimi, poke bowls, småretter og mer. Bestill på nett eller spis hos oss.')
    out += header('meny')
    out += f'''<main>
<section class="page-hero">
  <div class="wrap">
    {label(1, 'Meny')}
    <h1>Utforsk menyen</h1>
    <p class="lead">Alle retter kan bestilles i nettbutikken for henting eller levering. Allergener kan tilpasses etter behov – si ifra når du bestiller.</p>
    {partners('Du finner oss også på')}
    <div class="actions" style="margin-top:36px">
      <a class="btn" href="{ORDER}" target="_blank" rel="noopener">Bestill på nett</a>
      <a class="tlink" href="{BOOK}" target="_blank" rel="noopener">Reserver bord</a>
    </div>
  </div>
</section>
<div class="page-band">{img('images/foto-img_3777_min.webp', 'Rad med flambert sushi hos Sushi2', 1440, 960, lazy=False)}</div>
<nav class="cat-nav" aria-label="Kategorier"><div class="wrap">{nav}</div></nav>
{secs}<p class="menu-note wrap">Alle priser i norske kroner. Gratis levering ved kjøp over 300 kr i Sushi2-nettbutikken.</p>
</main>
'''
    out += footer()
    (ROOT / 'meny.html').write_text(out, encoding='utf-8')

build_index()
build_meny()
print('Bygget index.html og meny.html')
