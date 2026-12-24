"""Draw assets/languages.svg: languages by bytes across NaNoBotCo's public repos.
Run: python3 tools/languages.py   (needs gh, signed in)"""
import datetime, json, subprocess, html
from collections import Counter

def gh(*a):
    return json.loads(subprocess.check_output(["gh", *a]))

repos = gh("repo", "list", "NaNoBotCo", "--visibility", "public", "--limit", "400", "--json", "name")
total = Counter()
for r in repos:
    total.update(gh("api", f"repos/NaNoBotCo/{r['name']}/languages"))
top = total.most_common(8)
s = sum(total.values())
COL = ["#d81f2c", "#e7c66c", "#cfc7d6", "#8f2a3a", "#b8962e", "#7a6f86", "#f2ecf7", "#5a4a2a"]
W, H = 560, 150
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">',
       f'<rect width="{W}" height="{H}" rx="8" fill="#0a080d"/>',
       f'<text x="24" y="34" fill="#e7c66c" font-size="17">Languages · {len(repos)} public repos · {datetime.date.today()}</text>']
x = 24
for i, (k, v) in enumerate(top):
    w = max(2, round((W - 48) * v / s))
    out.append(f'<rect x="{x}" y="50" width="{w}" height="10" fill="{COL[i]}"/>')
    x += w
for i, (k, v) in enumerate(top):
    cx, cy = 24 + (i % 4) * 132, 92 + (i // 4) * 30
    out.append(f'<circle cx="{cx+5}" cy="{cy-5}" r="5" fill="{COL[i]}"/>')
    out.append(f'<text x="{cx+16}" y="{cy}" fill="#cfc7d6" font-size="13">{html.escape(k)} {100*v/s:.1f}%</text>')
out.append("</svg>")
open("assets/languages.svg", "w").write("\n".join(out) + "\n")
print(top, s)
