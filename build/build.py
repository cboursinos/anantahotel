"""Generate the static multilingual site into ../site.  Run: python3 build/build.py"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from i18n import S, NAMES  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://anantahotel.gr"
WHATSAPP, EMAIL = "306973391643", "lefkadabnb@gmail.com"
PATHS = {"home": "", "retreat": "retreat-lefkada/", "accommodation": "accommodation/", "nydri": "nydri/", "host": "host-a-retreat/"}
LANGS = list(S)
def _preload(files):
    return "\n".join(f'<link rel="preload" href="/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in files)
# Greek pages use a different font pair (see style.css), so preload that pair instead
PRELOAD = {l: _preload(("noto-serif-display-greek", "noto-serif-display") if l == "el" else ("cormorant", "jost")) for l in S}
CSS = (OUT / "style.css").read_text(encoding="utf-8").strip()

# every language must define exactly the same keys
for code in LANGS:
    missing, extra = set(S["en"]) - set(S[code]), set(S[code]) - set(S["en"])
    assert not missing and not extra, (code, missing, extra)


def url(lang, page):
    return ("" if lang == "en" else f"/{lang}") + "/" + PATHS[page]


def head(lang, page, title, desc, ogtitle, ld):
    alts = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{url(l, page)}">' for l in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{DOMAIN}{url("en", page)}">'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{url(lang, page)}">
{alts}
<meta name="theme-color" content="#f4ede3">
<meta property="og:type" content="website">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/img/og.jpg">
<meta property="og:url" content="{DOMAIN}{url(lang, page)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{PRELOAD[lang]}
<style>{CSS}</style>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}dataLayer.push({{"gtm.start":Date.now(),event:"gtm.js"}});gtag("js",new Date());</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-NLP7XT79"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
"""


def nav(lang, page, himg, hw, hh, halt, eyebrow, h1, short, extra=""):
    t = S[lang]
    cur = lambda k: ' aria-current="page"' if page == k else ""
    langs = "".join(
        f'<a href="{url(l, page)}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""}>{NAMES[l]}</a>'
        for l in LANGS
    )
    mw = 750 if himg == "hero" else 800
    mid = f"/img/hero-s.webp 1300w, " if himg == "hero" else ""
    return f"""<header class="hero{' short' if short else ''}{' zoom' if page == 'home' else ''}">
  <img src="/img/{himg}.webp" srcset="/img/{himg}-m.webp {mw}w, {mid}/img/{himg}.webp {hw}w" sizes="100vw" width="{hw}" height="{hh}" alt="{halt}" fetchpriority="high">
  <nav class="nav"><div class="wrap">
    <a href="{url(lang, 'home')}" aria-label="Ananta Boutique Retreat Hotel"><img src="/img/logo-light.svg" width="920" height="116" alt="{t['alt_logo']}"></a>
    <div class="right">
      <div class="links"><a href="{url(lang, 'retreat')}"{cur('retreat')}>{t['nav_retreat']}</a><a href="{url(lang, 'accommodation')}"{cur('accommodation')}>{t['nav_acc']}</a><a href="{url(lang, 'nydri')}"{cur('nydri')}>{t['nav_nydri']}</a><a href="{url(lang, 'host')}"{cur('host')}>{t['nav_host']}</a><a href="{url(lang, 'home')}#contact">{t['nav_enquire']}</a></div>
      <details class="lang"><summary aria-label="{t['aria_lang']}">{lang.upper()}</summary><div>{langs}</div></details>
      <details class="lang menu"><summary aria-label="{t['aria_pages']}"><svg width="20" height="14" viewBox="0 0 20 14" aria-hidden="true"><path d="M0 1h20M0 7h20M0 13h20" stroke="currentColor" stroke-width="1.5"/></svg></summary><div><a href="{url(lang, 'home')}">{t['foot_home']}</a><a href="{url(lang, 'retreat')}"{cur('retreat')}>{t['nav_retreat']}</a><a href="{url(lang, 'accommodation')}"{cur('accommodation')}>{t['nav_acc']}</a><a href="{url(lang, 'nydri')}"{cur('nydri')}>{t['nav_nydri']}</a><a href="{url(lang, 'host')}"{cur('host')}>{t['nav_host']}</a></div></details>
    </div>
  </div></nav>
  <div class="wrap hero-copy" id="top">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>{extra}
  </div>
</header>
<main>
"""


