#!/usr/bin/env python3
"""Builds the MINUS51 pages: shared head/nav/footer + one body per page from _src/."""
import pathlib, re

ROOT = pathlib.Path(__file__).parent
CDN = "https://cdn.shopify.com/s/files/1/0996/6082/4904/files/"
SHOP = "https://minus51.com/ro"
BASE = "https://elod3.github.io/minus51/"

HEAD = """<!doctype html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#6b6e43">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MINUS51">
<meta property="og:locale" content="ro_RO">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Bunny Boots albi, −51 °C, MINUS51">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<script>(function(d){{d.classList.add('js');if(!matchMedia('(prefers-reduced-motion: reduce)').matches)d.classList.add('motion');try{{if(sessionStorage.getItem('m51'))d.classList.add('seen')}}catch(e){{}}}})(document.documentElement)</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet"></noscript>
<link rel="stylesheet" href="assets/site.css">
{css}
</head>
<body>
<div class="ld" id="ld" aria-hidden="true"><div class="ld-in"><span class="deg ld-n" id="ldn">0<sup>°C</sup></span><span class="ld-logo">minus<b>51°</b></span></div><i class="ld-bar"><b id="ldb"></b></i></div>
<script>
/* loader: real progress (fonts + first image), first visit per session only, never longer than 2.5 s */
window.M51_ready = new Promise(function (done) {{
  var d = document.documentElement, ld = document.getElementById('ld');
  if (d.classList.contains('seen') || !d.classList.contains('motion')) {{ ld.remove(); return done(); }}
  var n = document.getElementById('ldn'), b = document.getElementById('ldb'), p = 0, shown = 0, closing = false, gone = false;
  function set(v) {{ p = Math.max(p, v); }}
  function out() {{ gone = true; ld.classList.add('out'); try {{ sessionStorage.setItem('m51', 1) }} catch (e) {{}}
    done(); setTimeout(function () {{ ld.remove(); }}, 900); }}
  (function tick() {{ if (gone) return;
    shown += (p - shown) * (closing ? 0.2 : 0.12); if (closing && 1 - shown < 0.004) shown = 1;
    var t = Math.round(-51 * shown); n.firstChild.nodeValue = t < 0 ? '\u2212' + (-t) : '0'; b.style.transform = 'scaleX(' + shown + ')';
    if (closing && shown === 1) {{ setTimeout(out, 450); return; }}   /* land on −51 and hold it */
    requestAnimationFrame(tick); }})();
  function end() {{ if (closing) return; closing = true; set(1); }}
  var jobs = 0, total = 2; function one() {{ jobs++; set(jobs / total); if (jobs >= total) end(); }}
  set(0.15);
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(one);
  addEventListener('DOMContentLoaded', function () {{ var im = document.querySelector('main img'); if (!im) return one();
    (im.decode ? im.decode() : Promise.resolve()).then(one, one); }});
  setTimeout(end, 2500);
}});
</script>
<a class="skip" href="#main">Sari la conținut</a>
"""

NAV_LINKS = [("produs.html", "Bunny Boots"), ("produs.html#marimi", "Mărimi"), ("livrare-retur.html", "Livrare și retur"), ("contact.html", "Contact")]

