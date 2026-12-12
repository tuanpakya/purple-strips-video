# Skrip P.E.S.TA — V34 Purple Whitening Strips (~50 s, 9:16)

Watak: wanita Melayu 20-an, tudung pink lembut, blaus krim. Suara = dialog terus klip LiveLah Omni.

| # | P.E.S.TA | Jenis | Ref | Dialog |
|---|---|---|---|---|
| 01 | P + E | Omni text 10 s | – | "Korang tau tak, gigi kuning ni buat aku segan nak senyum, lagi-lagi bila ambik gambar..." |
| 02 | S | Omni photo 15 s | kotak, strip | "Lepas tu aku cuba strip ungu V34 ni. Keringkan gigi dulu, tampal, biar tiga puluh minit ja. Lekat kuat, tak licin langsung." |
| 03 | T | Omni photo 15 s | hero, strip | "Weh serius, nampak lagi cerah! Senang pakai, sekarang aku dah berani senyum depan kamera." |
| 04 | A | Omni photo 10 s | set, kotak | "Harga murah gila, ada COD lagi. Cepat, klik beg kuning bawah ni sekarang!" |

Tuntutan jujur: kesan pembetulan warna (ungu neutralkan kuning), guna konsisten untuk hasil lebih jelas. Elak "putih kekal".

Job LiveLah: 01 aij_wjaJCHIf2xlQOtmk · 02 aij_ugFZbpgEhR_2qpko · 03 aij_EGjOZpl3ZooqsnrM · 04 aij_Xv8n_GKMgzzaJlMg

## v2 — multi-angle dalam 1 scene (`python tools/cantum.py 2`)
Setiap klip = satu lokasi, banyak sudut kamera (over-shoulder, makro, top-down, sisi, orbit, low-angle) + kilat putih & punch-in 1.08× pada setiap sambungan.

| # | P.E.S.TA | Sudut | Dialog |
|---|---|---|---|
| 01 | P + E | cermin over-shoulder → makro bibir → selfie low-angle → whip-pan wide ke katil | "Asyik segan ja nak senyum... gigi kuning ni memang jatuhkan confident aku!" |
| 02 | S | top-down meja → makro kupas strip → sisi tampal → dolly-in thumbs up | "Ni dia, strip ungu V34. Keringkan gigi, tampal, tunggu 30 minit ja. Lekat kuat, tak licin langsung!" |
| 03 | T | makro buka strip → over-shoulder cermin → orbit → push-in senyum | "Weh serius, nampak lagi cerah! Sekarang aku berani senyum depan kamera!" |
| 04 | A | low-angle hero kotak → makro produk berpusing → close-up tunjuk bawah | "Murah gila, ada COD lagi! Cepat, klik beg kuning bawah ni sekarang!" |

Job LiveLah: 01 aij_7GRgfj6-Z-MxegjL · 02 aij_kIW3H8ewm724vaND · 03 aij_Q4mttXwECD85FkV9 · 04 aij_zUAGdc8M0mzAl_Cs

## v3 — "Iklan TV melampau" gaya iklan lawak Thailand (`python tools/cantum.py 3`)
Inspirasi: kompilasi "Top 5 iklan Thailand" (anti-tsunami, kipas istana, Rexona ketiak keramat) + iklan Snack Jack (bom di padang → budak tenang makan snek → kad "kalau susah, ada jalan senang").
Formula: masalah kecil dibesar jadi bencana → orang sekeliling melampau tapi muka serius → twist penyelesaian simple (produk, babak tenang) → kad punchline hitam → produk + CTA.