def foot(lang):
    t = S[lang]
    return f"""</main>
<footer>
  <nav aria-label="{t['aria_pages']}"><a href="{url(lang, 'home')}">{t['foot_home']}</a><a href="{url(lang, 'retreat')}">{t['foot_retreat']}</a><a href="{url(lang, 'accommodation')}">{t['nav_acc']}</a><a href="{url(lang, 'nydri')}">{t['nav_nydri']}</a><a href="{url(lang, 'host')}">{t['nav_host']}</a><a href="{url(lang, 'home')}#contact">{t['nav_enquire']}</a></nav>
  <img src="/img/logo-full-light.svg" width="1400" height="520" alt="{t['alt_logo']}" loading="lazy">
  <p>{t['foot_line']}</p>
  <p class="credit">{t['foot_credit']} <a href="https://infinityweb.gr" rel="noopener">infinityweb.gr</a></p>
</footer>
<a class="wa-fab" href="https://wa.me/{WHATSAPP}" rel="noopener" aria-label="{t['ct_wa']}"><svg width="28" height="28" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.8 14.2c-.2.7-1.4 1.3-1.9 1.3-.5.1-1.1.1-1.8-.1-.4-.1-1-.3-1.7-.6-3-1.3-4.9-4.3-5-4.5-.1-.2-1.2-1.6-1.2-3s.8-2.1 1-2.4c.3-.3.6-.3.8-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.7 1.2 1.5 1.9 1 .9 1.9 1.2 2.2 1.3.3.1.4.1.6-.1l.8-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.8-.1 1.5Z"/></svg></a>
"""


def cta(lang, h2, p):
    t = S[lang]
    return f"""<section class="cta"><div class="wrap">
  <p class="eyebrow">{t['cta_eyebrow']}</p>
  <h2>{h2}</h2>
  <p>{p}</p>
  <a class="btn solid" href="{url(lang, 'home')}#contact">{t['cta_btn']}</a>
</div></section>
"""


def room(img, w, h, m, alt, name, g, txt):
    return f"""    <article>
      <img src="/img/{img}.webp" srcset="/img/{img}-m.webp {m}w, /img/{img}.webp {w}w" sizes="(min-width:700px) 540px, 100vw" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">
      <h3>{name}</h3>
      <p class="eyebrow">{g}</p>
      <p>{txt}</p>
    </article>
"""


