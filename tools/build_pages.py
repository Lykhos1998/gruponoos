#!/usr/bin/env python3
"""Genera las páginas HTML estáticas de Coorporativo Noos con header/footer compartidos."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])

PHONE_DISPLAY = "55 7100 4711"
PHONE_TEL = "+525571004711"
WA = "525523781229"
WA_DISPLAY = "55 2378 1229"
EMAIL = "ceo@gruponoos.mx"
EMAIL2 = "a.castaneda@gruponoos.mx"
IG = "https://www.instagram.com/gruponoos/"
FB = "https://www.facebook.com/gruponoos"
ADDR1 = "Blvd. Adolfo Ruiz Cortines 3720, Torre II, Piso 8, Col. Jardines del Pedregal, Alcaldía Álvaro Obregón, C.P. 01900, CDMX"
ADDR2 = "Saturnino Herrán 17, Col. San José Insurgentes, Alcaldía Benito Juárez, C.P. 03900, CDMX"

I = {
 "brain": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3h1V4z"/><path d="M15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3h-1V4z"/><path d="M10 9H8M14 9h2M10 15H8M14 15h2"/></svg>',
 "radar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12 18.5 5.5"/><circle cx="15.5" cy="9" r="1" fill="currentColor"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square"><path d="M4 12h15M13 6l6 6-6 6"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>',
 "building": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 21V4h10v17M14 9h6v12M2 21h20M7 8h1M10 8h1M7 12h1M10 12h1M7 16h1M10 16h1M17 13h1M17 17h1"/></svg>',
 "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 13l2-6h14l2 6v5H3z"/><path d="M3 13h18"/><circle cx="7" cy="16" r="1.4"/><circle cx="17" cy="16" r="1.4"/><path d="M5 18v2M19 18v2"/></svg>',
 "target": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/><path d="M12 1v4M12 19v4M1 12h4M19 12h4"/></svg>',
 "chart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-7"/><path d="M15 7h5v5"/></svg>',
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6h13l5 3-5 3H3z"/><path d="M8 12v4H4M8 16v4"/><circle cx="11" cy="9" r="1.2"/></svg>',
 "life": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="m5.6 5.6 3.6 3.6M14.8 14.8l3.6 3.6M18.4 5.6l-3.6 3.6M9.2 14.8l-3.6 3.6"/></svg>',
 "event": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="16"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="m9 15 2 2 4-4"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14"/><path d="m3 6 9 7 9-7"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.1 4.9 4.3.7.3 1.2.5 1.7.6.7.2 1.3.2 1.8.1.6-.1 1.7-.7 1.9-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.9 17.9L.2 24l6.3-1.7A11.8 11.8 0 0 0 24 12c0-3.2-1.2-6.1-3.6-8.4z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>',
}

NAV = [
 ("index.html", "Inicio"),
 ("nosotros.html", "Nosotros"),
 ("servicios.html", "Servicios"),
 ("capacitacion.html", "Capacitación"),
 ("tecnologia.html", "Tecnología"),
 ("equipamiento.html", "Equipamiento"),
]

import hashlib

def asset_v(path):
    """Huella corta del archivo: cambia cuando cambia el contenido, así el navegador baja la versión nueva."""
    return hashlib.sha1((pathlib.Path(__file__).resolve().parent.parent / path).read_bytes()).hexdigest()[:10]

import re
IMG_RE = re.compile(r'((?:\.\./)?)(img/|assets/img/)([\w./-]+\.(?:webp|png|jpe?g|svg))(?:\?v=\w+)?')

def version_imgs(text, css=False):
    """Agrega ?v=<huella> a cada imagen, para que un logo o foto nueva se vea sin borrar caché."""
    def rep(m):
        rel = ("assets/img/" + m.group(3)) if css else (m.group(2) + m.group(3))
        return f"{m.group(1)}{m.group(2)}{m.group(3)}?v={asset_v(rel)}"
    return IMG_RE.sub(rep, text)

_css = pathlib.Path(__file__).resolve().parent.parent / "assets/css/styles.css"
_css.write_text(version_imgs(_css.read_text(encoding="utf-8"), css=True), encoding="utf-8")

SITE = "https://coorporativonoos.vercel.app"

def head(title, desc, page):
    return f'''<!doctype html>
<html lang="es-MX" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#05080b">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:site_name" content="Coorporativo Noos">
<meta property="og:url" content="{SITE}/{"" if page == "index.html" else page.replace(".html", "")}">
<meta property="og:image" content="{SITE}/assets/img/og-noos.jpg">
<meta property="og:image:secure_url" content="{SITE}/assets/img/og-noos.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Logo Coorporativo Noos Gestión de Riesgos">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/assets/img/og-noos.jpg">
<meta property="og:locale" content="es_MX">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/icon-32.png">
<link rel="apple-touch-icon" href="assets/img/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Oswald:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css?v={asset_v("assets/css/styles.css")}">
</head>
<body>
<a class="sr-only" href="#main">Saltar al contenido</a>
'''

def header(page):
    links = "\n".join(
        f'      <a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a>' for h, t in NAV)
    solid = "" if page == "index.html" else ""
    return f'''<header class="site-header{solid}">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Coorporativo Noos, inicio">
      <img src="assets/img/logo-noos.webp" alt="" width="54" height="53">
      <span class="brand-text"><strong>Coorporativo Noos</strong><span>Gestión de Riesgos</span></span>
    </a>
    <button class="nav-toggle" aria-label="Abrir menú" aria-expanded="false" aria-controls="nav"><span></span></button>
    <nav class="nav" id="nav" aria-label="Principal">
{links}
      <a class="btn btn-primary" href="contacto.html"{" aria-current=\"page\"" if page == "contacto.html" else ""}>Cotizar</a>
    </nav>
  </div>
</header>
<main id="main">
'''

FOOTER = f'''</main>

<section class="cta-band">
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Hablemos</span>
      <h2>Su seguridad es nuestra <span class="hl">prioridad</span>.</h2>
      <p>Cuéntenos qué necesita proteger y le enviamos una propuesta a la medida.</p>
    </div>
    <div class="btn-row reveal" data-delay="1">
      <a class="btn btn-primary" href="contacto.html">Solicitar cotización {I["arrow"]}</a>
      <a class="btn btn-ghost" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I["wa"]} WhatsApp</a>
    </div>
  </div>
</section>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/img/logo-noos.webp" alt="Coorporativo Noos Gestión de Riesgos" width="130" height="127" loading="lazy">
        <p>Seguridad privada, protección personal, capacitación y logística con altos estándares de calidad y atención personalizada.</p>
        <div class="socials">
          <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{I["ig"]}</a>
          <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I["fb"]}</a>
          <a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{I["wa"]}</a>
        </div>
      </div>
      <div>
        <h4>Empresa</h4>
        <ul>
          <li><a href="nosotros.html">Nosotros</a></li>
          <li><a href="nosotros.html#permiso">Permiso oficial</a></li>
          <li><a href="nosotros.html#clientes">Clientes</a></li>
          <li><a href="contacto.html">Contacto</a></li>
        </ul>
      </div>
      <div>
        <h4>Servicios</h4>
        <ul>
          <li><a href="servicios.html#intramuros">Seguridad intramuros</a></li>
          <li><a href="servicios.html#escoltas">Escoltas</a></li>
          <li><a href="servicios.html#consultoria">Consultoría</a></li>
          <li><a href="capacitacion.html">Capacitación</a></li>
          <li><a href="tecnologia.html">Tecnología</a></li>
          <li><a href="servicios.html#eventos">Logística de eventos</a></li>
        </ul>
      </div>
      <div>
        <h4>Contacto</h4>
        <ul>
          <li><a href="tel:{PHONE_TEL}">Oficina: {PHONE_DISPLAY}</a></li>
          <li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp: {WA_DISPLAY}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Jardines del Pedregal, Álvaro Obregón, CDMX</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Coorporativo Noos Gestión de Riesgos. Todos los derechos reservados.</span>
      <span>Permiso SSC CDMX No. 0911-20 · Exp. 5248-20</span>
    </div>
  </div>
</footer>

<a class="wa-float" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{I["wa"]}</a>
<script src="assets/js/main.js?v={asset_v("assets/js/main.js")}" defer></script>
</body>
</html>
'''

def page_hero(crumb, eyebrow, title, lead, bg):
    return f'''<section class="page-hero">
  <div class="hero-bg"><img src="assets/img/{bg}" alt="" fetchpriority="high"></div>
  <div class="grid-overlay"></div>
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Inicio</a><span>/</span>{crumb}</div>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>
'''

def card(n, icon, title, text, href):
    return f'''      <a class="card reveal" href="{href}">
        <span class="card-num">{n:02d}</span>
        <span class="card-icon">{I[icon]}</span>
        <h3>{title}</h3>
        <p>{text}</p>
        <span class="link-arrow">Ver más {I["arrow"]}</span>
      </a>'''

CLIENTS = [
 ("inapesca", "INAPESCA", "Instituto Nacional de Pesca y Acuacultura", "Gobierno federal"),
 ("sedatu", "SEDATU", "Secretaría de Desarrollo Agrario, Territorial y Urbano", "Gobierno federal"),
 ("senasica", "SENASICA", "Servicio Nacional de Sanidad, Inocuidad y Calidad Agroalimentaria", "Gobierno federal"),
 ("aem", "AEM", "Agencia Espacial Mexicana", "Gobierno federal"),
 ("metro", "Metro CDMX", "Sistema de Transporte Colectivo", "Gobierno CDMX"),
 ("wandel", "Farmacéutica Wandel", "Industria farmacéutica", "Sector privado"),
 ("biomep", "BIOMEP", "Sector salud", "Sector privado"),
]

def logo_tile(slug, name, hidden=False):
    alt = "" if hidden else name
    return (f'<div class="logo-tile"{" aria-hidden=\"true\"" if hidden else ""}>'
            f'<img class="mono" src="assets/img/clientes/{slug}-mono.webp" alt="{alt}" loading="lazy">'
            f'<img class="color" src="assets/img/clientes/{slug}.webp" alt="" loading="lazy"></div>')

def logo_marquee(rev=False):
    items = CLIENTS[::-1] if rev else CLIENTS
    row = "".join(logo_tile(c[0], c[1], hidden=rev) for c in items)
    dup = "".join(logo_tile(c[0], c[1], hidden=True) for c in items)
    return f'    <div class="logo-marquee{" rev" if rev else ""}"><div class="logo-track">{row}{dup}</div></div>'

def client_cards():
    return "\n".join(
        f'''      <figure class="client-card reveal" data-delay="{i % 4}">
        {logo_tile(slug, name)}
        <figcaption><span class="sector">{sector}</span><strong>{name}</strong><small>{desc}</small></figcaption>
      </figure>''' for i, (slug, name, desc, sector) in enumerate(CLIENTS))

PROCESS = [
 ("Diseño", "Diagnóstico de riesgos y diseño de la estrategia a la medida."),
 ("Planeación", "Definimos personal, turnos, equipo, tecnología y protocolos."),
 ("Implementación", "Despliegue de elementos y sistemas con supervisión constante."),
 ("Seguimiento", "Reportes, supervisión en sitio y comunicación directa."),
 ("Mejora continua", "Evaluamos y actualizamos la estrategia de forma permanente."),
]

def process():
    s = "\n".join(f'''      <div class="step reveal" data-delay="{min(i,3)}"><div class="step-dot"><span>{i+1:02d}</span></div><h3>{t}</h3><p>{d}</p></div>''' for i, (t, d) in enumerate(PROCESS))
    return f'    <div class="process">\n{s}\n    </div>'

# ---------------------------------------------------------------- INICIO
index = head("Coorporativo Noos | Gestión de Riesgos y Seguridad Privada en CDMX",
  "Coorporativo Noos: servicio inteligente de seguridad privada. Elementos capacitados, tecnología y análisis de riesgos para prevenir incidentes. Intramuros, escoltas y consultoría en CDMX.", "index.html") + header("index.html") + f'''
<section class="hero">
  <div class="hero-bg"><img src="assets/img/equipo-noos.webp" alt="" fetchpriority="high"></div>
  <div class="grid-overlay"></div>
  <div class="wrap hero-inner">
    <div>
      <span class="eyebrow reveal">Servicio inteligente de seguridad</span>
      <h1 class="reveal" data-delay="1">Seguridad <span class="hl">inteligente</span> para lo que más importa.</h1>
      <p class="lead reveal" data-delay="2">Elementos capacitados que usan tecnología y análisis de riesgos para anticiparse a los incidentes, no solo para reaccionar ante ellos. Su seguridad es nuestra prioridad.</p>
      <div class="btn-row reveal" data-delay="3">
        <a class="btn btn-primary" href="contacto.html">Solicitar cotización {I["arrow"]}</a>
        <a class="btn btn-ghost" href="servicios.html">Ver servicios</a>
      </div>
      <div class="hero-meta reveal" data-delay="3">
        <span>Permiso Federal de Seguridad Privada</span><span>Elementos certificados</span><span>Tecnología aplicada</span>
      </div>
    </div>
    <div class="hero-badge">
      <span class="scan-ring"></span><span class="scan-ring r2"></span>
      <img src="assets/img/logo-noos.webp" alt="Escudo Coorporativo Noos Gestión de Riesgos" width="1153" height="1130">
    </div>
  </div>
</section>

<section class="stats" aria-label="Coorporativo Noos en cifras">
  <div class="stat reveal"><strong><em>SSC</em></strong><span>Permiso oficial vigente para prestar servicios de seguridad privada en CDMX</span></div>
  <div class="stat reveal" data-delay="1"><strong><span data-count="100">100</span><em>%</em></strong><span>De satisfacción de nuestros clientes</span></div>
  <div class="stat reveal" data-delay="2"><strong><span data-count="2">2</span></strong><span>Modalidades autorizadas por la SSC: protección personal y vigilancia de bienes</span></div>
  <div class="stat reveal" data-delay="3"><strong><span data-count="7">7</span><em>+</em></strong><span>Instituciones públicas y empresas que confían en nosotros</span></div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center">
      <span class="eyebrow reveal">Nuestro enfoque</span>
      <h2 class="reveal">Seguridad que se <span class="hl">anticipa</span></h2>
      <p class="lead reveal" data-delay="1" style="margin:0 auto">Reducir el riesgo exige criterio, información y las herramientas correctas. Por eso nuestro modelo se apoya en tres pilares.</p>
    </div>
    <div class="pillars">
      <article class="pillar reveal">
        <span class="pillar-icon">{I["brain"]}</span>
        <span class="pillar-num">01</span>
        <h3>Personas preparadas</h3>
        <p>Elementos seleccionados y capacitados para observar, comunicar y tomar buenas decisiones bajo presión.</p>
      </article>
      <article class="pillar reveal" data-delay="1">
        <span class="pillar-icon">{I["camera"]}</span>
        <span class="pillar-num">02</span>
        <h3>Tecnología aplicada</h3>
        <p>Videovigilancia, lectura de placas, radiocomunicación y centros de control que amplían lo que un elemento puede ver.</p>
      </article>
      <article class="pillar reveal" data-delay="2">
        <span class="pillar-icon">{I["radar"]}</span>
        <span class="pillar-num">03</span>
        <h3>Análisis de riesgos</h3>
        <p>Diagnosticamos cada sitio antes de operar y actualizamos la estrategia con lo que registramos día a día.</p>
      </article>
    </div>

    <div class="compare reveal">
      <div class="compare-col old">
        <span class="compare-tag">Enfoque tradicional</span>
        <ul>
          <li>Reacciona cuando el incidente ya ocurrió.</li>
          <li>Depende de la presencia y la fuerza física.</li>
          <li>Vigilancia pasiva, sin información.</li>
          <li>Poca comunicación con el cliente.</li>
        </ul>
      </div>
      <div class="compare-vs" aria-hidden="true">VS</div>
      <div class="compare-col new">
        <span class="compare-tag">Seguridad inteligente Noos</span>
        <ul>
          <li>Previene: identifica riesgos antes de que escalen.</li>
          <li>Depende del criterio y la capacitación del elemento.</li>
          <li>Vigilancia apoyada en tecnología.</li>
          <li>Supervisión, reportes y seguimiento constante.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal">
        <span class="eyebrow">Servicios</span>
        <h2>Soluciones que reducen el riesgo</h2>
      </div>
      <p class="reveal" data-delay="1">Un equipo interdisciplinario, con experiencia en el sector público y privado, que piensa cada solución desde una óptica estratégica: del análisis a la implementación, la evaluación y la actualización.</p>
    </div>
    <div class="cards">
{card(1,"building","Seguridad intramuros","Resguardo preventivo de edificios, plazas e instalaciones de gobierno, con protocolos, control de accesos y reportes.","servicios.html#intramuros")}
{card(2,"car","Escoltas y protección personal","Protección ejecutiva basada en análisis de rutas y planeación, con licencia de portación incluida y vehículo escolta.","servicios.html#escoltas")}
{card(3,"chart","Consultoría y estudios de seguridad","Estrategias con enfoque organizacional: análisis de riesgos, protocolos y mejora continua.","servicios.html#consultoria")}
{card(4,"target","Centro de capacitación","Formación integral: prevención, protocolos, uso de tecnología, defensa personal y tiro.","capacitacion.html")}
{card(5,"camera","Tecnología y monitoreo","Videovigilancia inteligente, lectura de placas (LPR), centros de control C4i/C5i y ciberseguridad.","tecnologia.html")}
{card(6,"event","Logística de grandes eventos","Diseño, planeación y ejecución logística de eventos y producciones a gran escala.","servicios.html#eventos")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-media frame reveal">
      <img src="assets/img/escolta-vehiculo.webp" alt="Escolta de Coorporativo Noos junto a vehículo escolta" loading="lazy" width="1280" height="853">
      <span class="media-tag">Protección ejecutiva</span>
    </div>
    <div class="reveal" data-delay="1">
      <span class="eyebrow">¿Por qué Noos?</span>
      <h2>Gente <span class="hl">preparada</span>, con herramientas tecnológicas</h2>
      <p class="lead">Nuestro valor no está en la fuerza, sino en el criterio. Seleccionamos y capacitamos elementos capaces de observar, analizar y usar la tecnología para disminuir el riesgo de su organización.</p>
      <ul class="checklist">
        <li>Elementos capacitados en prevención, protocolos y atención a incidentes.</li>
        <li>Uso de videovigilancia, radiocomunicación y reportes para tomar mejores decisiones.</li>
        <li>Análisis de riesgos antes de diseñar cada servicio.</li>
        <li>Supervisión constante y comunicación directa con su equipo.</li>
      </ul>
      <p style="margin-top:28px"><a class="link-arrow" href="nosotros.html">Conozca más de nosotros {I["arrow"]}</a></p>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head center">
      <span class="eyebrow reveal">Metodología</span>
      <h2 class="reveal">Estrategias con enfoque organizacional</h2>
    </div>
{process()}
  </div>
</section>

<section class="section" aria-label="Clientes">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal">
        <span class="eyebrow">Experiencia</span>
        <h2>Confían en nosotros</h2>
      </div>
      <p class="reveal" data-delay="1">Hemos dado servicio a dependencias de gobierno federal y local, y a empresas del sector privado.</p>
    </div>
  </div>
  <div class="logo-wall reveal">
{logo_marquee()}
{logo_marquee(rev=True)}
  </div>
  <div class="wrap">
    <div class="sector-strip reveal">
      <span><strong>4</strong> dependencias federales</span>
      <span><strong>1</strong> organismo de la CDMX</span>
      <span><strong>2</strong> empresas privadas</span>
      <a class="link-arrow" href="nosotros.html#clientes">Ver todos {I["arrow"]}</a>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap quote reveal">
    <blockquote>La mejor amenaza es la que nunca llega a ocurrir.</blockquote>
    <cite>Coorporativo Noos · Gestión de riesgos</cite>
  </div>
</section>
''' + FOOTER

# ---------------------------------------------------------------- NOSOTROS
nosotros = head("Nosotros | Coorporativo Noos Gestión de Riesgos",
  "Conozca a Coorporativo Noos: servicio inteligente de seguridad privada con permiso oficial, equipo interdisciplinario, tecnología y socios estratégicos en capacitación.", "nosotros.html") + header("nosotros.html") + page_hero(
  "Nosotros", "Quiénes somos", 'Un servicio <span class="hl">inteligente</span> de seguridad',
  "Integramos personas preparadas, tecnología y análisis de riesgos para proteger a su organización con criterio, no solo con presencia.",
  "equipo-noos.webp") + f'''
<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow">Perfil</span>
      <h2>Creamos soluciones <span class="hl">integrales</span></h2>
      <p class="lead">Somos una empresa de vanguardia dedicada a CREAR soluciones integrales para que su organización cumpla sus objetivos, con altos estándares de calidad y atención personalizada.</p>
      <p>Contamos con un equipo interdisciplinario, altamente capacitado en todos los temas de la seguridad y con amplia experiencia en el sector público y privado. Eso nos permite pensar cada solución desde una óptica estratégica y especializada, que abarca el análisis, la implementación, la evaluación y la actualización de la estrategia que su organización necesita.</p>
    </div>
    <div class="split-media reveal" data-delay="1">
      <img class="frame" src="assets/img/guardias-estacionamiento.webp" alt="Elementos de Coorporativo Noos con uniforme oficial en estacionamiento" loading="lazy" width="1280" height="853">
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal"><span class="eyebrow">Áreas de negocio</span><h2>Dos divisiones, un mismo estándar</h2></div>
      <p class="reveal" data-delay="1">Estrategias de seguridad con enfoque organizacional: diseño, planeación, implementación, seguimiento y mejora continua.</p>
    </div>
    <div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))">
{card(1,"shield","Elementos de seguridad intramuros y escoltas","Guardias para edificios e instalaciones, y protección personal con escoltas profesionales.","servicios.html")}
{card(2,"life","Centro de capacitación y consultoría","Capacitación integral, consultoría en seguridad y protección civil para su organización.","capacitacion.html")}
    </div>
  </div>
</section>

<section class="section" id="permiso">
  <div class="wrap">
    <div class="credential reveal">
      <img src="assets/img/logo-noos.webp" alt="" loading="lazy">
      <div>
        <span class="eyebrow">Permiso oficial</span>
        <h2 style="font-size:clamp(1.6rem,3.4vw,2.4rem)">Autorizados por la Secretaría de Seguridad Ciudadana de la CDMX</h2>
        <p>Permiso para prestar servicios de seguridad privada, otorgado por la Dirección General de Seguridad Privada y Colaboración Interinstitucional, en las modalidades de <strong>I. Seguridad y protección personal</strong> y <strong>II. Vigilancia y protección de bienes</strong>.</p>
        <dl>
          <div><dt>Permiso</dt><dd>0911-20</dd></div>
          <div><dt>Expediente</dt><dd>5248-20</dd></div>
          <div><dt>Estatus</dt><dd class="hl">Vigente · Revalidado</dd></div>
        </dl>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal"><span class="eyebrow">Socios estratégicos</span><h2>Aliados que nos hacen más fuertes</h2></div>
      <p class="reveal" data-delay="1">Trabajamos con especialistas reconocidos para que la capacitación de nuestros elementos sea integral.</p>
    </div>
    <div class="people">
      <div class="person reveal"><span class="role">Defensa personal</span><h3>Asociación Mexicana de Krav Magá</h3><ul><li>Método israelí de defensa personal, enfocado en el control de situaciones de riesgo.</li><li>Dirigido a elementos de seguridad privada, escoltas y custodios.</li></ul></div>
      <div class="person reveal" data-delay="1"><span class="role">Tiro</span><h3>Professional Shooter</h3><ul><li>Entrenamiento de tiro defensivo y manejo seguro de armas.</li><li>Prácticas en campo y simulador de tiro virtual.</li></ul></div>
      <div class="person reveal" data-delay="2"><span class="role">Capacitación integral</span><h3>Yonhathan Achury</h3><ul><li>Aliado estratégico para la capacitación integral de elementos de seguridad.</li></ul></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split reverse">
    <div class="split-media reveal">
      <img class="frame" src="assets/img/eventos.webp" alt="Evento organizado por el equipo de Coorporativo Noos" loading="lazy" style="aspect-ratio:4/3;object-fit:cover">
    </div>
    <div class="reveal" data-delay="1">
      <span class="eyebrow">Nuestros logros</span>
      <h2>Resultados que <span class="hl">hablan</span></h2>
      <ul class="checklist">
        <li>Incremento en ventas de los clientes atendidos de entre 15&nbsp;% y 25&nbsp;%.</li>
        <li>100&nbsp;% de satisfacción de nuestros clientes.</li>
        <li>Nuestro líder de proyectos recibió el premio al mejor organizador de eventos a nivel nacional de la revista <em>Convenciones</em> (2017).</li>
        <li>Nominación a liderazgo por excelencia a nivel nacional, HEEL (2019).</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-alt" id="clientes">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal"><span class="eyebrow">Experiencia</span><h2>Nuestros principales clientes</h2></div>
      <p class="reveal" data-delay="1">Dependencias de gobierno y empresas privadas que han confiado su seguridad a nuestro equipo.</p>
    </div>
    <div class="client-cards">
{client_cards()}
      <a class="client-card client-cta reveal" data-delay="3" href="contacto.html">
        <div class="logo-tile"><img class="mono" src="assets/img/logo-noos.webp" alt="" loading="lazy"><img class="color" src="assets/img/logo-noos.webp" alt="" loading="lazy"></div>
        <span class="sector">Próximo cliente</span><strong>Su empresa aquí</strong><small>Solicite una propuesta de seguridad a la medida. <span class="link-arrow">Cotizar {I["arrow"]}</span></small>
      </a>
    </div>
  </div>
</section>
''' + FOOTER

# ---------------------------------------------------------------- SERVICIOS
def sblock(id_, n, title, lead, bullets, tags, media, reverse=False):
    lis = "\n".join(f"          <li>{b}</li>" for b in bullets)
    tg = "".join(f'<span class="tag">{t}</span>' for t in tags)
    return f'''    <article class="service-block{" reverse" if reverse else ""}" id="{id_}">
      <div class="split-media reveal">{media}</div>
      <div class="reveal" data-delay="1">
        <div class="service-index">{n:02d}</div>
        <h2 style="font-size:clamp(1.8rem,3.6vw,2.8rem)">{title}</h2>
        <p class="lead">{lead}</p>
        <ul class="checklist">
{lis}
        </ul>
        <div class="tags">{tg}</div>
      </div>
    </article>'''

def img(src, alt):
    return f'<img class="frame" src="assets/img/{src}" alt="{alt}" loading="lazy">'
PH = '<div class="ph frame"><img src="assets/img/logo-noos.webp" alt="" loading="lazy"></div>'

servicios = head("Servicios | Coorporativo Noos Gestión de Riesgos",
  "Servicios de seguridad inteligente en CDMX: intramuros, escoltas con licencia de portación, consultoría y análisis de riesgos, protección civil y logística de eventos.", "servicios.html") + header("servicios.html") + page_hero(
  "Servicios", "Lo que hacemos", 'Seguridad <span class="hl">inteligente</span> a la medida',
  "Desde el resguardo de un edificio hasta la protección personal de ejecutivos: diseñamos, planeamos e implementamos la estrategia que su organización necesita.",
  "escolta-vehiculo.webp") + f'''
<section class="section" style="padding-top:clamp(24px,4vw,48px)">
  <div class="wrap">
{sblock("intramuros",1,"Seguridad intramuros","Resguardo profesional de edificios, corporativos, plazas e instalaciones de gobierno, con y sin arma.",
 ["Guardias intramuros para oficinas, edificios e instalaciones de gobierno.","Control de accesos, rondines y bitácoras.","Servicio con y sin arma, según el nivel de riesgo.","Supervisión en sitio y reportes periódicos."],
 ["Vigilancia","Protección de bienes","Control de accesos"], img("guardias-estacionamiento.webp","Guardias de Coorporativo Noos en resguardo de estacionamiento"))}
{sblock("escoltas",2,"Escoltas y protección personal","Escoltas profesionales con licencia de portación incluida, para ejecutivos, funcionarios y sus familias.",
 ["Escoltas con licencia de portación de arma incluida.","Vehículo escolta y traslados seguros.","Análisis de rutas y protocolos de protección.","Personal capacitado en prevención, manejo de crisis, defensa personal y tiro."],
 ["Protección ejecutiva","Vehículo escolta","Traslados"], img("escolta-vehiculo.webp","Escolta de Coorporativo Noos con vehículo escolta"), True)}
{sblock("consultoria",3,"Consultoría y estudios de seguridad","Estrategias de seguridad con enfoque organizacional, pensadas desde una óptica estratégica y especializada.",
 ["Análisis y diagnóstico de riesgos.","Diseño de protocolos y planes de seguridad.","Implementación, evaluación y actualización de la estrategia.","Seguimiento y mejora continua."],
 ["Análisis de riesgos","Protocolos","Mejora continua"], img("atencion-cliente.webp","Elemento de Coorporativo Noos entregando reporte a un cliente"))}
{sblock("proteccion-civil",4,"Protección civil","Consultoría y capacitación en protección civil para que su organización esté preparada ante cualquier emergencia.",
 ["Asesoría en programas internos de protección civil.","Capacitación de brigadas.","Simulacros y planes de respuesta a emergencias."],
 ["Brigadas","Simulacros","Prevención"], img("capacitacion-aula.webp","Sesión de capacitación con elementos de Coorporativo Noos"), True)}
{sblock("eventos",5,"Producciones integrales y logística de eventos","Diseñamos, planeamos e implementamos grandes eventos para su organización. Nuestro personal suma juventud y experiencia en la organización de eventos a gran escala.",
 ["Diseño, planificación y ejecución logística de grandes eventos.","Seguridad para eventos, convenciones y conferencias.","Liderados por un organizador de eventos premiado a nivel nacional."],
 ["Logística","Convenciones","Eventos a gran escala"], img("eventos.webp","Conferencia nacional organizada por el equipo de Coorporativo Noos"))}
  </div>
</section>
''' + FOOTER

# ---------------------------------------------------------------- CAPACITACIÓN
capacitacion = head("Centro de Capacitación | Coorporativo Noos",
  "Centro de capacitación de Coorporativo Noos: prevención, protocolos, uso de tecnología, defensa personal (Krav Magá) y tiro para elementos de seguridad y escoltas.", "capacitacion.html") + header("capacitacion.html") + page_hero(
  "Capacitación", "Centro de capacitación", 'Elementos <span class="hl">preparados</span> para prevenir',
  "Formamos elementos que piensan antes de actuar: prevención, protocolos, uso de tecnología, defensa personal y tiro.",
  "krav-panoramica.webp") + f'''
<section class="section">
  <div class="wrap split">
    <div class="split-media reveal">
      <img class="frame" src="assets/img/krav-clase.webp" alt="Instructor de Krav Magá demostrando defensa con arma ante un grupo de elementos" loading="lazy" style="aspect-ratio:4/5;object-fit:cover">
      <span class="media-tag">Defensa personal</span>
    </div>
    <div class="reveal" data-delay="1">
      <span class="eyebrow">Krav Magá israelí</span>
      <h2>Defensa personal con <span class="hl">criterio</span></h2>
      <p class="lead">Krav Magá israelí aplicado a la seguridad privada: el objetivo es controlar la situación y proteger a las personas con el menor riesgo posible.</p>
      <ul class="checklist">
        <li>Defensa ante agresiones con y sin arma.</li>
        <li>Control y desescalamiento de situaciones de riesgo.</li>
        <li>Respuesta bajo estrés en escenarios reales.</li>
        <li>Avalado por la Asociación Mexicana de Krav Magá.</li>
      </ul>
    </div>
  </div>
</section>


<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal"><span class="eyebrow">En campo</span><h2>Entrenamiento <span class="hl">real</span></h2></div>
      <p class="reveal" data-delay="1">Prácticas de tiro en campo, defensa personal en tatami y formación en aula. Así se preparan nuestros elementos.</p>
    </div>
    <div class="gallery">
      <figure class="g-wide reveal"><img src="assets/img/krav-panoramica.webp" alt="Práctica grupal de Krav Magá con defensa ante arma blanca" loading="lazy"><figcaption>Krav Magá · Asociación Mexicana de Krav Magá</figcaption></figure>
      <figure class="g-tall reveal" data-delay="1"><img src="assets/img/tiro-instruccion.webp" alt="Instructor dando indicaciones en campo de tiro" loading="lazy"><figcaption>Instrucción de tiro</figcaption></figure>
      <figure class="g-tall reveal" data-delay="2"><img src="assets/img/tiro-escopeta.webp" alt="Práctica de tiro con escopeta en campo" loading="lazy"><figcaption>Tiro con arma larga</figcaption></figure>
      <figure class="reveal"><img src="assets/img/tiro-blanco.webp" alt="Blanco de tiro con impactos agrupados" loading="lazy"><figcaption>Precisión</figcaption></figure>
      <figure class="reveal" data-delay="1"><img src="assets/img/tiro-practica.webp" alt="Ejercicio táctico de control en equipo" loading="lazy"><figcaption>Ejercicio táctico</figcaption></figure>
      <figure class="g-wide reveal"><img src="assets/img/capacitacion-aula.webp" alt="Elementos de Coorporativo Noos en sesión de capacitación en aula" loading="lazy"><figcaption>Formación en aula</figcaption></figure>
      <figure class="g-wide reveal" data-delay="1"><img src="assets/img/equipo-noos.webp" alt="Elementos de Coorporativo Noos formados con uniforme oficial" loading="lazy"><figcaption>Elementos Coorporativo Noos</figcaption></figure>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal"><span class="eyebrow">Aliados</span><h2>Formados por los mejores</h2></div>
      <p class="reveal" data-delay="1">Nuestros programas los imparten aliados especializados en defensa personal, tiro y capacitación integral.</p>
    </div>
    <div class="people">
      <div class="person reveal"><span class="role">Defensa personal</span><h3>Asociación Mexicana de Krav Magá</h3>
        <ul><li>Método israelí de defensa personal, enfocado en el control de situaciones de riesgo.</li><li>Entrenamiento para elementos de seguridad privada, escoltas y custodios.</li></ul></div>
      <div class="person reveal" data-delay="1"><span class="role">Tiro defensivo</span><h3>Professional Shooter</h3>
        <ul><li>Prácticas de tiro en campo.</li><li>Manejo seguro de armas.</li><li>Simulador de tiro virtual.</li></ul></div>
      <div class="person reveal" data-delay="2"><span class="role">Aliado estratégico</span><h3>Yonhathan Achury</h3>
        <ul><li>Capacitación integral de elementos de seguridad.</li></ul></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center">
      <span class="eyebrow reveal">Programas</span>
      <h2 class="reveal">¿Qué aprenden nuestros elementos?</h2>
    </div>
    <div class="cards">
{card(1,"shield","Defensa personal","Krav Magá israelí aplicado a la seguridad privada, escoltas y custodios.","contacto.html")}
{card(2,"target","Tiro y manejo de armas","Tiro defensivo en campo, simulador de tiro virtual y universidad virtual.","contacto.html")}
{card(3,"car","Protección ejecutiva","Protocolos de escolta, traslados seguros y análisis de rutas.","contacto.html")}
{card(4,"building","Seguridad intramuros","Control de accesos, rondines, bitácoras y atención a incidentes.","contacto.html")}
{card(5,"life","Protección civil","Formación de brigadas, primeros auxilios y respuesta a emergencias.","contacto.html")}
{card(6,"chart","Consultoría","Capacitación a la medida para los equipos de seguridad de su empresa.","contacto.html")}
    </div>
  </div>
</section>
''' + FOOTER

# ---------------------------------------------------------------- TECNOLOGÍA
def techrow(img_, alt, eyebrow, title, items, reverse=False):
    lis = "\n".join(f"          <li>{x}</li>" for x in items)
    return f'''    <div class="tech-row{" reverse" if reverse else ""} reveal">
      <div class="media"><img src="assets/img/{img_}" alt="{alt}" loading="lazy"></div>
      <div class="body">
        <span class="eyebrow">{eyebrow}</span>
        <h2 style="font-size:clamp(1.6rem,3vw,2.3rem)">{title}</h2>
        <ul class="checklist">
{lis}
        </ul>
      </div>
    </div>'''

tecnologia = head("Tecnología | Coorporativo Noos Gestión de Riesgos",
  "Videovigilancia inteligente, arcos LPR, centros de control C4i y C5i, ciberseguridad, seguridad penitenciaria y patrullas inteligentes.", "tecnologia.html") + header("tecnologia.html") + page_hero(
  "Tecnología", "Tecnología", 'Tecnología que <span class="hl">multiplica</span> la vigilancia',
  "Integramos tecnología de punta a nuestras estrategias de seguridad: videovigilancia inteligente, centros de control y patrullas conectadas.",
  "tec-control.webp") + f'''
<section class="section">
  <div class="wrap">
{techrow("tec-cctv.webp","Cámara domo de videovigilancia","Videovigilancia e inteligencia","Monitoreo inteligente",
 ["CCTV con videovigilancia inteligente.","Arcos carreteros con lectura de placas (LPR).","Autopista digital.","Inteligencia.","Centros de control C4i y C5i.","Ciberseguridad."])}
{techrow("tec-control.webp","Operador en centro de control con múltiples monitores","Sistemas penitenciarios","Seguridad en prisiones",
 ["Centro de control.","Seguridad perimetral.","Detección de objetos.","Sistemas de intercomunicación."], True)}
{techrow("tec-patrulla.webp","Torreta de patrulla encendida","Unidades conectadas","Patrullas inteligentes",
 ["Control 360° con cámaras fijas y domo.","Grabación local y remota.","Cámaras LPR (lectura de placas)."])}
  </div>
</section>
''' + FOOTER

# ---------------------------------------------------------------- EQUIPAMIENTO
def gear(src, title, text):
    return f'''      <div class="gear reveal"><div class="gear-img"><img src="assets/img/{src}" alt="{title}" loading="lazy"></div><h3>{title}</h3><p>{text}</p></div>'''

equipamiento = head("Equipamiento y Unidades | Coorporativo Noos",
  "Uniformes tácticos, equipamiento 5.11, chalecos antibalas nivel III y IIIA, casco balístico y unidades de Coorporativo Noos.", "equipamiento.html") + header("equipamiento.html") + page_hero(
  "Equipamiento", "Equipamiento", 'Equipo <span class="hl">profesional</span> en cada servicio',
  "Uniforme profesional, equipo de protección y unidades propias: herramientas para que nuestros elementos trabajen de forma segura y eficiente.",
  "guardias-estacionamiento.webp") + f'''

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal"><span class="eyebrow">Uniforme oficial</span><h2>Identidad <span class="hl">Noos</span></h2></div>
      <p class="reveal" data-delay="1">Chamarra táctica negra con escudos Coorporativo Noos, pantalón cargo verde olivo, fornitura completa, gorra y botas tácticas. También contamos con uniforme azul marino para servicios intramuros.</p>
    </div>
    <div class="uniform">
      <figure class="reveal"><img src="assets/img/uniforme-frente.webp" alt="Uniforme Coorporativo Noos, vista frontal" loading="lazy"><figcaption>Frente</figcaption></figure>
      <figure class="reveal" data-delay="1"><img src="assets/img/uniforme-espalda.webp" alt="Uniforme Coorporativo Noos, vista posterior con leyenda Seguridad Privada" loading="lazy"><figcaption>Espalda</figcaption></figure>
      <figure class="u-wide reveal" data-delay="2"><img src="assets/img/uniforme-perfil.webp" alt="Uniforme Coorporativo Noos, vistas laterales" loading="lazy"><figcaption>Perfiles</figcaption></figure>
    </div>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div class="reveal"><span class="eyebrow">Uniforme táctico</span><h2>Imagen profesional, desempeño táctico</h2></div>
      <p class="reveal" data-delay="1">Equipo de marcas líderes en el sector táctico, como 5.11 Tactical, o equivalentes, para mayor comodidad, resistencia y presencia.</p>
    </div>
    <div class="gear-grid">
{gear("eq-camisola.webp","Camisola táctica","5.11 Fast-Tac o similar.")}
{gear("eq-chamarra.webp","Chamarra táctica","5.11 Horn Jacket o similar.")}
{gear("eq-pantalon.webp","Pantalón táctico","5.11 Fast-Tac o similar.")}
{gear("eq-botas.webp","Botas Tactical Gear","5.11 Speed 3.0 o similar.")}
{gear("eq-fornitura.webp","Fornitura táctica","5.11 o similar.")}
{gear("eq-chaleco-tactico.webp","Chaleco antibalas","Nivel III, estándar israelí.")}
{gear("eq-chaleco-antibalas.webp","Chaleco antibalas discreto","Para uso bajo la camisa.")}
{gear("eq-casco.webp","Casco balístico MICH","Aramida, nivel IIIA, norma NIJ (9 mm y .44 Magnum).")}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap split">
    <div class="split-media frame reveal">
      <img src="assets/img/escolta-vehiculo.webp" alt="Vehículo escolta de Coorporativo Noos" loading="lazy">
      <span class="media-tag">Vehículo escolta</span>
    </div>
    <div class="reveal" data-delay="1">
      <span class="eyebrow">Unidades</span>
      <h2>Unidades propias, <span class="hl">listas</span> para operar</h2>
      <p class="lead">Contamos con vehículos rotulados y vehículos escolta para supervisión, traslados y protección ejecutiva.</p>
      <ul class="checklist">
        <li>Vehículos escolta para protección personal.</li>
        <li>Unidades de supervisión de servicios.</li>
        <li>Opción de patrullas inteligentes con cámaras y grabación remota.</li>
      </ul>
      <p style="margin-top:28px"><a class="link-arrow" href="tecnologia.html">Ver tecnología {I["arrow"]}</a></p>
    </div>
  </div>
</section>
''' + FOOTER

# ---------------------------------------------------------------- CONTACTO
contacto = head("Contacto | Coorporativo Noos Gestión de Riesgos",
  "Solicite una cotización de seguridad privada, escoltas o capacitación. Oficinas en Jardines del Pedregal, CDMX.", "contacto.html") + header("contacto.html") + page_hero(
  "Contacto", "Contacto", 'Solicite su <span class="hl">cotización</span>',
  "Cuéntenos qué necesita proteger. Le respondemos a la brevedad con una propuesta a la medida.",
  "tec-cctv.webp") + f'''
<section class="section">
  <div class="wrap contact-grid">
    <div class="reveal">
      <span class="eyebrow">Datos de contacto</span>
      <h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem)">Estamos para servirle</h2>
      <ul class="contact-list">
        <li><span class="ic">{I["phone"]}</span><div><small>Oficina</small><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div></li>
        <li><span class="ic">{I["wa"]}</span><div><small>WhatsApp</small><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{WA_DISPLAY}</a></div></li>
        <li><span class="ic">{I["mail"]}</span><div><small>Correo</small><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:{EMAIL2}">{EMAIL2}</a></div></li>
        <li><span class="ic">{I["pin"]}</span><div><small>Oficina corporativa</small><address>{ADDR1}</address></div></li>
        <li><span class="ic">{I["pin"]}</span><div><small>Oficina Benito Juárez</small><address>{ADDR2}</address></div></li>
      </ul>
      <iframe class="map" title="Ubicación de Coorporativo Noos" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
        src="https://www.google.com/maps?q=Blvd.+Adolfo+Ruiz+Cortines+3720,+Jardines+del+Pedregal,+01900+CDMX&output=embed"></iframe>
    </div>
    <form class="form reveal" id="contact-form" data-delay="1" novalidate>
      <span class="eyebrow">Formulario</span>
      <h3 style="margin-bottom:24px">Cuéntenos de su proyecto</h3>
      <div class="form-row">
        <div class="field"><label for="f-nombre">Nombre *</label><input id="f-nombre" name="nombre" required autocomplete="name"></div>
        <div class="field"><label for="f-empresa">Empresa</label><input id="f-empresa" name="empresa" autocomplete="organization"></div>
      </div>
      <div class="form-row">
        <div class="field"><label for="f-tel">Teléfono *</label><input id="f-tel" name="telefono" type="tel" required autocomplete="tel"></div>
        <div class="field"><label for="f-correo">Correo</label><input id="f-correo" name="correo" type="email" autocomplete="email"></div>
      </div>
      <div class="field"><label for="f-servicio">Servicio de interés *</label>
        <select id="f-servicio" name="servicio" required>
          <option value="">Seleccione una opción</option>
          <option>Seguridad intramuros</option>
          <option>Escoltas y protección personal</option>
          <option>Consultoría y estudios de seguridad</option>
          <option>Capacitación</option>
          <option>Protección civil</option>
          <option>Tecnología y monitoreo</option>
          <option>Logística de eventos</option>
          <option>Otro</option>
        </select>
      </div>
      <div class="field"><label for="f-msg">Mensaje *</label><textarea id="f-msg" name="mensaje" required placeholder="¿Qué necesita proteger? ¿Dónde? ¿Cuántos elementos y en qué horario?"></textarea></div>
      <button class="btn btn-primary" type="submit" style="width:100%">{I["wa"]} Enviar por WhatsApp</button>
      <p class="form-note">Al enviar se abrirá WhatsApp con su mensaje listo. Sus datos se usan solo para atender su solicitud.</p>
    </form>
  </div>
</section>
''' + FOOTER

pages = {"index.html": index, "nosotros.html": nosotros, "servicios.html": servicios,
         "capacitacion.html": capacitacion, "tecnologia.html": tecnologia,
         "equipamiento.html": equipamiento, "contacto.html": contacto}
for name, html in pages.items():
    (OUT / name).write_text(version_imgs(html), encoding="utf-8")
    print("ok", name, len(html))
