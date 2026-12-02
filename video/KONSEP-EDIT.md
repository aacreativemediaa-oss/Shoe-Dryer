# Konsep Edit Video (ikut gaya Task 1 – diluluskan)

Gunakan konsep ini untuk setiap video VO/produk seterusnya, melainkan diminta lain.

## Audio
- **Voiceover asal JANGAN diubah**: tiada potongan, tiada tempo, tiada EQ/compressor/normalisasi, tiada naik/turun gain.
  Salin audio terus dari fail asal; semua visual ikut masa VO asal.
- Selepas render, sahkan VO: anjakan 0 sampel, gain ≈ 1.0 berbanding asal.
- Background music: ikut arahan (Task 1 = tiada).
- SFX (whoosh, swipe, pop, tick, ding, ka-ching, impact, hujan) diletak rendah supaya suara VO kekal jelas di atasnya
  (Task 1: SFX_GAIN 0.3).
- Langkah akhir: encode semula video ke H.264 sahaja, audio `-c:a copy` (tiada loudnorm).

## Transkrip & potongan
- Transkrip dengan Whisper (medium, bahasa `ms`, word timestamps). Betulkan ejaan (cth. "penggering" → "pengering").
- "Buang bahagian tak perlu" = buang visual yang tak berguna (skrin hitam, logo CapCut, bahagian unboxing/setup panjang),
  BUKAN memotong VO.

## Visual
- 1080x1920, 60fps. Footage B-roll tukar setiap ayat/frasa VO, dengan punch-in zoom + flash putih ringan di setiap cut.
- Klip iPhone HLG HDR mesti tone-map ke SDR bt709 dahulu (zscale + tonemap=hable), kalau tak renderer masuk laluan HDR.
- Hook (0–3s): soalan besar (Anton) + animasi ikon (cth. "KAKI TRAVEL?" + kapal terbang), kemudian "WAJIB BAWA BENDA NI!".
- Motion graphics ikut sebutan VO, di zon atas (y ≈ 330–1000):
  chip ✓ yang menyala bila disebut, kad ikon masalah, langkah 1-2-3, badge/dial nombor (0→120 minit, 0→48°C + mangga),
  perisai "tak rosak", starburst harga + cop "RUGI TAK GRAB!".
- CTA: kotak merah "SEBELUM HARGA NAIK!" → kad kuning "CHECK OUT SEKARANG kat beg kuning bawah ni" + ikon beg kuning + anak panah ke bawah.
- Palet: kuning #ffd60a, oren #ff6a1a, merah #ff2d3d, hijau #2bd96b, panel gelap rgba(8,10,20,.86). Font: Anton + Poppins 900.

## Caption
- Gaya karaoke, huruf besar, Poppins 900 ~62px, outline hitam, di y ≈ 1060 (tengah-bawah, dalam zon selamat TikTok).
- Pecah ikut ayat VO dan koma, maksimum 4 perkataan sebaris. Perkataan aktif melantun; kata kunci bertukar kuning.
- Caption berhenti bila kad CTA keluar (kad dah papar ayat sama).

## Teknikal HyperFrames
- Set keterlihatan klip secara eksplisit dalam timeline GSAP (render-path independent).
- Semak dengan `npx hyperframes check` + snapshot sebelum render; render `-f 60 -q delivery`.
- Rujukan projek: `video/task1/hyperframes-project/` (build.py + template.tpl).

## Varian tanpa VO (Task 3)
- Bila tiada fail VO: footage + teks skrin ikut skrip pengguna (hook / langkah / USP / CTA) + SFX.
- Langkah "Cara guna": senarai ringkas 2x2 di atas (aktif = kuning, selesai = hijau) + label besar "LANGKAH N" di tengah.
- Hanya guna ayat yang pengguna beri — jangan tambah dakwaan baru.
- Master audio (SFX sahaja) boleh dinormalkan ke -14 LUFS.

## Saiz grafik (diluluskan – Task 3 v3)
- Semua caption, overlay, kad dan animasi = **70% daripada saiz asal** template ini.
  - Caption langkah: label "LANGKAH N" 42px, teks utama Anton 67px (stroke 3px + bayang gelap), chip 25px.
  - Grafik lain dibungkus dalam `.sc { transform: scale(0.7) }` dengan transform-origin di bahagian atas grafik
    (kedudukan atas kekal, saiz mengecil ke bawah).
- Rujukan: `video/task3/hyperframes-project/index.html`.

## Format tulisan (TERKINI – guna untuk task seterusnya; mengatasi saiz di atas)
Saiz ditetapkan terus dalam CSS (tanpa `.sc { transform: scale(...) }`).