def home(lang):
    t = S[lang]
    ld = {"@context": "https://schema.org", "@type": "Hotel", "name": "Ananta Boutique Retreat Hotel",
          "description": t["h_ld"], "url": f"{DOMAIN}{url(lang, 'home')}", "image": f"{DOMAIN}/img/og.jpg",
          "numberOfRooms": 7, "inLanguage": lang,
          "address": {"@type": "PostalAddress", "addressLocality": "Nydri", "addressRegion": "Lefkada", "addressCountry": "GR"},
          "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True}
                             for n in ("Swimming pool", "Jacuzzi", "Yoga", "Spa", "Massage", "Breakfast", "Bar", "Cafe")]}
    h = head(lang, "home", t["h_title"], t["h_desc"], t["h_ogtitle"], ld)
    h += nav(lang, "home", "hero", 1920, 1440, t["hero_alt"], t["hero_eyebrow"], t["hero_h1"], False,
             f'\n    <p>{t["hero_p"]}</p>\n    <a class="btn" href="#contact">{t["hero_cta"]}</a>')
    exp = "".join(f"    <article><h3>{t['ex_' + k + '_h']}</h3><p>{t['ex_' + k + '_p']}</p></article>\n"
                  for k in ("yoga", "bf", "pool", "jac", "sleep", "spa", "bar", "piano", "view"))
    guests = "".join(f'<option{" selected" if n == 2 else ""}>{n}</option>' for n in range(1, 9))
    rooms = (room('lounge', 1320, 790, 660, t['su1_alt'], t['su1_name'], t['su1_g'], t['su1_p'])
             + room('s2', 1000, 750, 600, t['su2_alt'], t['su2_name'], t['su2_g'], t['su2_p'])
             + room('s5', 1000, 750, 600, t['su3_alt'], t['su3_name'], t['su3_g'], t['su3_p'])
             + room('s4', 1000, 750, 600, t['su4_alt'], t['su4_name'], t['su4_g'], t['su4_p']))
    h += f"""<section class="intro" id="about"><div class="wrap">
  <p class="eyebrow">{t['ab_eyebrow']}</p>
  <h2>{t['ab_h2']}</h2>
  <p>{t['ab_p1']}</p>
  <p>{t['ab_p2']}</p>
  <p class="tag">{t['ab_tag']}</p>
</div></section>

<section class="exp" id="experience"><div class="wrap">
  <p class="eyebrow">{t['ex_eyebrow']}</p>
  <h2>{t['ex_h2']}</h2>
  <div class="grid5">
{exp}  </div>
</div></section>

<section id="pool"><div class="wrap split">
  <img src="/img/pool.webp" srcset="/img/pool-m.webp 700w, /img/pool-s.webp 800w, /img/pool.webp 1400w" sizes="(min-width:860px) 52vw, 100vw" width="1400" height="1050" alt="{t['pool_alt']}" loading="lazy" decoding="async">
  <div>
    <p class="eyebrow">{t['pool_eyebrow']}</p>
    <h2>{t['pool_h2']}</h2>
    <p>{t['pool_p']}</p>
  </div>
</div></section>

<section id="suites" class="suites"><div class="wrap">
  <div class="head">
    <p class="eyebrow">{t['su_eyebrow']}</p>
    <h2>{t['su_h2']}</h2>
    <p>{t['su_p']}</p>
  </div>
  <div class="rooms">
{rooms}  </div>
  <p class="note">{t['su_note']}</p>
  <p class="more"><a href="{url(lang, 'accommodation')}">{t['acc_more']}</a></p>
</div></section>

<section class="exp" id="location"><div class="wrap split rev">
  <img src="/img/nydri-bay.webp" srcset="/img/nydri-bay-m.webp 600w, /img/nydri-bay.webp 1200w" sizes="(min-width:860px) 52vw, 100vw" width="1200" height="800" alt="{t['loc_alt']}" loading="lazy" decoding="async">
  <div>
    <p class="eyebrow">{t['loc_eyebrow']}</p>
    <h2>{t['loc_h2']}</h2>
    <p>{t['loc_p']}</p>
    <p><a href="{url(lang, 'nydri')}">{t['loc_link']}</a></p>
    <p class="credits">{t['cr_photo']} <a href="https://commons.wikimedia.org/wiki/File:2018_in_Lefkada,_Nidri_Bay.jpg" rel="noopener">Thomas Dahlstrøm Nielsen</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener">CC BY-SA 4.0</a>, {t['cr_resized']}.</p>
  </div>
</div></section>

<section class="contact" id="contact"><div class="wrap split">
  <div>
    <p class="eyebrow">{t['ct_eyebrow']}</p>
    <h2>{t['ct_h2']}</h2>
    <p>{t['ct_p']}</p>
    <a class="btn" id="wa-direct" href="https://wa.me/{WHATSAPP}" rel="noopener">{t['ct_wa']}</a>
  </div>
  <form id="f" novalidate>
    <label>{t['f_name']}<input name="name" autocomplete="name" required></label>
    <label>{t['f_email']}<input name="email" type="email" autocomplete="email" required></label>
    <div class="row">
      <label>{t['f_arrival']}<input name="arrival" type="date"></label>
      <label>{t['f_departure']}<input name="departure" type="date"></label>
    </div>
    <label>{t['f_guests']}<select name="guests">{guests}</select></label>
    <label>{t['f_msg']}<textarea name="message"></textarea></label>
    <div class="actions">
      <button class="btn solid" type="submit">{t['f_send_wa']}</button>
    </div>
  </form>
</div></section>
"""
    h += foot(lang)
    h += f"""<script>
const WHATSAPP = "{WHATSAPP}", HELLO = {json.dumps(t['msg_hello'], ensure_ascii=False)};
const f = document.getElementById("f");
f.arrival.min = f.departure.min = new Date().toISOString().slice(0, 10);
// The message goes to the hotel, so field labels stay in English; only the greeting is localised.
const text = () => {{
  const d = Object.fromEntries(new FormData(f));
  return `${{HELLO}}\\nName: ${{d.name}}\\nEmail: ${{d.email}}\\nDates: ${{d.arrival || "?"}} to ${{d.departure || "?"}}\\nGuests: ${{d.guests}}\\n${{d.message}}`.trim();
}};
const wa = (t) => `https://wa.me/${{WHATSAPP}}?text=${{encodeURIComponent(t)}}`;
document.getElementById("wa-direct").href = wa(HELLO);
// GTM events. No personal data (name, email, message) is ever sent to the dataLayer.
const track = (event, extra) => window.dataLayer.push({{ event, page_language: document.documentElement.lang, ...extra }});
document.getElementById("wa-direct").addEventListener("click", () => track("whatsapp_click", {{ link_location: "contact_direct" }}));
f.addEventListener("submit", (e) => {{
  e.preventDefault();
  if (!f.reportValidity()) return;
  track("whatsapp_click", {{ link_location: "contact_form" }});
  window.open(wa(text()), "_blank", "noopener");
}});
</script>
</body>
</html>
"""
    return h


