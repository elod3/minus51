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
<div class="ld" id="ld" aria-hidden="true"><div class="ld-in"><span class="deg ld-n" id="ldn">0<sup>°C</sup></span><span class="ld-logo"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -686 3475 686" aria-hidden="true"><path d="M40 0V-688H292L329 -445Q332 -425 336.0 -396.0Q340 -367 344.5 -337.5Q349 -308 352 -285H362Q365 -304 369.0 -332.0Q373 -360 377.0 -389.5Q381 -419 384 -444L419 -688H665V0H492V-198Q492 -252 494.0 -297.0Q496 -342 498.0 -374.5Q500 -407 500 -421H491Q489 -409 486.0 -392.5Q483 -376 480.5 -361.0Q478 -346 476 -336L422 0H283L229 -336Q228 -346 225.0 -361.0Q222 -376 219.5 -392.5Q217 -409 215 -421H206Q208 -396 209.5 -358.5Q211 -321 212.0 -279.0Q213 -237 213 -198V0ZM725.0 0V-688H908.0V0ZM968.0 0V-688H1144.0L1205.0 -481Q1208.0 -470 1211.5 -459.0Q1215.0 -448 1218.5 -435.5Q1222.0 -423 1225.0 -409H1230.0Q1230.0 -427 1230.0 -445.0Q1230.0 -463 1230.0 -481V-688H1406.0V0H1229.0L1169.0 -208Q1163.0 -228 1158.0 -249.0Q1153.0 -270 1148.0 -290H1143.0Q1143.0 -270 1143.0 -249.0Q1143.0 -228 1143.0 -208V0ZM1678.0 12Q1611.0 12 1562.0 -10.5Q1513.0 -33 1487.0 -86.0Q1461.0 -139 1461.0 -230V-688H1644.0V-220Q1644.0 -185 1649.0 -164.5Q1654.0 -144 1676.0 -144Q1699.0 -144 1705.0 -164.5Q1711.0 -185 1711.0 -220V-688H1894.0V-230Q1894.0 -139 1868.0 -86.0Q1842.0 -33 1794.0 -10.5Q1746.0 12 1678.0 12ZM2151.0 12Q2106.0 12 2067.0 3.0Q2028.0 -6 1998.0 -29.5Q1968.0 -53 1951.0 -95.0Q1934.0 -137 1934.0 -204Q1934.0 -206 1934.0 -213.5Q1934.0 -221 1935.0 -225H2109.0Q2109.0 -220 2109.0 -214.5Q2109.0 -209 2109.0 -204Q2109.0 -178 2114.0 -165.0Q2119.0 -152 2127.0 -147.5Q2135.0 -143 2145.0 -143Q2152.0 -143 2157.0 -145.0Q2162.0 -147 2166.0 -151.0Q2170.0 -155 2172.5 -161.0Q2175.0 -167 2176.0 -175.0Q2177.0 -183 2177.0 -192Q2177.0 -211 2167.0 -224.0Q2157.0 -237 2140.5 -247.0Q2124.0 -257 2103.0 -266.5Q2082.0 -276 2059.5 -287.0Q2037.0 -298 2016.0 -313.5Q1995.0 -329 1978.5 -352.0Q1962.0 -375 1952.0 -407.0Q1942.0 -439 1942.0 -483Q1942.0 -543 1959.0 -584.5Q1976.0 -626 2006.0 -651.5Q2036.0 -677 2073.5 -689.0Q2111.0 -701 2152.0 -701Q2193.0 -701 2229.0 -691.0Q2265.0 -681 2292.0 -659.0Q2319.0 -637 2334.5 -600.0Q2350.0 -563 2350.0 -509V-480H2178.0V-492Q2178.0 -509 2176.5 -520.5Q2175.0 -532 2170.0 -538.0Q2165.0 -544 2153.0 -544Q2143.0 -544 2137.0 -539.0Q2131.0 -534 2129.0 -525.5Q2127.0 -517 2127.0 -505Q2127.0 -484 2137.0 -469.0Q2147.0 -454 2164.0 -443.5Q2181.0 -433 2202.0 -423.5Q2223.0 -414 2245.0 -403.0Q2267.0 -392 2288.0 -377.0Q2309.0 -362 2326.0 -340.0Q2343.0 -318 2353.0 -287.0Q2363.0 -256 2363.0 -213Q2363.0 -138 2337.5 -88.0Q2312.0 -38 2265.0 -13.0Q2218.0 12 2151.0 12ZM2580.0 12Q2516.0 12 2471.0 -12.0Q2426.0 -36 2402.5 -86.0Q2379.0 -136 2379.0 -214H2538.0Q2538.0 -189 2540.5 -168.0Q2543.0 -147 2551.0 -134.0Q2559.0 -121 2575.0 -121Q2591.0 -121 2598.5 -135.5Q2606.0 -150 2608.5 -174.0Q2611.0 -198 2611.0 -228Q2611.0 -258 2609.0 -281.0Q2607.0 -304 2600.0 -317.5Q2593.0 -331 2577.0 -331Q2565.0 -331 2557.5 -322.5Q2550.0 -314 2546.5 -302.5Q2543.0 -291 2541.0 -282L2403.0 -303L2422.0 -688H2739.0V-552H2554.0L2547.0 -431Q2556.0 -438 2567.5 -444.5Q2579.0 -451 2593.0 -455.0Q2607.0 -459 2624.0 -459Q2674.0 -459 2707.0 -435.5Q2740.0 -412 2756.5 -360.5Q2773.0 -309 2773.0 -225Q2773.0 -153 2749.5 -99.5Q2726.0 -46 2683.0 -17.0Q2640.0 12 2580.0 12ZM2796.0 0V-134H2887.0V-466H2796.0V-581.1538461538462Q2827.0 -584 2862.5 -600.0Q2898.0 -616 2932.5 -640.0Q2967.0 -664 2992.0 -689H3050.188679245283V-134.0H3141.0V0Z" fill="currentColor"/><circle cx="3338.1" cy="-548.8" r="104.3" fill="none" stroke="currentColor" stroke-width="65.9"/><circle cx="3338.1" cy="-548.8" r="36.2" fill="currentColor"/></svg></span></div><i class="ld-bar"><b id="ldb"></b></i></div>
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
  <a class="logo" href="index.html" aria-label="MINUS51, prima pagină"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -686 3475 686" aria-hidden="true"><path d="M40 0V-688H292L329 -445Q332 -425 336.0 -396.0Q340 -367 344.5 -337.5Q349 -308 352 -285H362Q365 -304 369.0 -332.0Q373 -360 377.0 -389.5Q381 -419 384 -444L419 -688H665V0H492V-198Q492 -252 494.0 -297.0Q496 -342 498.0 -374.5Q500 -407 500 -421H491Q489 -409 486.0 -392.5Q483 -376 480.5 -361.0Q478 -346 476 -336L422 0H283L229 -336Q228 -346 225.0 -361.0Q222 -376 219.5 -392.5Q217 -409 215 -421H206Q208 -396 209.5 -358.5Q211 -321 212.0 -279.0Q213 -237 213 -198V0ZM725.0 0V-688H908.0V0ZM968.0 0V-688H1144.0L1205.0 -481Q1208.0 -470 1211.5 -459.0Q1215.0 -448 1218.5 -435.5Q1222.0 -423 1225.0 -409H1230.0Q1230.0 -427 1230.0 -445.0Q1230.0 -463 1230.0 -481V-688H1406.0V0H1229.0L1169.0 -208Q1163.0 -228 1158.0 -249.0Q1153.0 -270 1148.0 -290H1143.0Q1143.0 -270 1143.0 -249.0Q1143.0 -228 1143.0 -208V0ZM1678.0 12Q1611.0 12 1562.0 -10.5Q1513.0 -33 1487.0 -86.0Q1461.0 -139 1461.0 -230V-688H1644.0V-220Q1644.0 -185 1649.0 -164.5Q1654.0 -144 1676.0 -144Q1699.0 -144 1705.0 -164.5Q1711.0 -185 1711.0 -220V-688H1894.0V-230Q1894.0 -139 1868.0 -86.0Q1842.0 -33 1794.0 -10.5Q1746.0 12 1678.0 12ZM2151.0 12Q2106.0 12 2067.0 3.0Q2028.0 -6 1998.0 -29.5Q1968.0 -53 1951.0 -95.0Q1934.0 -137 1934.0 -204Q1934.0 -206 1934.0 -213.5Q1934.0 -221 1935.0 -225H2109.0Q2109.0 -220 2109.0 -214.5Q2109.0 -209 2109.0 -204Q2109.0 -178 2114.0 -165.0Q2119.0 -152 2127.0 -147.5Q2135.0 -143 2145.0 -143Q2152.0 -143 2157.0 -145.0Q2162.0 -147 2166.0 -151.0Q2170.0 -155 2172.5 -161.0Q2175.0 -167 2176.0 -175.0Q2177.0 -183 2177.0 -192Q2177.0 -211 2167.0 -224.0Q2157.0 -237 2140.5 -247.0Q2124.0 -257 2103.0 -266.5Q2082.0 -276 2059.5 -287.0Q2037.0 -298 2016.0 -313.5Q1995.0 -329 1978.5 -352.0Q1962.0 -375 1952.0 -407.0Q1942.0 -439 1942.0 -483Q1942.0 -543 1959.0 -584.5Q1976.0 -626 2006.0 -651.5Q2036.0 -677 2073.5 -689.0Q2111.0 -701 2152.0 -701Q2193.0 -701 2229.0 -691.0Q2265.0 -681 2292.0 -659.0Q2319.0 -637 2334.5 -600.0Q2350.0 -563 2350.0 -509V-480H2178.0V-492Q2178.0 -509 2176.5 -520.5Q2175.0 -532 2170.0 -538.0Q2165.0 -544 2153.0 -544Q2143.0 -544 2137.0 -539.0Q2131.0 -534 2129.0 -525.5Q2127.0 -517 2127.0 -505Q2127.0 -484 2137.0 -469.0Q2147.0 -454 2164.0 -443.5Q2181.0 -433 2202.0 -423.5Q2223.0 -414 2245.0 -403.0Q2267.0 -392 2288.0 -377.0Q2309.0 -362 2326.0 -340.0Q2343.0 -318 2353.0 -287.0Q2363.0 -256 2363.0 -213Q2363.0 -138 2337.5 -88.0Q2312.0 -38 2265.0 -13.0Q2218.0 12 2151.0 12ZM2580.0 12Q2516.0 12 2471.0 -12.0Q2426.0 -36 2402.5 -86.0Q2379.0 -136 2379.0 -214H2538.0Q2538.0 -189 2540.5 -168.0Q2543.0 -147 2551.0 -134.0Q2559.0 -121 2575.0 -121Q2591.0 -121 2598.5 -135.5Q2606.0 -150 2608.5 -174.0Q2611.0 -198 2611.0 -228Q2611.0 -258 2609.0 -281.0Q2607.0 -304 2600.0 -317.5Q2593.0 -331 2577.0 -331Q2565.0 -331 2557.5 -322.5Q2550.0 -314 2546.5 -302.5Q2543.0 -291 2541.0 -282L2403.0 -303L2422.0 -688H2739.0V-552H2554.0L2547.0 -431Q2556.0 -438 2567.5 -444.5Q2579.0 -451 2593.0 -455.0Q2607.0 -459 2624.0 -459Q2674.0 -459 2707.0 -435.5Q2740.0 -412 2756.5 -360.5Q2773.0 -309 2773.0 -225Q2773.0 -153 2749.5 -99.5Q2726.0 -46 2683.0 -17.0Q2640.0 12 2580.0 12ZM2796.0 0V-134H2887.0V-466H2796.0V-581.1538461538462Q2827.0 -584 2862.5 -600.0Q2898.0 -616 2932.5 -640.0Q2967.0 -664 2992.0 -689H3050.188679245283V-134.0H3141.0V0Z" fill="currentColor"/><circle cx="3338.1" cy="-548.8" r="104.3" fill="none" stroke="currentColor" stroke-width="65.9"/><circle cx="3338.1" cy="-548.8" r="36.2" fill="currentColor"/></svg></a>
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
      <a class="logo" href="index.html" aria-label="MINUS51"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -686 3475 686" aria-hidden="true"><path d="M40 0V-688H292L329 -445Q332 -425 336.0 -396.0Q340 -367 344.5 -337.5Q349 -308 352 -285H362Q365 -304 369.0 -332.0Q373 -360 377.0 -389.5Q381 -419 384 -444L419 -688H665V0H492V-198Q492 -252 494.0 -297.0Q496 -342 498.0 -374.5Q500 -407 500 -421H491Q489 -409 486.0 -392.5Q483 -376 480.5 -361.0Q478 -346 476 -336L422 0H283L229 -336Q228 -346 225.0 -361.0Q222 -376 219.5 -392.5Q217 -409 215 -421H206Q208 -396 209.5 -358.5Q211 -321 212.0 -279.0Q213 -237 213 -198V0ZM725.0 0V-688H908.0V0ZM968.0 0V-688H1144.0L1205.0 -481Q1208.0 -470 1211.5 -459.0Q1215.0 -448 1218.5 -435.5Q1222.0 -423 1225.0 -409H1230.0Q1230.0 -427 1230.0 -445.0Q1230.0 -463 1230.0 -481V-688H1406.0V0H1229.0L1169.0 -208Q1163.0 -228 1158.0 -249.0Q1153.0 -270 1148.0 -290H1143.0Q1143.0 -270 1143.0 -249.0Q1143.0 -228 1143.0 -208V0ZM1678.0 12Q1611.0 12 1562.0 -10.5Q1513.0 -33 1487.0 -86.0Q1461.0 -139 1461.0 -230V-688H1644.0V-220Q1644.0 -185 1649.0 -164.5Q1654.0 -144 1676.0 -144Q1699.0 -144 1705.0 -164.5Q1711.0 -185 1711.0 -220V-688H1894.0V-230Q1894.0 -139 1868.0 -86.0Q1842.0 -33 1794.0 -10.5Q1746.0 12 1678.0 12ZM2151.0 12Q2106.0 12 2067.0 3.0Q2028.0 -6 1998.0 -29.5Q1968.0 -53 1951.0 -95.0Q1934.0 -137 1934.0 -204Q1934.0 -206 1934.0 -213.5Q1934.0 -221 1935.0 -225H2109.0Q2109.0 -220 2109.0 -214.5Q2109.0 -209 2109.0 -204Q2109.0 -178 2114.0 -165.0Q2119.0 -152 2127.0 -147.5Q2135.0 -143 2145.0 -143Q2152.0 -143 2157.0 -145.0Q2162.0 -147 2166.0 -151.0Q2170.0 -155 2172.5 -161.0Q2175.0 -167 2176.0 -175.0Q2177.0 -183 2177.0 -192Q2177.0 -211 2167.0 -224.0Q2157.0 -237 2140.5 -247.0Q2124.0 -257 2103.0 -266.5Q2082.0 -276 2059.5 -287.0Q2037.0 -298 2016.0 -313.5Q1995.0 -329 1978.5 -352.0Q1962.0 -375 1952.0 -407.0Q1942.0 -439 1942.0 -483Q1942.0 -543 1959.0 -584.5Q1976.0 -626 2006.0 -651.5Q2036.0 -677 2073.5 -689.0Q2111.0 -701 2152.0 -701Q2193.0 -701 2229.0 -691.0Q2265.0 -681 2292.0 -659.0Q2319.0 -637 2334.5 -600.0Q2350.0 -563 2350.0 -509V-480H2178.0V-492Q2178.0 -509 2176.5 -520.5Q2175.0 -532 2170.0 -538.0Q2165.0 -544 2153.0 -544Q2143.0 -544 2137.0 -539.0Q2131.0 -534 2129.0 -525.5Q2127.0 -517 2127.0 -505Q2127.0 -484 2137.0 -469.0Q2147.0 -454 2164.0 -443.5Q2181.0 -433 2202.0 -423.5Q2223.0 -414 2245.0 -403.0Q2267.0 -392 2288.0 -377.0Q2309.0 -362 2326.0 -340.0Q2343.0 -318 2353.0 -287.0Q2363.0 -256 2363.0 -213Q2363.0 -138 2337.5 -88.0Q2312.0 -38 2265.0 -13.0Q2218.0 12 2151.0 12ZM2580.0 12Q2516.0 12 2471.0 -12.0Q2426.0 -36 2402.5 -86.0Q2379.0 -136 2379.0 -214H2538.0Q2538.0 -189 2540.5 -168.0Q2543.0 -147 2551.0 -134.0Q2559.0 -121 2575.0 -121Q2591.0 -121 2598.5 -135.5Q2606.0 -150 2608.5 -174.0Q2611.0 -198 2611.0 -228Q2611.0 -258 2609.0 -281.0Q2607.0 -304 2600.0 -317.5Q2593.0 -331 2577.0 -331Q2565.0 -331 2557.5 -322.5Q2550.0 -314 2546.5 -302.5Q2543.0 -291 2541.0 -282L2403.0 -303L2422.0 -688H2739.0V-552H2554.0L2547.0 -431Q2556.0 -438 2567.5 -444.5Q2579.0 -451 2593.0 -455.0Q2607.0 -459 2624.0 -459Q2674.0 -459 2707.0 -435.5Q2740.0 -412 2756.5 -360.5Q2773.0 -309 2773.0 -225Q2773.0 -153 2749.5 -99.5Q2726.0 -46 2683.0 -17.0Q2640.0 12 2580.0 12ZM2796.0 0V-134H2887.0V-466H2796.0V-581.1538461538462Q2827.0 -584 2862.5 -600.0Q2898.0 -616 2932.5 -640.0Q2967.0 -664 2992.0 -689H3050.188679245283V-134.0H3141.0V0Z" fill="currentColor"/><circle cx="3338.1" cy="-548.8" r="104.3" fill="none" stroke="currentColor" stroke-width="65.9"/><circle cx="3338.1" cy="-548.8" r="36.2" fill="currentColor"/></svg></a>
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
