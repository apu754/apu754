# Genera las imágenes SVG del README de perfil (estilo de la exposición IKEA).
import random, os, html

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Inter, Roboto, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SF Mono', 'Cascadia Code', 'JetBrains Mono', Consolas, monospace"

THEMES = {
    "light": dict(bg="#f6eee4", surface="#fffaf4", surface2="#f0e4d6", fg="#2b1a17", muted="#7c6862",
                  line="rgba(43,26,23,.10)", red="#d62839", pink="#ff5d8f", peach="#ff9e7a", shadow="rgba(90,25,35,.16)"),
    "dark": dict(bg="#130a0c", surface="#1e1215", surface2="#28181c", fg="#f7ece6", muted="#b39c96",
                 line="rgba(255,236,228,.10)", red="#ff4d5e", pink="#ff7eaa", peach="#ff9e7a", shadow="rgba(0,0,0,.55)"),
}
INK = dict(bg="#1d0a10", surface="#2b141b", fg="#fbefe9", muted="#c9a9a3", red="#ff4d5e", pink="#ff7eaa", peach="#ff9e7a")

e = html.escape


def grad(id_, t):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{t["red"]}"/><stop offset=".55" stop-color="{t["pink"]}"/>'
            f'<stop offset="1" stop-color="{t["peach"]}"/></linearGradient>')


def save(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)


