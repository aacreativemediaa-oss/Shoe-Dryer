"""Task 9 (Format D + captions basic 20px). Rebuilds index.html from the task 8 Format D template."""
import json, re, html, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 37.13
s = open(os.path.join(HERE, "index.html")).read() if os.path.exists(os.path.join(HERE, "index_base.html.keep")) is False else open(os.path.join(HERE, "index_base.html.keep")).read()
if not os.path.exists(os.path.join(HERE, "index_base.html.keep")):
    open(os.path.join(HERE, "index_base.html.keep"), "w").write(s)

CHK = '<svg viewBox="0 0 30 30"><path d="M6 15 l6 6 l12-13" fill="none" stroke="#111" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BOLT = '<svg viewBox="0 0 30 30"><path d="M17 3 L7 17 H14 L12 27 L23 12 H16 Z" fill="#111"/></svg>'
WARN = '<svg viewBox="0 0 30 30"><path d="M15 3 L28 26 H2 Z" fill="#ff3b30"/><rect x="13.5" y="10" width="3" height="9" rx="1.5" fill="#fff"/><circle cx="15" cy="22" r="1.8" fill="#fff"/></svg>'

HOOK_END = 3.36
GROUPS = [  # (start, end, [(id, time, text, kind)])
    (3.36, 10.36, [("a1", 3.90, "TOPI", "c"), ("a2", 4.54, "HELMET", "c"), ("a3", 5.58, "STOKIN", "c"), ("a4", 6.74, "BAJU", "c"), ("a5", 9.70, "MUDAH GILA", "c")]),
    (10.36, 17.26, [("b1", 11.64, "POWER 200W SAHAJA", "b"), ("b2", 15.48, "1 JAM &plusmn; 10 SEN", "c"), ("b3", 16.56, "JIMAT SANGAT", "c")]),
    (17.26, 23.94, [("c1", 18.10, "GUNA KAT RUMAH", "c"), ("c2", 19.86, "SENANG BAWA TRAVEL", "c"), ("c3", 21.76, "SAIZ KOMPAK", "c"), ("c4", 23.32, "MUDAH SIMPAN DALAM BAG", "c")]),
    (23.94, 29.52, [("d1", 26.10, "SUHU LOCK 48&deg;C", "c"), ("d2", 29.06, "KAIN TAK ROSAK", "c")]),
    (29.52, 33.40, [("f1", 30.44, "BARANG TENGAH LARIS", "r"), ("f2", 31.80, "STOK GERAK LAJU", "r"), ("f3", 32.56, "SEBELUM SOLD OUT", "r")]),
    (33.40, TOTAL, [("h1", 34.82, "CHECK OUT TERUS", "c")]),
]
BEG_T = 34.30
CUTS = [3.612, 5.897, 7.064, 12.998, 15.998, 18.015, 19.23, 24.6465, 29.5963, 32.32, 34.1533]

# ---------- rebuild pill groups ----------
a = s.index("      <!-- PILL GROUPS -->"); b = s.index("      <!-- CTA beg kuning")
blocks = ["      <!-- PILL GROUPS -->"]
for gi, (st, en, pills) in enumerate(GROUPS):
    items = []
    for pid, t, txt, k in pills:
        cls = "pill red" if k == "r" else "pill"
        ic = WARN if k == "r" else (BOLT if k == "b" else CHK)
        items.append(f'        <span class="{cls}" id="{pid}"><span class="ic">{ic}</span>{txt}</span>')
    blocks.append(f'      <div id="g{gi+1}" class="layer clip" data-start="{st}" data-duration="{en - st:.2f}"><div class="pills">\n' + "\n".join(items) + "\n      </div></div>")
s = s[:a] + "\n".join(blocks) + "\n\n" + s[b:]

# hook text + timing
s = re.sub(r'<div id="gHook" class="layer clip" data-start="0" data-duration="[0-9.]+">', f'<div id="gHook" class="layer clip" data-start="0" data-duration="{HOOK_END}">', s)
s = s.replace('Pengering portable<br /><span class="l2">baru restock!</span>', 'Pengering kasut portable<br /><span class="l2">baru restock!</span>')
s = s.replace('<span id="subhook">Boleh keringkan semua ni!</span>', '<span id="subhook">Bukan setakat kasut je!</span>')
s = s.replace('tl.from("#subhook", { x: -900, duration: 0.3, ease: "power3.out" }, 2.02);', 'tl.from("#subhook", { x: -900, duration: 0.3, ease: "power3.out" }, 2.06);')
s = s.replace('tl.to("#subhook", { scale: 1.08, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 2.34);', 'tl.to("#subhook", { scale: 1.08, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 2.4);')
# beg kuning
s = re.sub(r'<div id="gBeg" class="layer clip" data-start="[0-9.]+" data-duration="[0-9.]+">', f'<div id="gBeg" class="layer clip" data-start="{BEG_T}" data-duration="{TOTAL - BEG_T:.2f}">', s)
s = s.replace('pop("#begPill span", 41.22);', f'pop("#begPill span", {BEG_T});')
s = s.replace('tl.from("#begArrow", { opacity: 0, duration: 0.15 }, 41.4);', f'tl.from("#begArrow", {{ opacity: 0, duration: 0.15 }}, {BEG_T + 0.18:.2f});')
s = s.replace('tl.to("#begArrow", { y: 22, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }, 41.4);', f'tl.to("#begArrow", {{ y: 22, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {BEG_T + 0.18:.2f});')
# pill pop list
a = s.index("      [[\"#a1\""); b = s.index("].forEach(([s, t]) => pop(s, t));") + len("].forEach(([s, t]) => pop(s, t));")
lst = ", ".join(f'["#{p[0]}", {p[1]}]' for g in GROUPS for p in g[2])
s = s[:a] + f"      [{lst}].forEach(([s, t]) => pop(s, t));" + s[b:]
# totals
s = s.replace('data-duration="44.6"', f'data-duration="{TOTAL}"').replace("st + du < 44.6 - 0.001", f"st + du < {TOTAL} - 0.001")

