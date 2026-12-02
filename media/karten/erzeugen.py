import math, random, sys
out = sys.argv[1]
F = 'font-family="Georgia,serif"'
S = 'font-family="system-ui,Segoe UI,Arial,sans-serif"'
BG, INK, MUTE, BRASS, WATER, GREEN = '#141936', '#ece8dc', '#9aa0c4', '#d6a84f', '#3d7fc4', '#2f6b47'

# ---------- 1. Runde Stadt ----------
cx, cy = 280, 265
def pt(r, a): a = math.radians(a); return cx + r*math.cos(a), cy + r*math.sin(a)
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 660" width="1120" height="1320">',
     f'<rect width="560" height="660" fill="{BG}"/>',
     f'<text x="24" y="38" {F} font-size="22" fill="{BRASS}">Die Runde Stadt (762–766)</text>',
     f'<text x="24" y="58" {S} font-size="12" fill="{MUTE}">Rekonstruktion nach schriftlichen Quellen · schematisch</text>']
# Umland & Tigris
random.seed(4)
for _ in range(140):
    r = random.uniform(222, 330); a = random.uniform(0, 360); x, y = pt(r, a)
    if 20 < x < 470 and 75 < y < 490: s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(2,4):.1f}" fill="{GREEN}" opacity=".8"/>')
s.append(f'<path d="M520 70 C 500 200, 545 330, 505 495" stroke="{WATER}" stroke-width="34" fill="none" opacity=".85"/>')
s.append(f'<text x="528" y="300" {S} font-size="12" fill="{INK}" transform="rotate(90 528 300)" text-anchor="middle">Tigris</text>')
# Ringe
s.append(f'<circle cx="{cx}" cy="{cy}" r="200" fill="none" stroke="{WATER}" stroke-width="10" opacity=".9"/>')
s.append(f'<circle cx="{cx}" cy="{cy}" r="188" fill="#2a2440" stroke="{BRASS}" stroke-width="3"/>')
s.append(f'<circle cx="{cx}" cy="{cy}" r="176" fill="#3b3045" stroke="{BRASS}" stroke-width="7"/>')
s.append(f'<circle cx="{cx}" cy="{cy}" r="146" fill="none" stroke="#7a6442" stroke-width="50" stroke-dasharray="7 3"/>')
s.append(f'<circle cx="{cx}" cy="{cy}" r="118" fill="#1d2244" stroke="{BRASS}" stroke-width="3"/>')
# Straßen & Tore
gates = [(-45, 'Khurasan-Tor'), (45, 'Basra-Tor'), (135, 'Kufa-Tor'), (225, 'Damaskus-Tor')]
for a, name in gates:
    x1, y1 = pt(205, a); x2, y2 = pt(40, a)
    s.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#cdb98d" stroke-width="7"/>')
    for r in (188, 176, 118):
        x, y = pt(r, a); s.append(f'<rect x="{x-6:.0f}" y="{y-6:.0f}" width="12" height="12" fill="{BRASS}" transform="rotate({a} {x:.0f} {y:.0f})"/>')
    x, y = pt(228, a)
    s.append(f'<text x="{x:.0f}" y="{y+4:.0f}" {S} font-size="12" fill="{INK}" text-anchor="middle">{name}</text>')
# Zentrum
s.append(f'<rect x="{cx-26}" y="{cy-26}" width="52" height="52" fill="#8a6d3f"/>')
s.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="#3fae6a"/>')
s.append(f'<rect x="{cx+32}" y="{cy-20}" width="30" height="40" fill="#6d5a8a"/>')
s.append(f'<text x="{cx}" y="{cy+44}" {S} font-size="11" fill="{INK}" text-anchor="middle">Palast</text>')
s.append(f'<text x="{cx+47}" y="{cy-28}" {S} font-size="11" fill="{INK}" text-anchor="middle">Moschee</text>')
# Nummern
marks = [(1, 200, 170, 'Graben (khandaq) – vor der äußeren Mauer'), (2, 188, 188, 'Äußere Mauer'),
         (3, 176, 203, 'Hauptmauer (am stärksten)'), (4, 146, 160, 'Wohnring mit Gassen und Häusern'),
         (5, 118, 192, 'Innere Mauer'), (6, 70, 150, 'Zentraler Platz: Palast mit grüner Kuppel &amp; Große Moschee')]
for n, r, a, _ in marks:
    x, y = pt(r, a)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{INK}" stroke="{BG}" stroke-width="2"/><text x="{x:.0f}" y="{y+4:.0f}" {S} font-size="11" font-weight="700" fill="{BG}" text-anchor="middle">{n}</text>')
