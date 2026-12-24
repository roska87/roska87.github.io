"""Genera index.html (español) y en.html (inglés) desde los mismos datos.

Uso, desde la raíz del repo:  python3 tools/generar.py
Editá APPS o TEXTOS acá y volvé a generar; no edites los HTML a mano.
Si cambian las apps, actualizá también el README de perfil (repo roska87/roska87).
"""
import os
from html import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

APPS = [
    dict(clave='runwave', nombre='Runwave',
         tiendas=[('App Store', 'https://apps.apple.com/app/id6836935765'),
                  ('Google Play', 'https://play.google.com/store/apps/details?id=com.arostkier.runwave')],
         es=dict(desc='Entrenamientos de running estructurados, del teléfono al reloj.',
                 plat='iPhone · iPad · Apple Watch · Android',
                 soporte='https://roska87.github.io/runwave-legal/soporte.html',
                 privacidad='https://roska87.github.io/runwave-legal/privacidad.html'),
         en=dict(desc='Structured running workouts, from your phone to your watch.',
                 plat='iPhone · iPad · Apple Watch · Android',
                 soporte='https://roska87.github.io/runwave-legal/support.html',
                 privacidad='https://roska87.github.io/runwave-legal/privacy.html')),
    dict(clave='crisol', nombre='Crisol',
         tiendas=[('App Store', 'https://apps.apple.com/app/id6824268248')],
         es=dict(desc='Finanzas personales: lo que tenés disponible hoy, lo comprometido en tarjetas y lo que viene.',
                 plat='iPhone',
                 soporte='https://roska87.github.io/crisol-legal/soporte.html',
                 privacidad='https://roska87.github.io/crisol-legal/privacidad.html'),
         en=dict(desc="Personal finances: what you have available today, what's committed on your cards, and what's coming.",
                 plat='iPhone',
                 soporte='https://roska87.github.io/crisol-legal/support.html',
                 privacidad='https://roska87.github.io/crisol-legal/privacy.html')),
    dict(clave='incide', nombre='Incide',
         tiendas=[('App Store', 'https://apps.apple.com/uy/app/id6822997542'),
                  ('Google Play', 'https://play.google.com/store/apps/details?id=uy.mapaseguro.app')],
         es=dict(desc='Mapa colaborativo de incidentes, hecho por la gente.',
                 plat='iPhone · Android',
                 soporte='https://incide-uy.github.io/',
                 privacidad='https://incide-uy.github.io/privacidad.html'),
         en=dict(desc='A crowd-sourced map of incidents, made by people. In Spanish.',
                 plat='iPhone · Android',
                 soporte='https://incide-uy.github.io/',
                 privacidad='https://incide-uy.github.io/privacidad.html', hreflang='es')),
]

TEXTOS = {
    'es': dict(archivo='index.html', idioma_nav='Idioma',
               description='Ari Rostkier: hago software, y no solo software. Apps publicadas y contacto.',
               saludo='Hola, soy', lema='Hago software, y no solo software. La mayoría funciona.',
               apps='Apps publicadas', tienda_vh='{n}: ', soporte='Soporte', privacidad='Privacidad',
               de=' de {n}', contacto='Contacto',
               nota='¿Necesitás ayuda con una app? Usá el enlace «Soporte» de esa app, más arriba.',
               correo='Correo'),
    'en': dict(archivo='en.html', idioma_nav='Language',
               description='Ari Rostkier: I make software, and not only software. Published apps and contact.',
               saludo="Hi, I'm", lema='I make software, and not only software. Most of it works.',
               apps='Published apps', tienda_vh='{n}: ', soporte='Support', privacidad='Privacy',
               de=' for {n}', contacto='Contact',
               nota="Need help with an app? Use that app's Support link above.",
               correo='Email'),
}