# ---------- captions basic 20px (hook sentences 1-2 not captioned) ----------
TX = json.load(open(os.path.join(HERE, "tx.json")))
FIX = {"bit": "beg"}
sents = [[[x[0], x[1], FIX.get(x[2].strip(), x[2].strip())] for x in seg["w"]] for seg in TX][2:]
KEY = {"topi,", "helmet,", "stokin", "baju", "mudah", "200w", "sahaja", "10", "sen", "jimat", "rumah,", "travel", "kompak", "bag",
       "48", "lock", "rosak", "laris", "laju", "sold", "out", "beg", "kuning", "check", "terus"}
chunks = []
for sw in sents:
    k = math.ceil(len(sw) / 5); n = len(sw); i = 0
    for z in [n // k + (1 if j < n % k else 0) for j in range(k)]:
        chunks.append(sw[i:i + z]); i += z
cap_html, cap_js = [], []
for ci, c in enumerate(chunks):
    st = c[0][0]
    en = min(chunks[ci + 1][0][0] if ci + 1 < len(chunks) else c[-1][1] + 0.6, TOTAL)
    spans = []
    for wi, w in enumerate(c):
        cls = "cw key" if w[2].lower() in KEY else "cw"
        spans.append(f'<span class="{cls}" id="w{ci}_{wi}">{html.escape(w[2].rstrip(",.?").upper())}</span>')
        cap_js.append(f'tl.set("#w{ci}_{wi}", {{ className: "{cls} on" }}, {w[0]:.3f});')
    cap_html.append(f'<div class="cap clip" id="cap{ci}" data-start="{st:.3f}" data-duration="{en - st:.3f}">' + " ".join(spans) + "</div>")
s = re.sub(r"\n      <!--CAPTIONS-->.*?<!--/CAPTIONS-->", "", s, flags=re.S)
s = s.replace("      <!-- AUDIO:", "      <!--CAPTIONS-->\n      " + "\n      ".join(cap_html) + "\n      <!--/CAPTIONS-->\n\n      <!-- AUDIO:")
s = re.sub(r"\n      /\*CAPJS\*/.*?/\*/CAPJS\*/", "", s, flags=re.S)
s = s.replace("      /* explicit clip visibility", "      /*CAPJS*/\n      " + "\n      ".join(cap_js) + "\n      /*/CAPJS*/\n\n      /* explicit clip visibility")
if ".cap {" not in s:
    s = s.replace("    </style>", """      /* captions basic: 20px Anton, black stroke, active word yellow, keyword green */
      .cap { position: absolute; top: 1150px; bottom: auto; left: 140px; right: 140px; height: auto; text-align: center;
             font-family: "Anton", sans-serif; font-size: 20px; line-height: 1.3; letter-spacing: 0.02em; }
      .cw { color: #fff; -webkit-text-stroke: 4px #000; paint-order: stroke fill; text-shadow: 0 0 6px rgba(0,0,0,0.95), 0 2px 10px rgba(0,0,0,0.8); }
      .cw.key { color: var(--neon); }
      .cw.on { color: var(--yellow); }
    </style>""")

# ---------- SFX (Format D volumes) ----------
pills_t = [p[1] for g in GROUPS for p in g[2]] + [BEG_T]
A = [("impact", 0.0, 1.2, 0.035), ("whoosh", 2.06, 0.55, 0.07), ("whoosh", BEG_T, 0.55, 0.07)]
A += [("swipe", round(c - 0.05, 3), 0.3, 0.06) for c in CUTS]
A += [("pop", t, 0.12, 0.11) for t in pills_t]
A += [("zap", t, 0.22, 0.05) for g in GROUPS for (pid, t, txt, k) in g[2] if k == "r"]
A += [("kaching", 16.56, 1.3, 0.09)]
s = re.sub(r'\n      <audio id="s\d+"[^\n]*', "", s)
tags = "\n      ".join(f'<audio id="s{i}" src="assets/sfx/{f}.wav" data-start="{t}" data-duration="{d}" data-volume="{v}"></audio>' for i, (f, t, d, v) in enumerate(A))
s = s.replace('data-volume="1"></audio>', 'data-volume="1"></audio>\n      ' + tags, 1)
open(os.path.join(HERE, "index.html"), "w").write(s)
print(len(chunks), "caption chunks;", len(A), "sfx")
print([" ".join(w[2] for w in c) for c in chunks])
