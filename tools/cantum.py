"""Cantum 4 klip LiveLah (P.E.S.TA) + sari kata + hook + CTA beg kuning.
Guna: python tools/cantum.py [1|2]   (1 = PurpleStrips-v1, 2 = v2 multi-angle + flash/punch-in)
"""
import subprocess, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
V = sys.argv[1] if len(sys.argv) > 1 else "1"
OUT = os.path.join(os.path.dirname(ROOT), f"PurpleStrips-v{V}.mp4")
SRC = {"1": "klip", "2": "klip2", "3": "klip3"}[V]
WM = (855,1695,95,90)  # tanda air ✦ LiveLah

# (klip, mula, tamat, kotak delogo x,y,w,h, tetingkap cakap (a,b) relatif klip, dialog dipecah)
KLIP1 = [
 ("01", 0.0, 9.0, (855,1695,95,90), (1.8, 8.4),
  ["Korang tau tak,", "gigi kuning ni", "buat aku SEGAN", "nak senyum...", "lagi-lagi bila", "ambik gambar"]),
 ("02", 0.0, 15.0, (860,1590,215,195), (0.6, 13.8),
  ["Lepas tu aku cuba", "strip UNGU V34 ni", "Keringkan gigi dulu,", "tampal...", "biar 30 MINIT ja", "Lekat kuat,", "tak licin langsung"]),
 ("03", 0.0, 12.0, (855,1695,95,90), (2.8, 11.1),
  ["Weh serius,", "nampak lagi CERAH!", "Senang pakai,", "sekarang aku berani", "senyum depan kamera"]),
 ("04", 0.0, 10.0, (855,1695,95,90), (0.5, 8.8),
  ["Harga MURAH gila,", "ada COD lagi!", "Cepat, klik", "BEG KUNING", "bawah ni sekarang!"]),
]

KLIP2 = [
 ("01", 0.0, 9.6, WM, (2.2, 9.0),
  ["Asyik SEGAN ja", "nak senyum...", "gigi kuning ni", "memang jatuhkan", "confident aku!"]),
 ("02", 0.0, 15.0, WM, (0.6, 13.8),
  ["Ni dia,", "strip UNGU V34", "Keringkan gigi,", "tampal...", "tunggu 30 MINIT ja", "Lekat kuat,", "tak licin langsung!"]),
 ("03", 0.0, 12.5, WM, (3.9, 11.5),
  ["Weh serius,", "nampak lagi CERAH!", "Sekarang aku berani", "senyum depan kamera!"]),
 ("04", 0.0, 10.0, WM, (0.5, 8.8),
  ["MURAH gila,", "ada COD lagi!", "Cepat, klik", "BEG KUNING", "bawah ni sekarang!"]),
]
# v3: iklan TV melampau gaya Thai; "KAD" = kad punchline hitam (tempoh, baris teks)
KLIP3 = [
 ("01", 0.0, 10.0, WM, (4.8, 7.8), ["Aduh, MATA AKU!"]),
 ("02", 0.0, 15.0, WM, (6.0, 14.0), ["Puan, tolong...", "jangan SENYUM.", "Aku cuma", "nak senyum ja..."]),
 ("KAD", 2.6, ["Masalah besar...", "penyelesaian KECIK."]),
 ("03", 0.0, 10.0, WM, (1.0, 8.5), ["Strip UNGU V34.", "Tampal,", "tunggu 30 MINIT."]),
 ("04", 0.0, 15.0, WM, (7.5, 14.0), ["SELAMAT!", "Ada COD!", "Klik BEG KUNING", "bawah ni!"]),
]
KLIP = {"1": KLIP1, "2": KLIP2, "3": KLIP3}[V]
HOOK = {"1": r"GIGI KUNING?\N{\c&H00D6FF&}CUBA STRIP UNGU NI",
        "2": r"GIGI KUNING?\N{\c&H00D6FF&}TENGOK NI!",
        "3": r"SENYUM DIA\N{\c&H00D6FF&}BAHAYA!"}[V]
