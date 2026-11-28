# 身分ごとのイラスト（SVG）を生成する
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img")
SKIN = "#f3d2a9"; INK = "#2b2118"

def svg(body, bg, ground="#cdb98f"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<rect width="200" height="200" rx="28" fill="{bg}"/>
<ellipse cx="100" cy="184" rx="86" ry="12" fill="{ground}"/>
{body}
</svg>'''

def face(cx=100, cy=86, r=20):
    return f'''<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="2.5"/>
<circle cx="{cx-7}" cy="{cy+1}" r="2.6" fill="{INK}"/><circle cx="{cx+7}" cy="{cy+1}" r="2.6" fill="{INK}"/>
<path d="M{cx-5} {cy+10} Q{cx} {cy+14} {cx+5} {cy+10}" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>
<circle cx="{cx-12}" cy="{cy+8}" r="3" fill="#f0a39a" opacity=".7"/><circle cx="{cx+12}" cy="{cy+8}" r="3" fill="#f0a39a" opacity=".7"/>'''

def person(body="#5a7d9a", legs="#3d3a36", armor=False, haori=None):
    s = f'''<rect x="85" y="146" width="12" height="32" rx="4" fill="{legs}" stroke="{INK}" stroke-width="2"/>
<rect x="103" y="146" width="12" height="32" rx="4" fill="{legs}" stroke="{INK}" stroke-width="2"/>
<ellipse cx="91" cy="179" rx="9" ry="4" fill="{INK}"/><ellipse cx="109" cy="179" rx="9" ry="4" fill="{INK}"/>
<path d="M76 152 L81 106 L119 106 L124 152 Z" fill="{body}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="67" y="110" width="14" height="34" rx="7" fill="{body}" stroke="{INK}" stroke-width="2.5"/>
<rect x="119" y="110" width="14" height="34" rx="7" fill="{body}" stroke="{INK}" stroke-width="2.5"/>
<circle cx="74" cy="146" r="6" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>
<circle cx="126" cy="146" r="6" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>'''
    if armor:
        for y in (118, 128, 138):
            s += f'<line x1="80" y1="{y}" x2="120" y2="{y}" stroke="{armor}" stroke-width="3"/>'
        s += f'<path d="M76 152 L78 166 L122 166 L124 152 Z" fill="{body}" stroke="{INK}" stroke-width="2.5"/>'
        s += f'<line x1="89" y1="152" x2="89" y2="166" stroke="{INK}" stroke-width="2"/><line x1="100" y1="152" x2="100" y2="166" stroke="{INK}" stroke-width="2"/><line x1="111" y1="152" x2="111" y2="166" stroke="{INK}" stroke-width="2"/>'
    else:
        s += f'<rect x="79" y="128" width="42" height="6" fill="{INK}" opacity=".8"/>'
    if haori:
        s += f'<path d="M81 106 L76 152 L90 152 L96 106 Z" fill="{haori}" stroke="{INK}" stroke-width="2"/><path d="M119 106 L124 152 L110 152 L104 106 Z" fill="{haori}" stroke="{INK}" stroke-width="2"/>'
    return s

def straw_hat():
    return f'<path d="M58 74 Q100 40 142 74 Q100 82 58 74 Z" fill="#e0bb5f" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M76 70 Q100 52 124 70" fill="none" stroke="#b8902f" stroke-width="2"/>'

def jingasa(mark="#a8322d"):
    return f'''<path d="M66 74 L100 50 L134 74 Q100 80 66 74 Z" fill="#33302c" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
<circle cx="100" cy="66" r="6" fill="{mark}"/>'''

def kabuto(color="#2c3a5a", crest="#d4a93a", big=False):
    w = 40 if big else 30
    return f'''<path d="M72 84 L66 100 L78 98 Z" fill="{color}" stroke="{INK}" stroke-width="2"/><path d="M128 84 L134 100 L122 98 Z" fill="{color}" stroke="{INK}" stroke-width="2"/>
<path d="M76 84 Q76 58 100 58 Q124 58 124 84 Z" fill="{color}" stroke="{INK}" stroke-width="2.5"/>
<rect x="74" y="78" width="52" height="7" rx="3" fill="{crest}" stroke="{INK}" stroke-width="1.5"/>
<path d="M100 64 L{100-w//2} {24 if big else 34} L{100-w//2+6} {24 if big else 34} L100 58 L{100+w//2-6} {24 if big else 34} L{100+w//2} {24 if big else 34} Z" fill="{crest}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'''

def spear(x=132, top=30):
    return f'''<line x1="{x}" y1="{top}" x2="{x}" y2="182" stroke="#7a5230" stroke-width="5" stroke-linecap="round"/>
<path d="M{x} {top-20} L{x+6} {top} L{x-6} {top} Z" fill="#cfd6dc" stroke="{INK}" stroke-width="2"/>'''

def hoe():
    return f'''<line x1="128" y1="70" x2="128" y2="178" stroke="#8a5c33" stroke-width="5" stroke-linecap="round"/>
<path d="M128 70 L150 76 L150 92 L128 82 Z" fill="#9aa3aa" stroke="{INK}" stroke-width="2"/>'''

def sashimono(color="#a8322d", mark="#fff", x=82):
    return f'''<line x1="{x}" y1="22" x2="{x}" y2="110" stroke="#5b3d20" stroke-width="4"/>
<rect x="{x-24}" y="24" width="22" height="48" fill="{color}" stroke="{INK}" stroke-width="2"/>
<circle cx="{x-13}" cy="44" r="6" fill="{mark}"/>'''

def saihai():
    return f'''<line x1="128" y1="146" x2="146" y2="104" stroke="#7a5230" stroke-width="4" stroke-linecap="round"/>
<path d="M146 104 l-6 -16 M146 104 l2 -18 M146 104 l9 -14 M146 104 l12 -6" stroke="#f4f0e6" stroke-width="5" stroke-linecap="round"/>'''

def rice():
    s = ""
    for x in range(20, 190, 18):
        s += f'<path d="M{x} 182 l-4 -16 M{x} 182 l0 -18 M{x} 182 l4 -16" stroke="#6d9a3e" stroke-width="2.5" stroke-linecap="round"/>'
    return s

def castle(cx=100, base=178, scale=1.0, gold=False):
    s = lambda v: v * scale
    roof = "#3a3f4a"; wall = "#fbf8f0"; trim = "#d4a93a" if gold else "#6b6f78"
    g = f'<g transform="translate({cx} {base}) scale({scale})">'
    g += f'<path d="M-62 0 L-50 -34 L50 -34 L62 0 Z" fill="#9b958a" stroke="{INK}" stroke-width="2.5"/>'
    for y in (-8, -18, -28):
        g += f'<line x1="-58" y1="{y}" x2="58" y2="{y}" stroke="#7d776c" stroke-width="1.5"/>'
    g += f'<rect x="-42" y="-64" width="84" height="30" fill="{wall}" stroke="{INK}" stroke-width="2.5"/>'
    g += f'<path d="M-54 -62 L-36 -78 L36 -78 L54 -62 Z" fill="{roof}" stroke="{INK}" stroke-width="2.5"/>'
    g += f'<rect x="-30" y="-100" width="60" height="22" fill="{wall}" stroke="{INK}" stroke-width="2.5"/>'
    g += f'<path d="M-42 -98 L-24 -112 L24 -112 L42 -98 Z" fill="{roof}" stroke="{INK}" stroke-width="2.5"/>'
    g += f'<rect x="-18" y="-130" width="36" height="18" fill="{wall}" stroke="{INK}" stroke-width="2.5"/>'
    g += f'<path d="M-30 -128 L-12 -142 L12 -142 L30 -128 Z" fill="{roof}" stroke="{INK}" stroke-width="2.5"/>'
    g += f'<path d="M-14 -142 L0 -150 L14 -142 Z" fill="{roof}" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M-14 -142 q-4 -8 2 -12 M14 -142 q4 -8 -2 -12" stroke="{trim}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    for x in (-30, -12, 6, 24):
        g += f'<rect x="{x}" y="-56" width="7" height="10" fill="{INK}"/>'
    for x in (-18, 0, 12):
        g += f'<rect x="{x}" y="-95" width="6" height="9" fill="{INK}"/>'
    for y,w in ((-62,54),(-98,42),(-128,30)):
        g += f'<line x1="{-w}" y1="{y}" x2="{w}" y2="{y}" stroke="{trim}" stroke-width="2.5"/>'
    return g + '</g>'

def nobori(x, color, mark="#fff"):
    return f'''<line x1="{x}" y1="40" x2="{x}" y2="182" stroke="#5b3d20" stroke-width="3"/>
<rect x="{x+1}" y="42" width="14" height="56" fill="{color}" stroke="{INK}" stroke-width="1.5"/>
<circle cx="{x+8}" cy="58" r="4" fill="{mark}"/>'''

def horse():
    b = "#8a5a35"
    return f'''<g>
<rect x="56" y="148" width="9" height="32" rx="3" fill="{b}" stroke="{INK}" stroke-width="2"/>
<rect x="72" y="150" width="9" height="30" rx="3" fill="{b}" stroke="{INK}" stroke-width="2"/>
<rect x="124" y="150" width="9" height="30" rx="3" fill="{b}" stroke="{INK}" stroke-width="2"/>
<rect x="140" y="148" width="9" height="32" rx="3" fill="{b}" stroke="{INK}" stroke-width="2"/>
<ellipse cx="102" cy="140" rx="54" ry="22" fill="{b}" stroke="{INK}" stroke-width="2.5"/>
<path d="M146 132 L164 96 L182 104 L176 116 L160 140 Z" fill="{b}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M150 126 L166 98 L160 96 L146 120 Z" fill="#3a2a1c"/>
<circle cx="172" cy="104" r="2.5" fill="{INK}"/>
<path d="M48 136 Q34 146 40 166" stroke="#3a2a1c" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M82 122 L122 122 L124 136 L80 136 Z" fill="#a8322d" stroke="{INK}" stroke-width="2"/>
</g>'''

def rider():
    # 馬上の武士（縮小）
    return f'''<g transform="translate(4 -20) scale(.96)">
<path d="M80 152 L84 108 L116 108 L120 152 Z" fill="#7a3b3b" stroke="{INK}" stroke-width="2.5"/>
<line x1="82" y1="120" x2="118" y2="120" stroke="#d4a93a" stroke-width="3"/><line x1="81" y1="132" x2="119" y2="132" stroke="#d4a93a" stroke-width="3"/>
<rect x="70" y="112" width="13" height="30" rx="6" fill="#7a3b3b" stroke="{INK}" stroke-width="2.5"/>
<rect x="117" y="112" width="13" height="30" rx="6" fill="#7a3b3b" stroke="{INK}" stroke-width="2.5"/>
<circle cx="124" cy="142" r="6" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>
{face(100, 88, 19)}
{kabuto("#4a3030", "#c9a23a")}
</g>
<line x1="138" y1="30" x2="126" y2="150" stroke="#7a5230" stroke-width="4" stroke-linecap="round"/>
<path d="M139 14 L144 32 L132 30 Z" fill="#cfd6dc" stroke="{INK}" stroke-width="2"/>
'''

def sun(cx=40, cy=42, r=18, color="#e8a33a"):
    rays = "".join(f'<line x1="{cx}" y1="{cy-r-6}" x2="{cx}" y2="{cy-r-14}" stroke="{color}" stroke-width="4" stroke-linecap="round" transform="rotate({a} {cx} {cy})"/>' for a in range(0,360,45))
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'

def cloud(x, y):
    return f'<path d="M{x} {y} q6 -12 18 -6 q8 -10 20 0 q12 -2 10 8 z" fill="#fff" opacity=".85"/>'

imgs = {}
imgs["rank0"] = svg(rice() + person("#8a9a6a", "#5d5545") + face() + straw_hat() + hoe(), "#e9f1d8", "#b9a46e")
imgs["rank1"] = svg(spear() + person("#5a6470", "#3d3a36", armor="#8a8f96") + face() + jingasa(), "#e7ecef")
imgs["rank2"] = svg(sashimono("#2f6b45") + spear() + person("#4f5e70", "#3d3a36", armor="#c9a23a") + face() + jingasa("#d4a93a"), "#e3efe6")
imgs["rank3"] = svg(cloud(20, 46) + horse() + rider(), "#f3e6d3")
imgs["rank4"] = svg(sashimono("#a8322d", "#fff", 70) + saihai() + person("#7a3b3b", "#3d3a36", armor="#d4a93a") + face() + kabuto("#3b2a2a"), "#f6e0dc")
imgs["rank5"] = svg(nobori(18, "#2c3a5a") + nobori(160, "#2c3a5a") + nobori(176, "#a8322d") + saihai() + person("#2c3a5a", "#3d3a36", armor="#d4a93a", haori="#a8322d") + face() + kabuto("#22283a", "#d4a93a", big=True), "#e2e6f0")
imgs["rank6"] = svg(cloud(18, 40) + cloud(140, 30) + castle(100, 178, 1.0), "#dfeaf3")
imgs["rank7"] = svg(sun(170, 38, 14, "#e8a33a") + nobori(10, "#a8322d") + nobori(176, "#a8322d") +
    '<ellipse cx="100" cy="182" rx="94" ry="16" fill="#9cbf7a"/>' + castle(100, 176, 1.0, gold=True), "#f5ead0")
imgs["rank8"] = svg(sun(100, 44, 22, "#f2b632") + nobori(8, "#a8322d") + nobori(24, "#2c3a5a") + nobori(160, "#2f6b45") + nobori(176, "#a8322d") +
    castle(100, 180, 0.82, gold=True) + '<text x="100" y="194" text-anchor="middle" font-size="16" font-weight="bold" fill="#a8322d" font-family="serif">天下統一</text>', "#fbe9b7", "#e0c46a")
# 謀反（炎と黒い影の武士）
imgs["betrayal"] = svg(
    '<path d="M20 182 Q30 120 50 140 Q56 100 76 120 Q84 70 104 112 Q118 80 128 120 Q146 96 152 140 Q170 118 180 182 Z" fill="#e8662d" opacity=".9"/>'
    '<path d="M44 182 Q56 140 70 154 Q82 120 100 146 Q116 126 126 156 Q140 140 156 182 Z" fill="#f4b43a"/>'
    f'<g opacity=".95">{person("#2b2118", "#2b2118", armor="#5a4a3a")}<circle cx="100" cy="86" r="20" fill="#2b2118"/>{kabuto("#2b2118", "#7a2a22")}</g>'
    '<path d="M86 84 L96 88 M114 84 L104 88" stroke="#f4b43a" stroke-width="3" stroke-linecap="round"/>'
    '<line x1="130" y1="146" x2="166" y2="76" stroke="#cfd6dc" stroke-width="5" stroke-linecap="round"/>', "#4a1f1a", "#2b1512")
# 後継誕生（おくるみの赤ちゃん）
imgs["heir"] = svg(
    '<circle cx="40" cy="40" r="6" fill="#f2b632"/><circle cx="160" cy="52" r="5" fill="#f2b632"/><circle cx="150" cy="28" r="4" fill="#f2b632"/>'
    '<path d="M50 150 Q50 96 100 96 Q150 96 150 150 Q150 176 100 176 Q50 176 50 150 Z" fill="#a8322d" stroke="#2b2118" stroke-width="2.5"/>'
    '<path d="M60 150 Q100 132 140 150" stroke="#d4a93a" stroke-width="4" fill="none"/>'
    '<path d="M62 162 Q100 146 138 162" stroke="#d4a93a" stroke-width="4" fill="none"/>'
    '<circle cx="100" cy="102" r="26" fill="#f3d2a9" stroke="#2b2118" stroke-width="2.5"/>'
    '<path d="M90 102 q3 -4 6 0 M104 102 q3 -4 6 0" stroke="#2b2118" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    '<path d="M96 114 Q100 118 104 114" stroke="#2b2118" stroke-width="2" fill="none" stroke-linecap="round"/>'
    '<circle cx="86" cy="110" r="4" fill="#f0a39a" opacity=".8"/><circle cx="114" cy="110" r="4" fill="#f0a39a" opacity=".8"/>'
    '<path d="M100 76 q-6 -10 2 -12" stroke="#2b2118" stroke-width="2.5" fill="none" stroke-linecap="round"/>', "#fbeee2")
for k, v in imgs.items():
    open(os.path.join(OUT, k + ".svg"), "w").write(v)
print(sorted(imgs))