def nydri(lang):
    t = S[lang]
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": t["ny_h1"], "inLanguage": lang,
          "url": f"{DOMAIN}{url(lang, 'nydri')}",
          "about": {"@type": "Place", "name": "Nydri", "address": {"@type": "PostalAddress", "addressLocality": "Nydri", "addressRegion": "Lefkada", "addressCountry": "GR"}},
          "isPartOf": {"@type": "WebSite", "url": f"{DOMAIN}/"}}
    h = head(lang, "nydri", t["ny_title"], t["ny_desc"], t["ny_title"], ld)
    h += nav(lang, "nydri", "nydri-hero", 1600, 1067, t["ny_hero_alt"], t["ny_eyebrow"], t["ny_h1"], True)
    todo = "".join(f"    <article><h3>{t[f'ny_t{i}_h']}</h3><p>{t[f'ny_t{i}_p']}</p></article>\n" for i in range(1, 5))

    def card(img, w, hh, alt):
        return f'    <img src="/img/{img}.webp" srcset="/img/{img}-m.webp 600w, /img/{img}.webp {w}w" sizes="(min-width:700px) 360px, 100vw" width="{w}" height="{hh}" alt="{alt}" loading="lazy" decoding="async">\n'

    cards = card('waterfront', 1000, 667, t['ny_wf_alt']) + card('taverna', 1000, 627, t['ny_tv_alt']) + card('falls', 1000, 750, t['ny_fa_alt'])
    h += f"""<section><div class="wrap split">
  <div class="prose">
    <p class="eyebrow">{t['ny_v_eyebrow']}</p>
    <h2>{t['ny_v_h2']}</h2>
    <p>{t['ny_v_p1']}</p>
    <p>{t['ny_v_p2']}</p>
  </div>
  <img src="/img/nydri-bay.webp" srcset="/img/nydri-bay-m.webp 600w, /img/nydri-bay.webp 1200w" sizes="(min-width:860px) 48vw, 100vw" width="1200" height="800" alt="{t['ny_bay_alt']}" loading="lazy" decoding="async">
</div></section>

<section class="exp"><div class="wrap">
  <p class="eyebrow">{t['ny_t_eyebrow']}</p>
  <h2>{t['ny_t_h2']}</h2>
  <div class="grid5">
{todo}  </div>
</div></section>

<section><div class="wrap">
  <div class="cards">
{cards}  </div>
  <p class="credits">{t['ny_cr']}: Thomas Dahlstrøm Nielsen (<a href="https://commons.wikimedia.org/wiki/File:2018_in_Lefkada,_Nidri_Bay,_b.jpg" rel="noopener">1</a>, <a href="https://commons.wikimedia.org/wiki/File:2018_in_Lefkada,_Nidri_Bay.jpg" rel="noopener">2</a>), <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener">CC BY-SA 4.0</a>; Paul Lakin (<a href="https://commons.wikimedia.org/wiki/File:Nydri,_Lefkada_IMG_5055.jpg_-_panoramio.jpg" rel="noopener">1</a>, <a href="https://commons.wikimedia.org/wiki/File:Nydri,_Lefkada_IMG_5214.jpg_-_panoramio.jpg" rel="noopener">2</a>), <a href="https://creativecommons.org/licenses/by/3.0/" rel="noopener">CC BY 3.0</a>; Alf van Beem (<a href="https://commons.wikimedia.org/wiki/File:Waterfalls_of_Nydri_in_Lefkada,_pic1.JPG" rel="noopener">Wikimedia Commons</a>), <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>. {t['ny_cr_end']}</p>
</div></section>
"""
    h += cta(lang, t["ny_cta_h2"], t["ny_cta_p"]) + foot(lang) + "</body>\n</html>\n"
    return h


