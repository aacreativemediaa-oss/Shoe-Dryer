"""Task 21 (Format D, Task 10 style): hook top 330, pills 30px centred on screen, no captions."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 34.34
s = open(os.path.join(HERE, "index_base.html.keep")).read()   # Format D template (task 8)

CHK = '<svg viewBox="0 0 30 30"><path d="M6 15 l6 6 l12-13" fill="none" stroke="#111" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BOLT = '<svg viewBox="0 0 30 30"><path d="M17 3 L7 17 H14 L12 27 L23 12 H16 Z" fill="#111"/></svg>'
WARN = '<svg viewBox="0 0 30 30"><path d="M15 3 L28 26 H2 Z" fill="#ff3b30"/><rect x="13.5" y="10" width="3" height="9" rx="1.5" fill="#fff"/><circle cx="15" cy="22" r="1.8" fill="#fff"/></svg>'

HOOK_L1, HOOK_L2, SUBHOOK = "Set 30 minit je", "terus kering!", "Baju lembab pun kering"
SUB_T, HOOK_END = 1.28, 5.381
GROUPS = [  # (start, end, [(id, time, text, kind)])  kind: c=check, b=bolt, r=red warning
    (5.381, 8.82, [("a1", 5.50, "SUHU LOCK 48&deg;C", "c"), ("a2", 7.74, "MACAM JEMUR KAT LUAR", "c")]),
    (8.82, 11.70, [("b1", 10.24, "SUHU TETAP KONSISTEN", "c")]),
    (11.70, 17.16, [("c1", 13.58, "MAKSIMUM 120 MINIT", "c"), ("c2", 16.34, "AUTO OFF SENDIRI", "c")]),
    (17.16, 18.30, [("d1", 17.16, "MUDAH SANGAT", "b")]),
    (18.30, 24.96, [("e1", 19.14, "BAJU", "c"), ("e2", 21.24, "KASUT", "c"), ("e3", 21.78, "STOKIN", "c"), ("e4", 22.70, "TOPI", "c"), ("e5", 23.92, "HELMET KEPAM", "c")]),
    (24.96, 28.82, [("f1", 25.88, "PAKAI DALAM RUMAH", "c"), ("f2", 27.48, "BAWA PERGI TRAVEL", "c")]),
    (28.82, 31.28, [("g1", 29.26, "HARGA TENGAH MURAH", "c"), ("g2", 30.42, "RUGI TAK GRAB", "r")]),
    (31.28, TOTAL, [("h1", 31.86, "CHECK OUT TERUS", "c")]),
]
BEG_T = 32.68   # VO "check out terus dekat beg kuning bawah ni" -> template pill TEKAN BEG KUNING
CUTS = [5.381, 11.897, 19.953, 21.999, 23.631, 26.780, 31.532, 32.415]  # reference only (no SFX)

# ---------- pill groups ----------
a = s.index("      <!-- PILL GROUPS -->"); b = s.index("      <!-- CTA beg kuning")
blocks = ["      <!-- PILL GROUPS -->"]
for gi, (st, en, pills) in enumerate(GROUPS):
    items = []
    for pid, t, txt, k in pills:
        cls = "pill red" if k == "r" else "pill"
        ic = WARN if k == "r" else (BOLT if k == "b" else CHK)
        items.append(f'        <span class="{cls}" id="{pid}"><span class="ic">{ic}</span>{txt}</span>')
    blocks.append(f'      <div id="grp{gi+1}" class="layer clip" data-start="{st}" data-duration="{en - st:.2f}"><div class="pills">\n' + "\n".join(items) + "\n      </div></div>")
s = s[:a] + "\n".join(blocks) + "\n\n" + s[b:]

# ---------- hook ----------
s = re.sub(r'<div id="gHook" class="layer clip" data-start="0" data-duration="[0-9.]+">', f'<div id="gHook" class="layer clip" data-start="0" data-duration="{HOOK_END}">', s)
s = s.replace('Pengering portable<br /><span class="l2">baru restock!</span>', f'{HOOK_L1}<br /><span class="l2">{HOOK_L2}</span>')
s = s.replace('<span id="subhook">Boleh keringkan semua ni!</span>', f'<span id="subhook">{SUBHOOK}</span>')
s = s.replace('tl.from("#subhook", { x: -900, duration: 0.3, ease: "power3.out" }, 2.02);', f'tl.from("#subhook", {{ x: -900, duration: 0.3, ease: "power3.out" }}, {SUB_T});')
s = s.replace('tl.to("#subhook", { scale: 1.08, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 2.34);', f'tl.to("#subhook", {{ scale: 1.08, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {SUB_T + 0.34:.2f});')
# hook lowered a little: top 230 -> 330
s = s.replace("#hook { position: absolute; left: 60px; right: 60px; top: 230px; text-align: center; }",
              "#hook { position: absolute; left: 60px; right: 60px; top: 330px; text-align: center; }")
# pills 30px (icon scaled 50->43 with the text); user: raised like task 20 (centre 960 -> 670); beg kuning pill stays at template position
s = s.replace(".pills { position: absolute; left: 50px; right: 50px; top: 230px; display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; }",
              ".pills { position: absolute; left: 50px; right: 50px; top: 670px; transform: translateY(-50%); display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; }")
s = s.replace("font-weight: 900; font-size: 35px; line-height: 1; padding: 8px 26px 8px 8px;", "font-weight: 900; font-size: 30px; line-height: 1; padding: 7px 22px 7px 7px;")
s = s.replace(".pill .ic { width: 50px; height: 50px;", ".pill .ic { width: 43px; height: 43px;")
s = s.replace(".pill .ic svg { width: 30px; height: 30px; }", ".pill .ic svg { width: 26px; height: 26px; }")
s = s.replace("/* Format D (Pismire, terkini): headline hook 72px, sub-hook 40px, pill 35px, pill CTA 40px */",
              "/* Format D (Pismire, terkini) – task 10: headline hook 72px (top 330), sub-hook 40px, pill 30px centred, pill CTA 40px */")

# ---------- beg kuning ----------
s = re.sub(r'<div id="gBeg" class="layer clip" data-start="[0-9.]+" data-duration="[0-9.]+">', f'<div id="gBeg" class="layer clip" data-start="{BEG_T}" data-duration="{TOTAL - BEG_T:.2f}">', s)
s = s.replace('pop("#begPill span", 41.22);', f'pop("#begPill span", {BEG_T});')
s = s.replace('tl.from("#begArrow", { opacity: 0, duration: 0.15 }, 41.4);', f'tl.from("#begArrow", {{ opacity: 0, duration: 0.15 }}, {BEG_T + 0.18:.2f});')
s = s.replace('tl.to("#begArrow", { y: 22, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }, 41.4);', f'tl.to("#begArrow", {{ y: 22, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {BEG_T + 0.18:.2f});')
a = s.index("      [[\"#a1\""); b = s.index("].forEach(([s, t]) => pop(s, t));") + len("].forEach(([s, t]) => pop(s, t));")
lst = ", ".join(f'["#{p[0]}", {p[1]}]' for g in GROUPS for p in g[2])
s = s[:a] + f"      [{lst}].forEach(([s, t]) => pop(s, t));" + s[b:]
s = s.replace('data-duration="44.6"', f'data-duration="{TOTAL}"').replace("st + du < 44.6 - 0.001", f"st + du < {TOTAL} - 0.001")

# ---------- SFX: none (user brief: hook + pills only) - audio = original stream only ----------
A = []
s = re.sub(r'\n      <audio id="s\d+"[^\n]*', "", s)
tags = "\n      ".join(f'<audio id="s{i}" src="assets/sfx/{f}.wav" data-start="{t}" data-duration="{d}" data-volume="{v}"></audio>' for i, (f, t, d, v) in enumerate(A))
s = s.replace('data-volume="1"></audio>', 'data-volume="1"></audio>\n      ' + tags, 1)
open(os.path.join(HERE, "index.html"), "w").write(s)
print(len(A), "sfx;", sum(len(g[2]) for g in GROUPS), "pills")
