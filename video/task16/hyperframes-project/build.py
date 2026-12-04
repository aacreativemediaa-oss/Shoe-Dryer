"""Task 16 (Format D, Task 10 style): hook top 330, pills 30px centred on screen, no captions.
Source has no VO (ambient sound only) -> original audio copied untouched; hook/pill text + timings given by the user per shot."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 49.13
s = open(os.path.join(HERE, "index_base.html.keep")).read()   # Format D template (task 8)

CHK = '<svg viewBox="0 0 30 30"><path d="M6 15 l6 6 l12-13" fill="none" stroke="#111" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

HOOK_L1, HOOK_L2, SUBHOOK = "Wajib bawak", "travel", "Pengering portable"
SUB_T = 1.0
HOOK_END = 5.417
GROUPS = [  # (start, end, [(id, time, text)])  - user brief, snapped to the shot cuts
    (5.417, 8.00, [("a1", 5.417, "STEP 1: TEGAKKAN BATANG")]),
    (8.00, 13.133, [("b1", 8.00, "STEP 2: MASUKKAN PLUG")]),
    (13.133, 18.00, [("c1", 13.133, "STEP 3: MASUKKAN KASUT")]),
    (18.00, 25.470, [("d1", 18.00, "STEP 4: SET TIMER PENGERING"), ("d2", 21.00, "MAKSIMUM PEMASA 120 MINIT")]),
    (25.470, 28.763, [("e1", 25.470, "SUHU LOCK PADA 48 DARJAH CELSIUS")]),
    (28.763, 35.073, [("f1", 28.763, "BOLEH KERINGKAN BAJU")]),
    (35.073, 38.094, [("k1", 35.073, "STOKIN")]),
    (38.094, 41.133, [("h1", 38.094, "GLOVES")]),
    (41.133, 44.100, [("i1", 41.133, "HELMET / TOPI")]),
    (44.100, 46.700, [("j1", 44.100, "SAIZ KOMPAK SENANG SIMPAN DALAM BEG")]),
]
CTA_T, CTA_TXT = 46.700, "Tengah murah. Rugi tak grab!"
CUTS = [5.417, 10.366, 13.133, 23.587, 25.470, 28.763, 32.748, 35.073, 38.094, 41.133, 44.100, 46.700]  # 44.35 skipped (0.25s blip)

# ---------- pill groups ----------
a = s.index("      <!-- PILL GROUPS -->"); b = s.index("      <!-- CTA beg kuning")
blocks = ["      <!-- PILL GROUPS -->"]
for gi, (st, en, pills) in enumerate(GROUPS):
    items = [f'        <span class="pill" id="{pid}"><span class="ic">{CHK}</span>{txt}</span>' for pid, t, txt in pills]
    blocks.append(f'      <div id="grp{gi+1}" class="layer clip" data-start="{st}" data-duration="{en - st:.3f}"><div class="pills">\n' + "\n".join(items) + "\n      </div></div>")
s = s[:a] + "\n".join(blocks) + "\n\n" + s[b:]

# ---------- hook + sub-hook (user: sub-hook "pengering portable") ----------
s = re.sub(r'<div id="gHook" class="layer clip" data-start="0" data-duration="[0-9.]+">', f'<div id="gHook" class="layer clip" data-start="0" data-duration="{HOOK_END}">', s)
s = s.replace('Pengering portable<br /><span class="l2">baru restock!</span>', f'{HOOK_L1}<br /><span class="l2">{HOOK_L2}</span>')
s = s.replace('<span id="subhook">Boleh keringkan semua ni!</span>', f'<span id="subhook">{SUBHOOK}</span>')
s = s.replace('tl.from("#subhook", { x: -900, duration: 0.3, ease: "power3.out" }, 2.02);', f'tl.from("#subhook", {{ x: -900, duration: 0.3, ease: "power3.out" }}, {SUB_T});')
s = s.replace('tl.to("#subhook", { scale: 1.08, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 2.34);', f'tl.to("#subhook", {{ scale: 1.08, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {SUB_T + 0.32:.2f});')
s = s.replace("/* hook: zoom in from frame 0 + 0.3s screen shake; sub-hook enters from the left on \"Boleh\", pulses */",
              "/* hook: zoom in from frame 0 + 0.3s screen shake; sub-hook enters from the left after the hook lands, pulses */")
s = s.replace("#hook { position: absolute; left: 60px; right: 60px; top: 230px; text-align: center; }",
              "#hook { position: absolute; left: 60px; right: 60px; top: 330px; text-align: center; }")
s = s.replace(".pills { position: absolute; left: 50px; right: 50px; top: 230px; display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; }",
              ".pills { position: absolute; left: 50px; right: 50px; top: 960px; transform: translateY(-50%); display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; }")
s = s.replace("font-weight: 900; font-size: 35px; line-height: 1; padding: 8px 26px 8px 8px;", "font-weight: 900; font-size: 30px; line-height: 1; padding: 7px 22px 7px 7px;")
s = s.replace(".pill .ic { width: 50px; height: 50px;", ".pill .ic { width: 43px; height: 43px;")
s = s.replace(".pill .ic svg { width: 30px; height: 30px; }", ".pill .ic svg { width: 26px; height: 26px; }")
s = s.replace("/* Format D (Pismire, terkini): headline hook 72px, sub-hook 40px, pill 35px, pill CTA 40px */",
              "/* Format D (Pismire, terkini) – task 10 style: headline hook 72px (top 330), pill 30px centred, pill CTA 40px */")

# ---------- CTA: yellow CTA pill (40px) centred where the pills sit; no arrow (no "beg kuning" in brief) ----------
s = s.replace("#begWrap { position: absolute; left: 300px; top: 1250px; width: 0; }",
              "#begWrap { position: absolute; left: 540px; top: 960px; width: 0; }")
s = s.replace("#begPill { position: absolute; left: -210px; width: 420px; text-align: center; }",
              "#begPill { position: absolute; left: -500px; width: 1000px; text-align: center; transform: translateY(-50%); }")
s = re.sub(r'<div id="gBeg" class="layer clip" data-start="[0-9.]+" data-duration="[0-9.]+">', f'<div id="gBeg" class="layer clip" data-start="{CTA_T}" data-duration="{TOTAL - CTA_T:.3f}">', s)
s = s.replace('<div id="begPill"><span>Tekan beg kuning</span></div>', f'<div id="begPill"><span>{CTA_TXT}</span></div>')
s = re.sub(r'\n\s*<svg id="begArrow".*?</svg>', "", s)
s = s.replace("<!-- CTA beg kuning (VO: \"tekan beg kuning\") -->", "<!-- CTA (user brief) -->")
s = s.replace('pop("#begPill span", 41.22);', f'pop("#begPill span", {CTA_T}); tl.to("#begPill span", {{ scale: 1.06, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {CTA_T + 0.4:.2f});')
s = s.replace('      tl.from("#begArrow", { opacity: 0, duration: 0.15 }, 41.4);\n', '')
s = s.replace('      tl.to("#begArrow", { y: 22, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }, 41.4);\n', '')
s = s.replace("/* beg kuning */", "/* CTA */")
a = s.index("      [[\"#a1\""); b = s.index("].forEach(([s, t]) => pop(s, t));") + len("].forEach(([s, t]) => pop(s, t));")
lst = ", ".join(f'["#{p[0]}", {p[1]}]' for g in GROUPS for p in g[2])
s = s[:a] + f"      [{lst}].forEach(([s, t]) => pop(s, t));" + s[b:]
s = s.replace('data-duration="44.6"', f'data-duration="{TOTAL}"').replace("st + du < 44.6 - 0.001", f"st + du < {TOTAL} - 0.001")
s = s.replace("<!-- AUDIO: original VO 100% untouched; SFX always below VO -->", "<!-- AUDIO: original audio (no VO, ambient) 100% untouched; SFX kept below it -->")

# ---------- SFX (Format D volumes x G: source audio is quieter than a VO track) ----------
G = 0.6
pills_t = [p[1] for g in GROUPS for p in g[2]]
A = [("impact", 0.0, 1.2, 0.035), ("whoosh", SUB_T, 0.55, 0.07), ("whoosh", CTA_T, 0.55, 0.07), ("kaching", CTA_T + 0.3, 1.3, 0.09)]
A += [("swipe", round(c - 0.05, 3), 0.3, 0.06) for c in CUTS]
A += [("pop", t, 0.12, 0.11) for t in pills_t]
A += [("tick", 18.30, 0.05, 0.10), ("tick", 18.60, 0.05, 0.10), ("tick", 18.90, 0.05, 0.10), ("ding", 21.0, 1.3, 0.07)]
A = [(f, t, d, round(v * G, 4)) for f, t, d, v in A]
s = re.sub(r'\n      <audio id="s\d+"[^\n]*', "", s)
tags = "\n      ".join(f'<audio id="s{i}" src="assets/sfx/{f}.wav" data-start="{t}" data-duration="{d}" data-volume="{v}"></audio>' for i, (f, t, d, v) in enumerate(A))
s = s.replace('data-volume="1"></audio>', 'data-volume="1"></audio>\n      ' + tags, 1)
assert s.count(SUBHOOK) == 1 and "begArrow" not in s.split("<body>")[1]
open(os.path.join(HERE, "index.html"), "w").write(s)
print(len(A), "sfx;", sum(len(g[2]) for g in GROUPS), "pills")