# Seasons shared by both rate tables: (start day, start month, end day, end month, peak). 5 nights = 5 x rate; 7 nights = 5 x rate + nights 6 & 7 at 20% off.
SEASONS = ((1, 4, 30, 4, 0), (1, 5, 29, 5, 0), (29, 5, 26, 6, 0), (26, 6, 24, 7, 0), (24, 7, 21, 8, 1), (21, 8, 18, 9, 0), (18, 9, 31, 10, 0))
WHOLE_RATES = (2400, 2650, 3350, 4000, 4700, 3800, 2650)
PARTIAL_RATES = (1900, 2100, 2700, 3200, 3750, 3050, 2100)


def rates_table(t, lang, h, sub, rates, note):
    months = S[lang]["ho_months"].split(",")
    if lang == "el":  # dates need the genitive, the form uses the nominative
        months = "Ιανουαρίου,Φεβρουαρίου,Μαρτίου,Απριλίου,Μαΐου,Ιουνίου,Ιουλίου,Αυγούστου,Σεπτεμβρίου,Οκτωβρίου,Νοεμβρίου,Δεκεμβρίου".split(",")
    elif lang not in ("en", "de"):
        months = [m.lower() for m in months]
    eur = lambda n: "€" + f"{round(n):,}".replace(",", "," if lang == "en" else ".")
    cols = t["rt_cols"].split("|")
    head_ = "".join(f'<th scope="col">{c}</th>' for c in cols)
    rows = ""
    for (d1, m1, d2, m2, peak), r in zip(SEASONS, rates):
        badge = f' <span class="peak">{t["rt_peak"]}</span>' if peak else ""
        rows += f"<tr><th scope=\"row\">{d1} {months[m1 - 1]} – {d2} {months[m2 - 1]}{badge}</th><td>{eur(r)}</td><td>{eur(r * 5)}</td><td>{eur(r * 6.6)}</td></tr>\n"
    return f'''  <div class="rates">
    <h3>{h}</h3><p class="sub">{sub}</p>
    <table><thead><tr>{head_}</tr></thead>
<tbody>
{rows}</tbody></table>
    <p class="note">{note}</p>
  </div>
'''


def terms(t):
    return "".join(
        f"    <div><h3>{t[k + '_h']}</h3><ul>{''.join(f'<li>{x}</li>' for x in t[k].split('|'))}</ul></div>\n"
        for k in ("rt_inc", "rt_not", "rt_book", "rt_good"))