# ---------------------------------------------------------------- portada
def hero():
    W, H = 900, 380
    t = INK
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, H):.0f}" r="{rnd.choice([.6, .8, 1, 1.3]):.1f}" '
        f'fill="#fff" opacity="{rnd.uniform(.25, .9):.2f}">'
        + (f'<animate attributeName="opacity" values=".2;1;.2" dur="{rnd.uniform(2, 5):.1f}s" repeatCount="indefinite"/>' if rnd.random() < .3 else "")
        + "</circle>" for _ in range(110))
    # invader pixel
    inv = ["..x.....x..", "...x...x...", "..xxxxxxx..", ".xx.xxx.xx.", "xxxxxxxxxxx", "x.xxxxxxx.x", "x.x.....x.x", "...xx.xx..."]
    px = "".join(f'<rect x="{c*4}" y="{r*4}" width="4" height="4"/>' for r, row in enumerate(inv) for c, ch in enumerate(row) if ch == "x")
    cx, cy = 715, 190
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Juan Diego Carmona Villegas">
<defs>{grad("g", t)}
<radialGradient id="glow"><stop offset=".35" stop-color="{t["pink"]}" stop-opacity=".55"/><stop offset="1" stop-color="{t["red"]}" stop-opacity="0"/></radialGradient>
<linearGradient id="disk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["red"]}" stop-opacity="0"/><stop offset=".3" stop-color="{t["peach"]}"/><stop offset=".7" stop-color="{t["pink"]}"/><stop offset="1" stop-color="{t["red"]}" stop-opacity="0"/></linearGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<style>
.ey{{font:600 15px {FONT};fill:{t["muted"]}}}
.h{{font:700 64px {FONT};letter-spacing:-2.6px}}
.lead{{font:500 19px {FONT};fill:{t["muted"]};letter-spacing:-.2px}}
.mono{{font:500 13px {MONO};fill:{t["muted"]}}}
.blink{{animation:b 1.1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
.spin{{transform-origin:{cx}px {cy}px;animation:s 14s linear infinite}}@keyframes s{{to{{transform:rotate(360deg)}}}}
.ufo{{animation:u 4s ease-in-out infinite}}@keyframes u{{50%{{transform:translateY(-8px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style></defs>
<g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
{stars}
<circle cx="{cx}" cy="{cy}" r="150" fill="url(#glow)"/>
<g class="spin"><ellipse cx="{cx}" cy="{cy}" rx="120" ry="26" fill="none" stroke="url(#disk)" stroke-width="10" transform="rotate(-14 {cx} {cy})"/></g>
<circle cx="{cx}" cy="{cy}" r="62" fill="#070304" stroke="{t["peach"]}" stroke-opacity=".7" stroke-width="2"/>
<g class="ufo"><g transform="translate(808 60)" fill="{t["pink"]}">{px}</g></g>
<text x="56" y="96" class="ey">Hola, soy</text>
<text x="56" y="164" class="h" fill="{t["fg"]}">Juan Diego</text>
<text x="56" y="232" class="h" fill="url(#g)">Carmona Villegas.</text>
<text x="56" y="282" class="lead">Casi ingeniero informático · Coworker en IKEA.</text>
<text x="56" y="310" class="lead">Construyo herramientas que hacen el trabajo más sencillo.</text>
<text x="56" y="348" class="mono">~/apu754 $ git commit -m "listo para el siguiente paso"<tspan class="blink" fill="{t["pink"]}"> ▍</tspan></text>
</g></svg>'''
    save("hero.svg", svg)


# ---------------------------------------------------------------- títulos de sección
def title(name, kicker, text, hl, theme):
    t = THEMES[theme]
    W, H = 900, 92
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(text)} {e(hl)}">
<defs>{grad("g", t)}<style>.k{{font:600 13px {MONO};fill:{t["red"]};letter-spacing:.6px}}.h{{font:700 40px {FONT};letter-spacing:-1.4px}}</style></defs>
<text x="4" y="24" class="k">{e(kicker.upper())}</text>
<text x="2" y="74" class="h"><tspan fill="{t["fg"]}">{e(text)} </tspan><tspan fill="url(#g)">{e(hl)}</tspan></text>
</svg>'''
    save(f"title-{name}-{theme}.svg", svg)


# ---------------------------------------------------------------- tarjeta de proyecto
def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def card(slug, emoji, kicker, name, desc, tags, theme, accent=None):
    t = THEMES[theme]
    W, H = 440, 232
    acc = accent or t["red"]
    lines = wrap(desc, 48)[:3]
    dtext = "".join(f'<text x="28" y="{112 + i*22}" class="d">{e(l)}</text>' for i, l in enumerate(lines))
    x, chips = 28, ""
    for tg in tags:
        w = 16 + len(tg) * 7.2
        if x + w > W - 24: break
        chips += (f'<rect x="{x}" y="182" width="{w:.0f}" height="26" rx="13" fill="{t["surface2"]}"/>'
                  f'<text x="{x + w/2:.0f}" y="199.5" class="c" text-anchor="middle">{e(tg)}</text>')
        x += w + 8
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(name)}: {e(desc)}">
<defs><filter id="sh" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="{t["shadow"]}"/></filter>
<style>.k{{font:600 11.5px {MONO};fill:{acc};letter-spacing:.6px}}.n{{font:700 25px {FONT};fill:{t["fg"]};letter-spacing:-.7px}}
.d{{font:400 15px {FONT};fill:{t["muted"]}}}.c{{font:500 12px {FONT};fill:{t["fg"]}}}.a{{font:600 18px {FONT};fill:{t["muted"]}}}</style></defs>
<rect x="6" y="4" width="{W-12}" height="{H-22}" rx="24" fill="{t["surface"]}" stroke="{t["line"]}" filter="url(#sh)"/>
<text x="28" y="40" class="k">{emoji}  {e(kicker.upper())}</text>
<text x="28" y="78" class="n">{e(name)}</text>
<text x="{W-36}" y="40" class="a" text-anchor="end">↗</text>
{dtext}
{chips}
</svg>'''
    save(f"card-{slug}-{theme}.svg", svg)


# ---------------------------------------------------------------- stack
def stack(theme):
    t = THEMES[theme]
    groups = [
        ("Lenguajes", ["Python", "JavaScript", "TypeScript", "SQL"]),
        ("Web", ["React", "Node.js", "Express", "Vite", "FastAPI", "Flask"]),
        ("Datos e IA", ["TensorFlow · Keras", "scikit-learn", "Gemini", "RAG"]),
        ("Herramientas", ["Supabase", "Turso", "Docker", "Git", "ESP32"]),
    ]
    W = 900
    rows = ""
    y = 22
    for gname, items in groups:
        rows += f'<text x="4" y="{y + 19}" class="g">{e(gname)}</text>'
        x = 150
        for i, it in enumerate(items):
            w = 24 + len(it) * 8
            hl = i == 0
            rows += (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="32" rx="16" fill="{t["red"] if hl else t["surface"]}" '
                     f'stroke="{"none" if hl else t["line"]}"/>'
                     f'<text x="{x + w/2:.0f}" y="{y + 21}" class="c" text-anchor="middle" fill="{"#fff" if hl else t["fg"]}">{e(it)}</text>')
            x += w + 10
        y += 46
    H = y + 6
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stack: {e(", ".join(i for _, g in groups for i in g))}">
<defs><style>.g{{font:600 13px {MONO};fill:{t["muted"]}}}.c{{font:500 14px {FONT}}}</style></defs>{rows}</svg>'''
    save(f"stack-{theme}.svg", svg)


# ---------------------------------------------------------------- trayectoria (v1.0 → v4.0)
def path(theme):
    t = THEMES[theme]
    steps = [("v1.0", "Fines de semana", "hecho"), ("v2.0", "Medio tiempo", "hecho"),
             ("v3.0", "Planificador", "siguiente"), ("v4.0", "Líder", "meta")]
    W, H = 900, 130
    out = f'<line x1="70" y1="44" x2="{W-70}" y2="44" stroke="{t["line"]}" stroke-width="3"/>'
    out += f'<line x1="70" y1="44" x2="{70 + (W-140)/3:.0f}" y2="44" stroke="url(#g)" stroke-width="3"/>'
    for i, (v, name, st) in enumerate(steps):
        x = 70 + i * (W - 140) / 3
        if st == "hecho":
            dot = f'<circle cx="{x:.0f}" cy="44" r="13" fill="{t["red"]}"/><text x="{x:.0f}" y="49" text-anchor="middle" class="ok">✓</text>'
        elif st == "siguiente":
            dot = (f'<circle cx="{x:.0f}" cy="44" r="13" fill="{t["surface"]}" stroke="{t["pink"]}" stroke-width="3">'
                   f'<animate attributeName="r" values="12;15;12" dur="1.6s" repeatCount="indefinite"/></circle>')
        else:
            dot = f'<circle cx="{x:.0f}" cy="44" r="13" fill="{t["surface"]}" stroke="{t["line"]}" stroke-width="3" stroke-dasharray="4 4"/>'
        out += dot
        out += f'<text x="{x:.0f}" y="16" text-anchor="middle" class="v">{v}</text>'
        out += f'<text x="{x:.0f}" y="90" text-anchor="middle" class="n">{e(name)}</text>'
        lab = {"hecho": "hecho", "siguiente": "siguiente paso", "meta": "la meta"}[st]
        out += f'<text x="{x:.0f}" y="113" text-anchor="middle" class="s">{lab}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Trayectoria en IKEA: fines de semana, medio tiempo, planificador, líder">
<defs>{grad("g", t)}<style>.v{{font:600 12px {MONO};fill:{t["red"]}}}.n{{font:600 17px {FONT};fill:{t["fg"]};letter-spacing:-.3px}}
.s{{font:500 13px {FONT};fill:{t["muted"]}}}.ok{{font:700 14px {FONT};fill:#fff}}</style></defs>{out}</svg>'''
    save(f"path-{theme}.svg", svg)


# ---------------------------------------------------------------- cierre
def outro():
    t = INK
    W, H = 900, 150
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for playing">
<defs>{grad("g", t)}<clipPath id="r"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<style>.bar{{font:13px {MONO};fill:#a8928d}}.c{{font:500 15px {MONO}}}.blink{{animation:b 1.1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}</style></defs>
<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="#1a0e11"/><rect width="{W}" height="42" fill="#26151a"/>
<circle cx="24" cy="21" r="6" fill="#ff5f57"/><circle cx="44" cy="21" r="6" fill="#febc2e"/><circle cx="64" cy="21" r="6" fill="#28c840"/>
<text x="{W/2}" y="26" text-anchor="middle" class="bar">juandiego — terminal</text>
<text x="28" y="80" class="c"><tspan fill="{t["pink"]}">$</tspan><tspan fill="#f3e6e1"> echo "¿Hablamos?"</tspan></text>
<text x="28" y="110" class="c" fill="#30d158">✓ Thanks for playing<tspan class="blink" fill="{t["pink"]}"> ▍</tspan></text>
</g></svg>'''
    save("outro.svg", svg)


PROJECTS = [
    ("exposicion", "🛋️", "Web interactiva", "Exposición IKEA",
     "Página que reemplaza las diapositivas: agujero negro, sistema solar 3D, música en vivo y modo presentador.",
     ["Vite", "JavaScript", "CSS", "Web Audio"]),
    ("cancerdx", "🔬", "Deep learning", "CancerDx",
     "Clasificador de cáncer de pulmón y colon en imágenes histopatológicas con EfficientNetB0 y Gradio.",
     ["Python", "TensorFlow", "Gradio", "Twilio"]),
    ("pettrack", "🐾", "IoT · Full stack", "PetTrack",
     "Monitoreo de los hábitos de una mascota en casa con sensores ESP32, Supabase e inteligencia artificial.",
     ["TypeScript", "React", "Supabase", "ESP32"]),
    ("cine", "🎬", "Full stack", "Gestión de Cine",
     "Cartelera, usuarios, puntuaciones y recomendaciones por actores, director y gustos del usuario.",
     ["Node.js", "Express", "SQL", "JavaScript"]),
    ("videogames", "🎮", "Machine learning · API", "VideoGame Sales API",
     "Predice ventas globales de videojuegos con RandomForest o un MLP, servida con FastAPI en Docker.",
     ["Python", "FastAPI", "scikit-learn", "Docker"]),
    ("rag", "📄", "IA generativa", "Arquitectura RAG",
     "Sube un PDF y hazle preguntas: respuestas generadas con la API de Gemini sobre tu documento.",
     ["Python", "Flask", "Gemini", "PyPDF2"]),
]

if __name__ == "__main__":
    hero(); outro()
    for th in THEMES:
        title("projects", "02 · Proyectos", "Cosas que", "he construido.", th)
        title("about", "01 · Sobre mí", "Entre bodegas y", "código.", th)
        title("stack", "03 · Stack", "Con qué", "trabajo.", th)
        title("path", "04 · Trayectoria", "Siguiente", "versión.", th)
        stack(th); path(th)
        for p in PROJECTS:
            card(p[0], *p[1:], th)
    print(sorted(os.listdir(OUT)))