| # | P.E.S.TA | Babak | Dialog |
|---|---|---|---|
| 01 | P | Pejabat: dia senyum, pancaran kuning macam spotlight, rakan silau, sorang jatuh kerusi slow-mo | "Aduh, mata aku!" |
| 02 | E | Pasukan keselamatan berperisai + cermin mata hitam masuk slow-mo, hulur cermin mata hitam | "Puan, tolong... jangan senyum." / "Aku cuma nak senyum ja..." |
| KAD | – | Kad hitam 2.6 s | "Masalah besar... penyelesaian KECIK." |
| 03 | S | Bilik tenang: top-down kotak, makro kupas, tampal, jam laju | "Strip ungu V34. Tampal, tunggu tiga puluh minit." |
| 04 | T + A | Pejabat: perisai siap sedia, dia senyum biasa cerah tanpa pancaran, semua tepuk tangan, tunjuk bawah | "Selamat!" / "Ada COD! Klik beg kuning bawah ni!" |

Job LiveLah: 01 aij_ChMXLWXGp7nYmT_T · 02 aij_Vfb89PHZ5HhGbQMw · 03 aij_UumOGUz65G_dx48O · 04 aij_tRHhheJvwYmpLh3K

## v4 — "Senyum Dia Bahaya!" versi GEMPAK (`python tools/cantum4.py`)
Maklum balas v3: tak gempak (bunyi/suntingan lemah, lawak kurang melampau, tempo lambat).
- K1 baharu: laser kuning dari gigi pecahkan tingkap, kertas meletup, rakan terpelanting, siren merah, sorok bawah meja pakai goggle (aij_uwuRY_bDYq33AjLM).
- Freeze-frame "PEKERJA #3: TUMBANG"; gegar skrin masa laser; kilat putih + punch-in tiap cut.
- SECURITY masuk slow-mo (klip v3/02, 1.15x) + bar merah "BREAKING NEWS • AMARAN: JANGAN PANDANG SENYUMAN DIA" (klip berita K2 ditolak LiveLah `unsafe_prompt` 2 kali).
- Kad "Masalah BESAR... penyelesaian KECIK." + bunyi cengkerik; babak strip tenang 1.3x.
- K3 baharu: perisai turun, ketua tabik hormat, confetti, CTA kotak (aij_fwT1PUtzt_M1C-7k).
- SFX (`sfx/`): boom, impact, whoosh, ding, huh, slip, error, riser, dundun, cricket, punch, yay, wow.

## v5 — "Senyum Dia Bahaya!" versi REALISTIK (`python tools/lut.py && python tools/cantum5.py`)
Maklum balas v4: nampak terlalu AI. Mahu suasana realistik, LUT, lighting semula jadi, gerak lebih gempak, banyak angle.
- Background: rujukan Google Images (tidak dipush) dijana semula guna Codex jadi plate foto telefon baharu: `bg/pejabat.jpg`, `bg/lobi.jpg`, `bg/pantry.jpg`, `bg/koridor.jpg`. Watak konsisten: `bg/watak.jpg`.
- Klip LiveLah jenis `photo` (rujukan plate + watak + kotak), gaya kamera telefon handheld, 5–6 angle sekali klip:
  - K1 pejabat: silau senyum, rakan tutup mata, merangkak bawah meja, topeng kimpalan, payung, kertas terbang (aij_5oThGwbRh-AKgbPO)
  - K2 koridor + lobi: pengawal berperisai, lampu suluh, orang sorok belakang pasu, dialog (aij_of1TjUldLNxMn20g)
  - K3 tandas: keluarkan kotak, tampal strip, jam 30 minit, senyum (aij_EgYMz6Dtze9W7xKX)
  - K4 pejabat: buka cermin mata hitam, tepuk + confetti kertas, pengawal tabik, kotak + CTA (aij_CRpe9LTmnTEC17gw)
- Grade: LUT `tools/filem-hangat.cube` (S-curve, hitam pudar, highlight oren, bayang teal, sat −8%) + chromashift, soften, vignette, grain, goyang handheld halus.
- Suntingan sama v4: freeze "PEKERJA #3: TUMBANG", gegar, bar BREAKING NEWS, kad punchline, SFX, CTA beg kuning. 46.8 s.