def retreat(lang):
    t = S[lang]
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": t["rt_h1"], "inLanguage": lang,
          "url": f"{DOMAIN}{url(lang, 'retreat')}",
          "about": {"@type": "Hotel", "name": "Ananta Boutique Retreat Hotel", "url": f"{DOMAIN}{url(lang, 'home')}",
                    "address": {"@type": "PostalAddress", "addressLocality": "Nydri", "addressRegion": "Lefkada", "addressCountry": "GR"}},
          "isPartOf": {"@type": "WebSite", "url": f"{DOMAIN}/"}}
    h = head(lang, "retreat", t["rt_title"], t["rt_desc"], t["rt_title"], ld)
    h += nav(lang, "retreat", "hero", 1920, 1440, t["rt_hero_alt"], t["rt_eyebrow"], t["rt_h1"], True)
    items = [(t["ex_yoga_h"], t["ex_yoga_p"]), (t["ex_spa_h"], t["ex_spa_p"]), (t["rt_pool_h"], t["rt_pool_p"]),
             (t["ex_bf_h"], t["rt_bf_p"]), (t["rt_su_h"], t["rt_su_p"])]
    grid = "".join(f"    <article><h3>{a}</h3><p>{b}</p></article>\n" for a, b in items)
    h += f"""<section><div class="wrap split">
  <div class="prose">
    <p class="eyebrow">{t['rt_i_eyebrow']}</p>
    <h2>{t['rt_i_h2']}</h2>
    <p>{t['rt_i_p1']}</p>
    <p>{t['rt_i_p2']}</p>
  </div>
  <img src="/img/pool.webp" srcset="/img/pool-m.webp 700w, /img/pool-s.webp 800w, /img/pool.webp 1400w" sizes="(min-width:860px) 48vw, 100vw" width="1400" height="1050" alt="{t['rt_pool_alt']}" loading="lazy" decoding="async">
</div></section>

<section class="exp"><div class="wrap">
  <p class="eyebrow">{t['rt_w_eyebrow']}</p>
  <h2>{t['rt_w_h2']}</h2>
  <div class="grid5">
{grid}  </div>
</div></section>

<section><div class="wrap split rev">
  <img src="/img/s1.webp" srcset="/img/s1-m.webp 700w, /img/s1.webp 1400w" sizes="(min-width:860px) 48vw, 100vw" width="1400" height="791" alt="{t['rt_s1_alt']}" loading="lazy" decoding="async">
  <div class="prose">
    <p class="eyebrow">{t['rt_where_eyebrow']}</p>
    <h2>{t['rt_where_h2']}</h2>
    <p>{t['rt_where_a']} <a href="{url(lang, 'nydri')}">{t['rt_where_link']}</a>{t['rt_where_b']}</p>
    <p>{t['rt_adults']}</p>
    <p>{t['rt_groups']}</p>
    <a class="btn" href="{url(lang, 'host')}">{t['nav_host']}</a>
  </div>
</div></section>
"""
    rooms_g = "".join(
        f'    <img src="/img/{f}.webp" srcset="/img/{f}-m.webp {m}w, /img/{f}.webp {w}w" sizes="(min-width:860px) 33vw, 50vw" width="{w}" height="{hh}" alt="{alt}" loading="lazy" decoding="async">\n'
        for f, w, hh, m, alt in (
            ("s1", 1400, 791, 700, t["acc_g1_alt"]), ("lounge", 1320, 790, 660, t["su1_alt"]),
            ("s2", 1000, 751, 600, t["su2_alt"]), ("s3", 1000, 752, 600, t["acc_g3_alt"]),
            ("s5", 1000, 751, 600, t["su3_alt"]), ("s4", 1000, 751, 600, t["su4_alt"])))
    stats = "".join(f"<div><dt>{n}</dt><dd>{l}</dd></div>" for n, l in zip((25, 7, 1, 6), t["rt_cap"].split("|")))
    th = "".join(f"    <article><h3>{t[f'rt_th{i}_h']}</h3><p>{t[f'rt_th{i}_p']}</p></article>\n" for i in range(1, 7))
    h += f"""<section class="exp"><div class="wrap">
  <p class="eyebrow">{t['rt_th_eyebrow']}</p>
  <h2>{t['rt_th_h2']}</h2>
  <div class="prose"><p>{t['rt_th_p']}</p></div>
  <div class="grid5">
{th}  </div>
</div></section>

<section class="exp"><div class="wrap">
  <p class="eyebrow">{t['su_eyebrow']}</p>
  <h2>{t['su_h2']}</h2>
  <dl class="stats">{stats}</dl>
  <div class="gallery">
{rooms_g}  </div>
  <p class="more"><a href="{url(lang, 'accommodation')}">{t['acc_more']}</a></p>
</div></section>
"""
    loc = "".join(f"<div><dt>{n}</dt><dd>{l}</dd></div>" for n, l in zip(("≈ 1 km", "≈ 15 min", "≈ 17 km", "≈ 40 min"), t["rt_loc_stats"].split("|")))
    h += f"""<section id="location"><div class="wrap">
  <div class="split">
    <div class="prose">
      <p class="eyebrow">{t['rt_loc_eyebrow']}</p>
      <h2>{t['rt_loc_h2']}</h2>
      <p>{t['rt_loc_p1']}</p>
      <p>{t['rt_loc_p2']}</p>
      <p class="note">GPS 38.71601, 20.70734</p>
      <a class="btn" href="{url(lang, 'nydri')}">{t['rt_loc_more']}</a>
    </div>
    <img src="/img/nydri-bay.webp" srcset="/img/nydri-bay-m.webp 600w, /img/nydri-bay.webp 1200w" sizes="(min-width:860px) 48vw, 100vw" width="1200" height="800" alt="{t['ny_bay_alt']}" loading="lazy" decoding="async">
  </div>
  <dl class="stats">{loc}</dl>
</div></section>

"""
    h += f"""<section><div class="wrap">
  <p class="eyebrow">{t['rt_rates_eyebrow']}</p>
  <h2>{t['rt_rates_h2']}</h2>
{rates_table(t, lang, t['rt_whole_h'], t['rt_whole_s'], WHOLE_RATES, t['rt_whole_n'])}{rates_table(t, lang, t['rt_part_h'], t['rt_part_s'], PARTIAL_RATES, t['rt_part_n'])}  <div class="terms">
{terms(t)}  </div>
</div></section>
"""
    h += cta(lang, t["rt_cta_h2"], t["rt_cta_p"]) + foot(lang) + "</body>\n</html>\n"
    return h


