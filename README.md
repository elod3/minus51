**Live:** https://elod3.github.io/minus51/

# MINUS51: propunere de design

Aici e **doar designul**. Paginile sunt statice și arată cum ar putea să arate magazinul. Funcționalitatea rămâne în grija ta: coșul, checkout-ul, stocul, prețurile, variantele, formularele, e-mailurile și tot ce ține de Shopify.

Pagini: acasă, produs, livrare și retur, contact, termeni și condiții, confidențialitate.

## Ce face acum și ce nu

| Element | Acum, în demo | Pe Shopify |
|---|---|---|
| Butonul de comandă | link direct spre coș (`/cart/<variantă>:<cantitate>`) | formularul temei „Adaugă în coș” + sertarul de coș |
| Preț, mărimi, stoc | scrise de mână (499 lei, US 11N, US 13W) | citite din produs cu Liquid, ca să nu rămână greșite la o reducere sau când se termină o mărime |
| Contact | link `mailto:` | `{% form 'contact' %}` |
| Coșul din meniu | lipsește | iconița de coș a temei, cu numărul de produse |
| Căutare, cont, monedă | lipsesc | din tema ta, dacă le vrei |

## Cum se mută în Shopify

1. Fiecare secțiune devine o secțiune Liquid (`sections/m51-hero.liquid` și așa mai departe), cu texte și poze editabile din editorul temei.
2. `assets/site.css`, `assets/site.js` și scripturile GSAP / Lenis se urcă în `assets/` din temă. Încarcă-le doar pe paginile care le folosesc.
3. Header-ul și footer-ul de aici înlocuiesc secțiunile `header` și `footer` ale temei, sau le copiezi doar stilul.
4. Lucrează pe o **copie a temei** și public-o după ce ai testat pe telefon.

De avut grijă:

- **Lenis** (scroll-ul fin) se poate bate cu sertarul de coș și cu meniurile temei. Dacă apar probleme, îl scoți: animațiile pe scroll merg și fără el.
- Secțiunile care stau fixe pe ecran la scroll (hero, dovada, cele patru straturi) trebuie decalate dacă header-ul temei e fix.
- Loaderul apare doar la prima vizită dintr-o sesiune și ține maximum 2,5 s. Cu „reduce motion” activat, nu apare deloc.
- Toate animațiile au variantă pentru „reduce motion”. Fără JavaScript, textul e vizibil.

## Poze: WebP

Toate pozele din demo sunt **WebP** (`assets/img/`), în 2–3 lățimi, cu `srcset`, deci fiecare telefon ia doar mărimea de care are nevoie. Pe Shopify obții același lucru dacă folosești:

```liquid
{{ image | image_url: width: 1300 | image_tag: widths: '600, 900, 1300', sizes: '(max-width: 900px) 100vw, 50vw' }}
```

Shopify trimite automat WebP sau AVIF browserelor care le suportă. Poza din hero trebuie să aibă `fetchpriority: 'high'` și să nu fie `lazy`.

## Viteză (măsurat pe GitHub Pages)

| Pagina | Mobil (Slow 4G, CPU 4×) | Desktop |
|---|---|---|
| Acasă | LCP 1,0 s · CLS 0,015 | LCP 0,6 s |
| Produs | LCP 1,6 s · CLS 0,004 | LCP 0,7 s |

Google penalizează peste **2,5 s LCP**, **0,1 CLS** și **200 ms INP**. Prima măsurătoare, cu pozele luate de pe CDN-ul Shopify, dădea 3,1 s pe mobil. A coborât după ce pozele au trecut pe WebP locale, cu preload pe cea din hero și fonturi care nu mai blochează afișarea. După mutarea în temă, măsoară din nou cu PageSpeed Insights.

## Ce am găsit pe site-ul actual

1. **Iconițele sociale din footer duc la conturile Shopify**, nu la ale tale: `instagram.com/shopify`, `tiktok.com/@shopify`, `youtube.com/shopify`, `twitter.com/shopify`. Pune linkurile tale sau scoate-le. În demo le-am scos.
2. **Pozele cu scene sunt generate cu AI**: caruselul „De la −51 °C la lapoviță”, cardurile „Pescuit la copcă / Vânătoare / Snowmobil” și secțiunea prin bocanc. Se vede, iar la un produs „original, nu replică” asta scade încrederea. Pozele tale reale (ștampila NSN, eticheta armatei, supapa, AirBoss 11N) conving mai bine, așa că demo-ul folosește doar pe ele.
3. **Prețul tăiat 899 → 499 lei.** Directiva Omnibus cere ca prețul tăiat să fie cel mai mic preț practicat în ultimele 30 de zile. Dacă 899 n-a fost preț real de vânzare, scoate-l. În demo apare doar 499 lei.
4. **Fontul textului e Inter**, fontul implicit al temei. Demo-ul folosește Archivo (titluri condensate, grele) și IBM Plex Mono (date tehnice).
5. **Fonturile vin de la Google Fonts.** În UE e mai sigur să le găzduiești în temă (fișiere `.woff2` în `assets/`), ca IP-ul vizitatorilor să nu ajungă la Google fără consimțământ. Ambele fonturi au licența OFL, deci se pot găzdui liber.
6. **Paginile de politici au o verificare anti-bot** („Verifying your connection…”). Merită verificat să nu blocheze Google sau preview-urile de link din WhatsApp și Facebook.
7. **E-mailul de contact e Gmail.** O adresă pe domeniu (de exemplu `contact@minus51.com`) inspiră mai multă încredere la un magazin.
8. **Pe site-ul actual lipsește pictograma ANPC SAL, și e obligatorie** pentru orice magazin online care vinde către consumatori din România. Am adăugat-o eu în footerul demo-ului, pe toate paginile. Folosește doar imaginea oficială, descărcată de pe [anpc.ro/sal](https://anpc.ro/sal) (201 × 50 px, nemodificată), cu link spre `https://reclamatiisal.anpc.ro/`. Pe Shopify o urci în `assets/` și o pui în footer, vizibilă. Pictograma SOL nu mai e necesară: platforma europeană SOL a fost închisă pe 20 iulie 2025 (Regulamentul UE 2024/3228).
9. Politica de confidențialitate e cea generată de Shopify. Pagina din demo e un rezumat clar al ei și trimite la textul complet de pe site-ul tău.

## De verificat înainte să publici

- Datele firmei din footer, termeni și contact (Rupa Isac PFA, CUI RO49655500, Reg. Com. F29/149/2024, Str. Călușari 2, Ploiești) sunt luate din termenii de pe site-ul tău. Verifică-le.
- Demo-ul are `<meta name="robots" content="noindex">`, ca să nu concureze în Google cu site-ul real. **Scoate-l** când îl muți pe domeniul tău.
- `og.jpg` (1200 × 630) e poza care apare când trimiți linkul pe WhatsApp. În Shopify o pui la *Theme settings → Social media → Social sharing image*.
- `canonical` și `og:url` arată acum spre GitHub Pages. Pe Shopify le pune tema singură.

## Structura

```
_src/          conținutul fiecărei pagini
_build.py      lipește head-ul, meniul și footer-ul comune → *.html
assets/        site.css, site.js, GSAP, Lenis, favicon, img/ (WebP)
og.jpg         preview-ul pentru linkuri
```

După ce modifici ceva în `_src/`, rulezi `python3 _build.py`.

GSAP (cu toate pluginurile) e gratuit din 2025, inclusiv pentru uz comercial. Lenis are licența MIT.