ICONOS = {
    'correo': '<svg class="logo" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="2.5" y="5" width="19" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3.5 7l8.5 6.2L20.5 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
    'github': '<svg class="logo" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>',
    'linkedin': '<svg class="logo" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="1" y="1" width="22" height="22" rx="4" fill="currentColor"/><circle cx="7" cy="7" r="1.7" fill="var(--tarjeta)"/><rect x="5.5" y="9.6" width="3" height="8.4" fill="var(--tarjeta)"/><path d="M10.6 9.6h2.8v1.3c.5-.9 1.6-1.5 2.9-1.5 2.2 0 3.3 1.4 3.3 3.9V18h-3v-4.3c0-1.2-.5-1.9-1.5-1.9s-1.7.7-1.7 1.9V18h-2.8z" fill="var(--tarjeta)"/></svg>',
    'instagram': '<svg class="logo" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="12" cy="12" r="4.4" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="17.4" cy="6.6" r="1.4" fill="currentColor"/></svg>',
}


def tarjeta(app, idioma, t):
    d = app[idioma]; n = app['nombre']; hl = f' hreflang="{d["hreflang"]}"' if d.get('hreflang') else ''
    vh = escape(t['tienda_vh'].format(n=n))
    botones = '\n          '.join(
        f'<a class="boton" href="{escape(url)}"><span class="vh">{vh}</span>{tienda} <span aria-hidden="true">↗</span></a>'
        for tienda, url in app['tiendas'])
    return f'''    <li class="app">
      <div class="app-cabeza">
        <img src="img/{app['clave']}.png" alt="" width="60" height="60">
        <div>
          <h3>{n}</h3>
          <p class="plataformas">{escape(d['plat'])}</p>
        </div>
      </div>
      <p class="desc">{escape(d['desc'])}</p>
      <div class="app-pie">
        <span class="tiendas">
          {botones}
        </span>
        <span class="secundarios">
          <a href="{d['soporte']}"{hl}>{t['soporte']}<span class="vh">{escape(t['de'].format(n=n))}</span></a>
          <a href="{d['privacidad']}"{hl}>{t['privacidad']}<span class="vh">{escape(t['de'].format(n=n))}</span></a>
        </span>
      </div>
    </li>'''


def pagina(idioma):
    t = TEXTOS[idioma]
    if idioma == 'es':
        nav = f'<span aria-current="page">Español</span><a href="en.html" hreflang="en" lang="en">English</a>'
    else:
        nav = f'<a href="./" hreflang="es" lang="es">Español</a><span aria-current="page">English</span>'
    tarjetas = '\n'.join(tarjeta(a, idioma, t) for a in APPS)
    return f'''<!DOCTYPE html>
<html lang="{idioma}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ari Rostkier</title>
<meta name="description" content="{escape(t['description'])}">
<meta name="color-scheme" content="light dark">
<link rel="alternate" hreflang="es" href="https://roska87.github.io/">
<link rel="alternate" hreflang="en" href="https://roska87.github.io/en.html">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="stylesheet" href="estilo.css">
</head>
<body>
<main>
  <nav class="idioma" aria-label="{t['idioma_nav']}">{nav}</nav>

  <header class="hero">
    <img class="avatar" src="img/ari.jpg" alt="" width="132" height="132">
    <p class="saludo">{escape(t['saludo'])}</p>
    <h1>Ari Rostkier</h1>
    <p class="lema">{escape(t['lema'])}</p>
  </header>

  <section aria-labelledby="t-apps">
  <h2 id="t-apps">{t['apps']}</h2>
  <ul class="apps">
{tarjetas}
  </ul>
  </section>

  <section aria-labelledby="t-contacto">
  <h2 id="t-contacto">{t['contacto']}</h2>
  <ul class="redes">
    <li><a href="mailto:roska.lab@gmail.com">{ICONOS['correo']}<span class="vh">{t['correo']}: </span>roska.lab@gmail.com</a></li>
    <li><a href="https://github.com/roska87">{ICONOS['github']}GitHub</a></li>
    <li><a href="https://www.linkedin.com/in/arirostkier">{ICONOS['linkedin']}LinkedIn</a></li>
    <li><a href="https://www.instagram.com/arostkier/">{ICONOS['instagram']}Instagram</a></li>
  </ul>
  <p class="nota">{escape(t['nota'])}</p>
  </section>

  <footer>© 2026 Ari Rostkier</footer>
</main>
</body>
</html>
'''


for idioma, t in TEXTOS.items():
    with open(os.path.join(RAIZ, t['archivo']), 'w') as f:
        f.write(pagina(idioma))
print('listo')