def accommodation(lang):
    t = S[lang]
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": t["acc_h1"], "inLanguage": lang,
          "url": f"{DOMAIN}{url(lang, 'accommodation')}",
          "about": {"@type": "Hotel", "name": "Ananta Boutique Retreat Hotel", "url": f"{DOMAIN}{url(lang, 'home')}", "numberOfRooms": 7,
                    "address": {"@type": "PostalAddress", "addressLocality": "Nydri", "addressRegion": "Lefkada", "addressCountry": "GR"}},
          "isPartOf": {"@type": "WebSite", "url": f"{DOMAIN}/"}}
    h = head(lang, "accommodation", t["acc_title"], t["acc_desc"], t["acc_title"], ld)
    h += nav(lang, "accommodation", "hero", 1920, 1440, t["hero_alt"], t["acc_eyebrow"], t["acc_h1"], True)
    rooms = (room('lounge', 1320, 790, 660, t['su1_alt'], t['su1_name'], t['su1_g'], t['su1_p'])
             + room('s2', 1000, 751, 600, t['su2_alt'], t['su2_name'], t['su2_g'], t['su2_p'])
             + room('s5', 1000, 751, 600, t['su3_alt'], t['su3_name'], t['su3_g'], t['su3_p'])
             + room('s4', 1000, 751, 600, t['su4_alt'], t['su4_name'], t['su4_g'], t['su4_p']))
    # (file, width, height, mobile width, alt)
    gallery = "".join(
        f'    <img src="/img/{f}.webp" srcset="/img/{f}-m.webp {m}w, /img/{f}.webp {w}w" sizes="(min-width:860px) 33vw, 50vw" width="{w}" height="{hh}" alt="{alt}" loading="lazy" decoding="async">\n'
        for f, w, hh, m, alt in (
            ("s1", 1400, 791, 700, t["acc_g1_alt"]), ("lounge", 1320, 790, 660, t["su1_alt"]),
            ("s2", 1000, 751, 600, t["su2_alt"]), ("s3", 1000, 752, 600, t["acc_g3_alt"]),
            ("s5", 1000, 751, 600, t["su3_alt"]), ("s4", 1000, 751, 600, t["su4_alt"])))
    h += f"""<section class="intro"><div class="wrap">
  <p class="eyebrow">{t['acc_list_eyebrow']}</p>
  <h2>{t['acc_list_h2']}</h2>
  <p>{t['acc_p']}</p>
</div></section>

<section class="suites"><div class="wrap">
  <div class="rooms">
{rooms}  </div>
  <p class="note">{t['su_note']}</p>
</div></section>

<section class="intro" id="coco-mat"><div class="wrap">
  <p class="eyebrow">COCO-MAT</p>
  <h2>{t['ex_sleep_h']}</h2>
  <p>{t['ex_sleep_p']}</p>
</div></section>

<section class="exp"><div class="wrap">
  <p class="eyebrow">{t['acc_g_eyebrow']}</p>
  <h2>{t['acc_g_h2']}</h2>
  <div class="gallery">
{gallery}  </div>
</div></section>
"""
    h += cta(lang, t["ct_h2"], t["ct_p"]) + foot(lang) + "</body>\n</html>\n"
    return h