y0 = 530
for i, (n, _, _, t) in enumerate(marks):
    y = y0 + i*20
    s.append(f'<circle cx="34" cy="{y-4}" r="8" fill="{INK}"/><text x="34" y="{y}" {S} font-size="10" font-weight="700" fill="{BG}" text-anchor="middle">{n}</text>')
    s.append(f'<text x="50" y="{y}" {S} font-size="13" fill="{INK}">{t}</text>')
s.append(f'<text x="536" y="648" {S} font-size="10" fill="{MUTE}" text-anchor="end">Durchmesser ca. 2–3 km · grüne Punkte = Gärten &amp; Palmen</text></svg>')
open(f'{out}/runde-stadt.svg', 'w').write('\n'.join(s))

# ---------- 2. Bagdad um 900 ----------
W, H = 640, 460
def tig(t):  # kubische Bezierkurve des Tigris
    p = [(470, 0), (400, 150), (540, 290), (430, 460)]
    u = 1 - t
    return tuple(u**3*p[0][i] + 3*u*u*t*p[1][i] + 3*u*t*t*p[2][i] + t**3*p[3][i] for i in (0, 1))
def tx(y):
    return min((abs(tig(t/400)[1]-y), tig(t/400)[0]) for t in range(401))[1]
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}">',
     '<defs><linearGradient id="sand" x1="0" x2="1"><stop offset="0" stop-color="#6e5a36"/><stop offset="1" stop-color="#6e5a36" stop-opacity="0"/></linearGradient></defs>',
     f'<rect width="{W}" height="{H}" fill="#1b2d26"/>',
     f'<rect width="90" height="{H}" fill="url(#sand)"/>',
     f'<text x="16" y="{H-18}" {S} font-size="11" fill="#e4cf9c" transform="rotate(-90 16 {H-18})">Steppe / Wüste – erst weiter draußen</text>']
random.seed(7)
for _ in range(420):
    x, y = random.uniform(70, W-10), random.uniform(80, H-10)
    if abs(x - tx(y)) > 26: s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1.5,3.2):.1f}" fill="#3f8a5a" opacity=".75"/>')
# Kanäle
s.append(f'<path d="M0 262 C 120 250, 200 240, 290 232 S 400 235, {tx(236):.0f} 236" stroke="{WATER}" stroke-width="4" fill="none"/>')
s.append(f'<path d="M0 372 C 150 360, 300 350, {tx(352):.0f} 352" stroke="{WATER}" stroke-width="6" fill="none"/>')
s.append(f'<text x="98" y="250" {S} font-size="11" fill="#9cc6f0">Sarat-Kanal</text>')
s.append(f'<text x="98" y="358" {S} font-size="11" fill="#9cc6f0">Isa-Kanal (vom Euphrat)</text>')
# Tigris
p = 'M' + ' L'.join(f'{tig(t/60)[0]:.0f} {tig(t/60)[1]:.0f}' for t in range(61))
s.append(f'<path d="{p}" stroke="{WATER}" stroke-width="40" fill="none" stroke-linecap="butt"/>')
s.append(f'<text x="{tx(420)+4:.0f}" y="420" {S} font-size="13" fill="{INK}" text-anchor="middle">Tigris</text>')
# Viertel
def area(x, y, rx, ry, name, sub=''):
    s.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#5b4a33" opacity=".85" stroke="#8a7350" stroke-dasharray="4 3"/>')
    s.append(f'<text x="{x}" y="{y+4}" {S} font-size="12" fill="{INK}" text-anchor="middle">{name}</text>')
    if sub: s.append(f'<text x="{x}" y="{y+18}" {S} font-size="10" fill="#d8ccb0" text-anchor="middle">{sub}</text>')
area(265, 110, 70, 32, 'Harbiya', 'Militärviertel')
area(300, 305, 92, 40, 'Karkh', 'Märkte &amp; Handel')
area(555, 95, 55, 30, 'Shammasiya')
area(560, 185, 55, 36, 'Rusafa')
area(545, 300, 60, 34, 'Mukharrim', 'Paläste &amp; Gärten')
s.append(f'<circle cx="255" cy="195" r="52" fill="#3b3045" stroke="{BRASS}" stroke-width="5"/><circle cx="255" cy="195" r="58" fill="none" stroke="{WATER}" stroke-width="3"/>')
s.append(f'<circle cx="255" cy="195" r="9" fill="#3fae6a"/><text x="255" y="232" {S} font-size="11" fill="{INK}" text-anchor="middle">Runde Stadt</text>')
# Schiffsbrücken
for y in (150, 215, 280):
    x = tx(y)
    s.append(f'<line x1="{x-24:.0f}" y1="{y}" x2="{x+24:.0f}" y2="{y}" stroke="#d9c49a" stroke-width="3"/>')
    for k in range(-3, 4): s.append(f'<ellipse cx="{x+k*7:.0f}" cy="{y}" rx="3.4" ry="7" fill="#8a6a3e" stroke="#d9c49a" stroke-width=".8"/>')