def nav(cur):
    mitems = [("index.html", "Acasă")] + NAV_LINKS + [("termeni.html", "Termeni")]
    mlinks = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}><span class="mn-i">0{i+1}</span><span class="mn-m"><span class="mn-t">{t}</span></span></a>' for i, (h, t) in enumerate(mitems))
    links = "".join(f'<a class="ul" href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV_LINKS)
    return f"""<header class="nav" id="nav">
  <a class="logo" href="index.html" aria-label="MINUS51, prima pagină">minus<b>51°</b></a>
  <nav class="nav-links" aria-label="Principal">{links}</nav>
  <div class="read" aria-hidden="true"><span id="deg">0 °C</span><i id="degbar"></i></div>
  <a class="btn" href="produs.html">Comandă</a>
  <button class="burger" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="Deschide meniul"><i></i><i></i></button>
</header>
<div class="mnav" id="mnav" aria-label="Meniu" role="dialog" aria-modal="true" hidden>
  <nav class="mnav-links">{mlinks}</nav>
  <div class="mnav-ft"><a class="btn light" href="produs.html">Comandă · 499 lei</a><p>Transport inclus · retur 14 zile<br><a class="ul" href="mailto:rupaisac8@gmail.com">rupaisac8@gmail.com</a></p></div>
</div>
"""

FOOT = f"""<footer class="foot" data-foot>
  <div class="foot-cta">
    <h2 data-r>Gata pentru cea mai geroasă zi din an</h2>
    <a class="btn light" href="produs.html">Comandă o pereche</a>
  </div>
  <div class="deg foot-deg" aria-hidden="true">−51<sup>°C</sup></div>
  <div class="foot-grid" data-r="kids">
    <div class="foot-brand">
      <a class="logo" href="index.html">minus<b>51°</b></a>
      <p>Echipament militar american original pentru frig extrem, livrat din România.</p>
    </div>
    <div>
      <h3>Magazin</h3>
      <ul><li><a class="ul" href="produs.html">Bunny Boots</a></li><li><a class="ul" href="produs.html#marimi">Ghid de mărimi</a></li><li><a class="ul" href="produs.html#fisa">Fișă tehnică</a></li><li><a class="ul" href="index.html#intrebari">Întrebări</a></li></ul>
    </div>
    <div>
      <h3>Ajutor</h3>
      <ul><li><a class="ul" href="livrare-retur.html#livrare">Livrare</a></li><li><a class="ul" href="livrare-retur.html#retur">Retur și rambursare</a></li><li><a class="ul" href="termeni.html">Termeni și condiții</a></li><li><a class="ul" href="confidentialitate.html">Confidențialitate</a></li><li><a class="ul" href="contact.html">Contact</a></li></ul>
    </div>
    <div>
      <h3>Livrare</h3>
      <dl><dt>Expediere</dt><dd>2 zile lucr.</dd><dt>România</dt><dd>2–4 zile</dd><dt>UE</dt><dd>4–8 zile</dd><dt>SUA</dt><dd>7–10 zile</dd><dt>Transport</dt><dd>inclus</dd></dl>
    </div>
    <div class="foot-co">
      <h3>Firma</h3>
      <dl><dt>Vânzător</dt><dd>Rupa Isac PFA</dd><dt>Marcă</dt><dd>MINUS51</dd><dt>Sediu</dt><dd>Str. Călușari 2, Ploiești</dd><dt>CUI</dt><dd>RO49655500</dd><dt>Reg. Com.</dt><dd>F29/149/2024</dd><dt>E-mail</dt><dd><a class="ul" href="mailto:rupaisac8@gmail.com">rupaisac8@gmail.com</a></dd></dl>
    </div>
  </div>
  <div class="foot-legal">
    <span>© 2026 MINUS51 · Rupa Isac PFA. Toate prețurile includ transportul.</span>
    <a class="anpc" href="https://reclamatiisal.anpc.ro/" target="_blank" rel="noopener"><img src="assets/anpc-sal.png" width="201" height="50" alt="ANPC: soluționarea alternativă a litigiilor (SAL)" loading="lazy"></a>
  </div>
</footer>
"""

BAR = """<div class="bar" id="bar" aria-live="polite"><span id="barTxt">US 11N · 499 lei</span><a class="btn" id="barBtn" href="#">Comandă</a></div>
"""

SCRIPTS = """<script defer src="assets/gsap.min.js"></script>
<script defer src="assets/ScrollTrigger.min.js"></script>
<script defer src="assets/SplitText.min.js"></script>
<script defer src="assets/lenis.min.js"></script>
<script defer src="assets/site.js"></script>
"""

def build(src):
    raw = src.read_text()
    meta = dict(re.findall(r"^@(\w+):\s*(.*)$", raw, re.M))
    body = re.sub(r"^@\w+:.*\n", "", raw, flags=re.M)
    css, js = "", ""
    m = re.search(r"<style>.*?</style>", body, re.S)
    if m: css, body = m.group(0), body.replace(m.group(0), "")
    m = re.search(r"<script>.*?</script>\s*$", body, re.S)
    if m:
        body = body.replace(m.group(0), "")
        inner = m.group(0).strip()[len("<script>"):-len("</script>")]
        js = "<script>addEventListener('DOMContentLoaded', () => {" + inner + "});</script>"
    body = body.replace("{CDN}", CDN).replace("{SHOP}", SHOP)
    pre = ""
    m = re.search(r'<img[^>]*fetchpriority="high"[^>]*>', body)
    if m:
        g = lambda k: (re.search(k + r'="([^"]*)"', m.group(0)) or [None, ""])[1]
        pre = f'<link rel="preload" as="image" href="{g("src")}" imagesrcset="{g("srcset")}" imagesizes="{g("sizes")}" fetchpriority="high">'
    css = pre + "\n" + css
    out = (HEAD.format(title=meta["title"], desc=meta["desc"], css=css, base=BASE, url=BASE + ("" if src.name == "index.html" else src.name)) + nav(meta.get("cur", ""))
           + '<main id="main">' + body.strip() + "\n</main>\n" + FOOT
           + (BAR if meta.get("bar") == "yes" else "") + SCRIPTS + js + "\n</body>\n</html>\n")
    (ROOT / src.name).write_text(out)
    print("built", src.name)

for f in sorted((ROOT / "_src").glob("*.html")):
    build(f)