# v2: punch-in zoom 1.08x -> 1x dalam 0.4 s + kilat putih pada awal setiap klip
GEMPAK = ("scale=w='1080*(1+0.08*max(0,1-t/0.4))':h=-2:eval=frame,crop=1080:1920,"
          "fade=t=in:st=0:d=0.18:color=white,") if V in ("2", "3") else ""

def run(c): subprocess.run(c, check=True)
SEG = f"{SRC}/seg"; os.makedirs(SEG, exist_ok=True)

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

ev, t0, segs = [], 0.0, []
def kad(i, dur, lines):
    """Kad punchline hitam gaya iklan Thai (teks putih, kata kunci kuning), senyap."""
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1080, 1920), "black"); d = ImageDraw.Draw(im)
    f = ImageFont.truetype("C:/Windows/Fonts/Montserrat-Bold.ttf", 76)
    y = 860 - 60 * (len(lines) - 1)
    for l in lines:
        col = (255, 214, 0) if l.isupper() or "KECIK" in l else (255, 255, 255)
        w = d.textlength(l, font=f); d.text(((1080 - w) / 2, y), l, font=f, fill=col); y += 120
    png = f"{SEG}/kad{i}.png"; im.save(png); out = f"{SEG}/kad{i}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(dur), "-i", png,
         "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
         "-vf", f"fade=t=in:st=0:d=0.3,fade=t=out:st={dur-0.3}:d=0.3,fps=30,format=yuv420p",
         "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-shortest", out])
    return out

for i, k in enumerate(KLIP):
    if k[0] == "KAD":
        segs.append(kad(i, k[1], k[2])); t0 += k[1]; continue
    n, a, b, (x, y, w, h), (sa, sb), lines = k
    seg = f"{SEG}/{n}.mp4"; segs.append(seg)
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", f"{SRC}/{n}.mp4",
         "-vf", f"delogo=x={x}:y={y}:w={w}:h={h},scale=1080:1920,{GEMPAK}fps=30,format=yuv420p",
         "-af", "aresample=48000,aformat=channel_layouts=stereo",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", seg])
    # bahagi masa cakap ikut panjang huruf
    tot = sum(len(l) for l in lines); cur = t0 + sa
    for l in lines:
        d = (sb - sa) * len(l) / tot
        txt = l
        for k in ["SEGAN","UNGU V34","30 MINIT","CERAH!","MURAH","COD","BEG KUNING","MATA AKU!","SENYUM.","SELAMAT!"]:
            txt = txt.replace(k, r"{\c&H00D6FF&}" + k + r"{\c&HFFFFFF&}")
        ev.append(f"Dialogue: 0,{ts(cur)},{ts(cur+d)},Sub,,0,0,0,,{txt}")
        cur += d
    t0 += b - a
TOTAL = t0

ass = r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat Black,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,90,160,640,1
Style: Hook,Montserrat Black,92,&H00FFFFFF,&H00FFFFFF,&H00501E6E,&H64000000,-1,0,0,0,100,100,0,0,1,9,4,8,70,70,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass += r"Dialogue: 1,0:00:00.00,0:00:03.20,Hook,,0,0,0,,{\fad(0,250)}" + HOOK + "\n"
ass += "\n".join(ev) + "\n"
open(f"{SRC}/subs.ass", "w", encoding="utf-8").write(ass)

with open(f"{SEG}/list.txt", "w") as f:
    for s in segs: f.write(f"file '{os.path.basename(s)}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SEG}/list.txt", "-c", "copy", f"{SRC}/gabung.mp4"])

cs = TOTAL - 6.0  # CTA beg kuning 6 s akhir, melantun
fc = (f"[0:v]subtitles={SRC}/subs.ass[s];"
      f"[1:v]format=rgba,scale=640:-1[b];"
      f"[s][b]overlay=x=60:y='1300+18*sin(2*PI*(t-{cs})*2.2)':enable='gte(t,{cs})'[v]")
run(["ffmpeg", "-v", "error", "-y", "-i", f"{SRC}/gabung.mp4", "-loop", "1", "-i", "tools/beg.png",
     "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-t", f"{TOTAL:.3f}",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", OUT])
run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-c:v", "libx264", "-crf", "26", "-preset", "medium",
     "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT.replace(".mp4", "-kecil.mp4")])
print("siap", OUT, round(TOTAL, 2), "s")