x = tx(150); s.append(f'<path d="M{x+28:.0f} 150 L{x+60:.0f} 133" stroke="{BRASS}" stroke-width="1.2"/><text x="{x+62:.0f}" y="130" {S} font-size="12" fill="{BRASS}">Schiffsbrücken</text>')
s.append(f'<text x="24" y="34" {F} font-size="22" fill="{BRASS}">Bagdad um 900</text>')
s.append(f'<text x="24" y="54" {S} font-size="12" fill="{MUTE}">Schema, nicht maßstabsgetreu · grüne Punkte = Gärten, Felder &amp; Palmen</text>')
s.append(f'<g {S} font-size="11" fill="{INK}"><text x="{W-14}" y="{H-14}" text-anchor="end">Westufer ← Tigris → Ostufer</text></g></svg>')
open(f'{out}/bagdad-um-900.svg', 'w').write('\n'.join(s))

# ---------- 3. Haus der Weisheit ----------
W, H = 640, 400
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}">',
     '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1030"/><stop offset="1" stop-color="#2a2d5a"/></linearGradient>'
     '<radialGradient id="glow"><stop offset="0" stop-color="#ffd98a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>',
     f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
random.seed(3)
for _ in range(60): s.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,150):.0f}" r="{random.uniform(.5,1.4):.1f}" fill="#fff" opacity="{random.uniform(.3,.9):.2f}"/>')
s.append(f'<path d="M260 120 Q320 30 380 120 Z" fill="#2f5e8a"/><rect x="258" y="118" width="124" height="14" fill="#c9b07a"/>')
s.append(f'<rect x="300" y="18" width="40" height="0"/><line x1="320" y1="76" x2="320" y2="60" stroke="{BRASS}" stroke-width="3"/>')
s.append(f'<rect x="60" y="130" width="520" height="220" fill="#c9b07a"/><rect x="60" y="130" width="520" height="16" fill="#b39760"/>')
cols = ['#8e3b3b', '#3b5b8e', '#3f7a4f', '#8e6f3b', '#5a3b8e', '#a65a2e']
for i in range(5):
    x0 = 78 + i*102; xm = x0 + 42; ys = 210; yt = 162
    arch = f'M{x0} 336 L{x0} {ys} Q{x0} {yt+14} {xm} {yt} Q{x0+84} {yt+14} {x0+84} {ys} L{x0+84} 336 Z'
    s.append(f'<path d="{arch}" fill="#1a1530"/>')
    if i == 2:
        s.append(f'<circle cx="{xm}" cy="240" r="60" fill="url(#glow)"/><line x1="{xm}" y1="{yt+4}" x2="{xm}" y2="222" stroke="#c9b07a"/><path d="M{xm-8} 222 h16 l-4 12 h-8 z" fill="#ffcc66"/>')
        s.append(f'<rect x="{x0+16}" y="296" width="52" height="8" fill="#6d4a2b"/><rect x="{x0+24}" y="286" width="36" height="10" fill="#efe3c2"/>')
        continue
    for row, y in enumerate((222, 262, 302)):
        s.append(f'<rect x="{x0+6}" y="{y+30}" width="72" height="4" fill="#6d4a2b"/>')
        x = x0 + 8
        while x < x0 + 74:
            w = random.choice((5, 6, 7, 8)); h = random.randint(20, 30)
            s.append(f'<rect x="{x}" y="{y+30-h}" width="{w}" height="{h}" fill="{random.choice(cols)}"/>'); x += w + 1
s.append(f'<rect x="40" y="348" width="560" height="52" fill="#9c8457"/>')
s.append(f'<text x="320" y="382" {S} font-size="13" fill="#1a1530" text-anchor="middle">Freie Illustration · das echte Aussehen ist nicht überliefert</text></svg>')
open(f'{out}/haus-der-weisheit.svg', 'w').write('\n'.join(s))
print('ok')