| Tulisan | Sebelum | Sekarang | Contoh elemen dalam template ini |
|---|---|---|---|
| Headline | 150px | **100px** | hook ("WAJIB BAWAK PERGI TRAVEL!"), "CARA GUNA", "GRAB CEPAT!", "SAIZ KOMPAK" |
| Sub-headline / pelekat | 70px | **47px** | "( PENGERING PORTABLE )", "HARGA TENGAH MURAH!", label "LANGKAH N", "SUHU DAH LOCK" |
| Caption | 60px | **40px** | teks caption / label langkah di tengah skrin |
| Nombor besar (cth. heart rate) | 96px | **64px** | kaunter 48°C, dial 120 / 30 minit |
| Chip, nama warna, label zon | 28px | **19px** | chip KASUT/STOKIN/BAJU, item senarai langkah, pill kecil |

## Caption vs grafik (diluluskan – Task 4)
- Kalau tulisan dah ada pada grafik/overlay di atas, **jangan ulang dalam caption**: buang chunk caption itu
  (dalam build.py: senarai `DUP`). Caption hanya untuk bahagian VO yang tiada teks grafik.

## Rentak point (diluluskan – Task 6)
- Jangan tukar point terlalu cepat: setiap langkah/USP dipegang ~3–4 saat, dan teks mesti kekal **sekurang-kurangnya
  1 saat** selepas siap muncul sebelum tukar ke point seterusnya.

## Proportion infografik & teks (TERKINI – ikut video contoh V-Stepper; mengatasi format tulisan sebelum ini)
Diukur dari video contoh (kanvas 1080x1920; saiz font dikira dari tinggi huruf: Anton cap = 0.859em, Poppins 900 cap = 0.713em).

| Elemen | Saiz |
|---|---|
| Headline utama (Anton) | **100px** |
| Headline kedua (Anton) | **75px** |
| Sub-headline / pelekat (Anton, latar warna, bayang keras 8px) | **64px** |
| Nombor data (cth. 55KG / ±110) | **64px** |
| Nombor hero (cth. 2027, 5.9KG, 48°C, 120) | **92px** |
| Chip (Poppins 900, tinggi ~66px, bulatan ikon 42px) | **34px** |
| Label kecil panel (Poppins 900, letter-spacing 0.15em) | **24px** |
| Nota kaki (Poppins 700) | ~21px |
| Caption VO | 40px |

- Panel/kad infografik besar: lebar ~600–880px (sehingga ~80% skrin), radius ~30px, latar gelap lut sinar,
  bayang keras di bawah (0 12px 0 hitam). Kandungan di tengah, bermula sekitar y 300–440.
- Rujukan pelaksanaan: `video/task6/hyperframes-project/index.html` (pembolehubah CSS `--t-*`).

## Rentak bacaan (TERKINI – Task 6 v3; mengatasi "Rentak point" di atas)
- Setiap step: **5.5–6 saat**; setiap USP: **5–5.5 saat**; CTA: **~5 saat**; hook ~3 saat.
- Elemen dalam satu point muncul berperingkat, dan point kekal sekurang-kurangnya ~2 saat selepas elemen terakhir muncul.
- Kalau shot footage terlalu pendek, perlahankan (setpts + minterpolate blend) atau sambung dengan shot kedua yang sepadan.

## Footage (TERKINI – Task 6 v4; mengatasi "Rentak bacaan" di atas)
- **Satu shot sahaja untuk setiap point**; jangan tukar shot banyak kali dalam satu point.
- Footage dimainkan lama pada kelajuan asal (pilih shot yang cukup panjang; elak slow-mo).
- **Tiada close-up**: pilih shot lebar/medium; tiada punch-in/zoom pada footage (hanya flash lembut pada cut).
- Panjang setiap point ~4.5–5.5s (hook ~3s) — footage yang lama, bukan point yang dipanjangkan.

## Format D – hook + pills sahaja (TERKINI, ikut PDF "Format Edit Video Pismire (Terkini)")
Bila video dah siap diedit (ada VO) dan diminta hook & pills sahaja: ikut PDF tersebut sepenuhnya
(headline 72px stroke 8px, sub-hook pink 40px, pill Montserrat 900 35px dengan ikon bulat 50px, pill beg kuning 40px
hanya bila VO sebut "beg kuning"; video asal tidak dipotong/zoom/kilatan; SFX ikut jadual volume PDF, pop 0.11;
hantar contoh gambar dan tunggu "ok" sebelum render; output ~22 Mbps 2-pass, 60fps, muat naik melalui Git LFS).
Rujukan pelaksanaan: `video/task8/hyperframes-project/index.html`.

Nota semakan SSIM: video asal Pismire boleh jadi VFR (cth. 60.05fps). Tukar video asal ke CFR 60fps dahulu
(`-vsync cfr -r 60`) dan bandingkan ikut indeks frame (`setpts=N/60/TB`); kalau tidak, frame lari 1 dan SSIM nampak rendah.

## Captions basic dalam Format D (diluluskan – Task 9)
- Bila diminta "captions basic": Anton **25px**, **putih dengan stroke hitam sahaja** (tiada warna aktif/kata kunci),
  **huruf biasa macam ayat** dengan tanda baca (cth. "Pengering kasut ni memang berbaloi."), tengah skrin (top ~1150px).
- Ayat hook tidak diberi caption. Rujukan: `video/task9/hyperframes-project/`.