def host(lang):
    t = S[lang]
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": t["ho_h1"], "inLanguage": lang,
          "url": f"{DOMAIN}{url(lang, 'host')}",
          "about": {"@type": "Hotel", "name": "Ananta Boutique Retreat Hotel", "url": f"{DOMAIN}{url(lang, 'home')}"},
          "isPartOf": {"@type": "WebSite", "url": f"{DOMAIN}/"}}
    h = head(lang, "host", t["ho_title"], t["ho_desc"], t["ho_title"], ld)
    h += nav(lang, "host", "hero", 1920, 1440, t["rt_hero_alt"], t["ho_eyebrow"], t["ho_h1"], True)
    en_months = S["en"]["ho_months"].split(",")
    months = "".join(f'<label><input type="checkbox" name="months" value="{e}"> {m}</label>'
                     for e, m in zip(en_months, t["ho_months"].split(",")))
    sizes = "".join(f'<option value="up to {n}">{t["ho_upto"].format(n=n)}</option>' for n in (8, 16, 25))
    h += f"""<section class="contact"><div class="wrap split">
  <div>
    <p class="eyebrow">{t['ho_eyebrow']}</p>
    <h2>{t['ho_h2']}</h2>
    <p>{t['ho_p1']}</p>
    <p>{t['ho_p2']}</p>
    <p>{t['ho_req']}</p>
    <a class="btn" id="wa-direct" href="https://wa.me/{WHATSAPP}" rel="noopener">{t['ct_wa']}</a>
  </div>
  <form id="f" novalidate>
    <div class="row">
      <label>{t['f_name']} *<input name="name" autocomplete="given-name" required></label>
      <label>{t['f_surname']} *<input name="surname" autocomplete="family-name" required></label>
    </div>
    <label>{t['f_email']} *<input name="email" type="email" autocomplete="email" required></label>
    <fieldset><legend>{t['ho_months_l']}</legend><div class="opts">{months}</div></fieldset>
    <fieldset><legend>{t['ho_info_l']}</legend><div class="opts">
      <label><input type="checkbox" name="info" value="The Venue"> {t['ho_venue']}</label>
      <label><input type="checkbox" name="info" value="The Villa"> {t['ho_villa']}</label></div></fieldset>
    <div class="row">
      <label>{t['ho_size']}<select name="size">{sizes}</select></label>
      <label>{t['ho_nights']}<input name="nights" type="number" min="1" inputmode="numeric"></label>
    </div>
    <fieldset><legend>{t['ho_chef']}</legend><div class="opts">
      <label><input type="radio" name="chef" value="Yes"> {t['ho_yes']}</label>
      <label><input type="radio" name="chef" value="No"> {t['ho_no']}</label></div></fieldset>
    <label>{t['ho_plans']}<textarea name="plans"></textarea></label>
    <label>{t['ho_heard']}<input name="heard"></label>
    <label>{t['ho_special']}<textarea name="special"></textarea></label>
    <div class="actions">
      <button class="btn solid" type="submit">{t['f_send_wa']}</button>
    </div>
  </form>
</div></section>
"""
    h += foot(lang)
    h += f"""<script>
const WHATSAPP = "{WHATSAPP}", HELLO = {json.dumps(t['ho_hello'], ensure_ascii=False)};
const f = document.getElementById("f");
// The message goes to the hotel, so field labels stay in English; only the greeting is localised.
const text = () => {{
  const d = new FormData(f), g = (k) => d.get(k) || "-", all = (k) => d.getAll(k).join(", ") || "-";
  return `${{HELLO}}\\nName: ${{g("name")}} ${{g("surname")}}\\nEmail: ${{g("email")}}\\nPreferred months: ${{all("months")}}\\nInterested in: ${{all("info")}}\\nGroup size: ${{g("size")}}\\nNights: ${{g("nights")}}\\nChef services: ${{g("chef")}}\\nPlans: ${{g("plans")}}\\nHeard about us: ${{g("heard")}}\\nSpecial requests: ${{g("special")}}`;
}};
const wa = (t) => `https://wa.me/${{WHATSAPP}}?text=${{encodeURIComponent(t)}}`;
document.getElementById("wa-direct").href = wa(HELLO);
// GTM events. No personal data is ever sent to the dataLayer.
const track = (event, extra) => window.dataLayer.push({{ event, page_language: document.documentElement.lang, ...extra }});
document.getElementById("wa-direct").addEventListener("click", () => track("whatsapp_click", {{ link_location: "host_direct" }}));
f.addEventListener("submit", (e) => {{
  e.preventDefault();
  if (!f.reportValidity()) return;
  track("whatsapp_click", {{ link_location: "host_form" }});
  window.open(wa(text()), "_blank", "noopener");
}});
</script>
</body>
</html>
"""
    return h


def main():
    count = 0
    for lang in LANGS:
        for page, fn in (("home", home), ("retreat", retreat), ("accommodation", accommodation), ("nydri", nydri), ("host", host)):
            d = OUT / url(lang, page).strip("/")
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(fn(lang), encoding="utf-8")
            count += 1
    urls = "".join(f"<url><loc>{DOMAIN}{url(l, p)}</loc></url>" for p in PATHS for l in LANGS)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>\n")
    print(f"wrote {count} pages")


main()
