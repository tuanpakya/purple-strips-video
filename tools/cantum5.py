"""v5 'Senyum Dia Bahaya!' versi REALISTIK: rakaman telefon, grade filem hangat (LUT), goyang handheld,
cut laju, SFX, freeze-frame, bar breaking news, kad punchline.
Guna: python tools/lut.py && python tools/cantum5.py   -> ../PurpleStrips-v5.mp4 (+ -kecil)
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
OUT = os.path.join(os.path.dirname(ROOT), "PurpleStrips-v5.mp4")
SEG = "klip5/seg"; os.makedirs(SEG, exist_ok=True)
WM = "delogo=x=855:y=1695:w=95:h=90"          # tanda air ✦ LiveLah
FONT = "C:/Windows/Fonts/Montserrat-Black.ttf"

# Grade "filem hangat" + rupa kamera telefon (dipakai sebelum sari kata/overlay)
GRADE = ("lut3d=tools/filem-hangat.cube,eq=gamma=0.98,chromashift=cbh=1:crh=-1,"
         "unsharp=5:5:-0.3,vignette=PI/5,noise=alls=7:allf=t+u")
# goyang tangan halus: zoom 1.04 + gabungan dua sin
HANDHELD = ("scale=1124:1998,crop=1080:1920:x='22+5*sin(t*2.1)+3*sin(t*5.3)':"
            "y='39+5*cos(t*1.7)+3*sin(t*4.1)'")

# Shot: (jenis, sumber, mula, tamat, laju, gegar(a,b) relatif shot atau None)
#  "V" = video, "F" = freeze-frame (sumber, masa, tempoh, teks), "K" = kad hitam (tempoh, [baris])
SHOT = [
 ("V", "klip5/K1.mp4", 0.3, 4.4, 1.0, (2.4, 3.4)),      # jalan masuk → senyum CU → silau → rakan tutup mata
 ("F", "klip5/K1.mp4", 4.3, 0.8, "PEKERJA #3:\\NTUMBANG"),
 ("V", "klip5/K1.mp4", 4.4, 9.96, 1.15, None),          # merangkak bawah meja, topeng kimpalan, payung
 ("V", "klip5/K1.mp4", 9.96, 11.6, 1.0, None),          # kertas terbang, dia berdiri keliru
 ("V", "klip5/K2.mp4", 0.0, 12.4, 1.1, None),          # pengawal berperisai, lampu suluh, sorok, dialog
 ("K", 2.4, ["Masalah BESAR...", "penyelesaian KECIK."]),
 ("V", "klip5/K3.mp4", 0.0, 13.8, 1.5, None),          # tandas: tampal strip, jam, senyum
 ("V", "klip5/K4.mp4", 0.0, 12.5, 1.0, None),           # tepuk, tabik, kotak, CTA
]

# SFX: (fail, indeks shot, ofset dalam shot keluaran, gain dB)
SFX = [
 ("sfx_ding", 0, 1.9, -4), ("sfx_boom", 0, 2.6, -2), ("impact", 0, 2.7, -4), ("sfx_whoosh", 0, 3.4, -6),
 ("huh", 1, 0.1, 0), ("slip", 1, 0.0, 0),
 ("error", 2, 1.2, -8), ("sfx_whoosh", 2, 3.0, -8),
 ("sfx_whoosh", 3, 0.0, -8),
 ("riser", 4, 0.0, -10), ("impact", 4, 1.9, -6), ("dundun", 4, 3.3, -6), ("huh", 4, 10.4, -6),
 ("cricket", 5, 0.0, -2),
 ("sfx_whoosh", 6, 0.0, -8), ("sfx_ding", 6, 5.3, -6), ("sfx_ding", 6, 8.1, -4),
 ("punch", 7, 0.0, -6), ("yay", 7, 3.6, -8), ("wow", 7, 4.0, -12), ("sfx_ding", 7, 6.5, -6),
]

# Sari kata: (indeks shot, mula, tamat, teks)
SUB = [
 (0, 3.4, 4.1, r"Aduh, {\c&H00D6FF&}MATA AKU!"),
 (4, 4.5, 6.2, r"Puan, tolong... jangan {\c&H00D6FF&}SENYUM."),
 (4, 6.6, 10.0, r"Aku cuma nak senyum ja..."),
 (6, 0.3, 3.5, r"Strip {\c&H00D6FF&}UNGU V34."),
 (6, 3.6, 6.6, r"Tampal, tunggu {\c&H00D6FF&}30 MINIT."),
 (7, 6.5, 8.0, r"{\c&H00D6FF&}SELAMAT!"),
 (7, 8.1, 10.6, r"Ada {\c&H00D6FF&}COD!"),
]

def run(c): subprocess.run(c, check=True)
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
VENC = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30"]
PUNCH = ("scale=w='1080*(1+0.06*max(0,1-t/0.3))':h=-2:eval=frame,crop=1080:1920,"
         "fade=t=in:st=0:d=0.12:color=white")

def gegar(a, b):
    e = f"between(t,{a},{b})"
    return (f"crop=1020:1813:x='30+26*sin(t*90)*{e}':y='53+26*cos(t*77)*{e}',scale=1080:1920")

def dur(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                       capture_output=True, text=True)
    return float(r.stdout.strip())

segs, mula = [], []
t = 0.0
for i, s in enumerate(SHOT):
    out = f"{SEG}/{i:02d}.mp4"
    if s[0] == "V":
        _, src, a, b, sp, gg = s
        b = min(b, dur(src) - 0.05)
        vf = [WM, "scale=1080:1920", f"setpts=PTS/{sp}" if sp != 1 else "null", HANDHELD, PUNCH]
        if gg: vf.append(gegar(*gg))
        vf.append(GRADE)
        af = f"atempo={sp}" if sp != 1 else "anull"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", src,
             "-vf", ",".join(vf), "-af", af, *VENC, *AENC, out])
        d = (b - a) / sp
    elif s[0] == "F":
        _, src, at, d, txt = s
        png = f"{SEG}/{i:02d}.png"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", src, "-frames:v", "1", "-vf", WM, png])
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(d), "-i", png,
             "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
             "-vf", "scale=1080:1920,zoompan=z='1.0+0.15*on/25':d=1:s=1080x1920:fps=30,"
                    "eq=saturation=0.35:contrast=1.15," + GRADE,
             *VENC, *AENC, "-shortest", out])
        SUB.append((i, 0.0, d, "{\\an5\\fs110\\c&H00D6FF&\\3c&H000000&\\bord10}" + txt))
    else:
        _, d, lines = s
        im = Image.new("RGB", (1080, 1920), "black"); dr = ImageDraw.Draw(im)
        f = ImageFont.truetype(FONT, 80); y = 820
        for k, l in enumerate(lines):
            w = dr.textlength(l, font=f)
            dr.text(((1080 - w) / 2, y), l, font=f, fill=(255, 214, 0) if k else (255, 255, 255)); y += 140
        png = f"{SEG}/{i:02d}.png"; im.save(png)
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(d), "-i", png,
             "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
             "-vf", f"fade=t=in:st=0:d=0.25,fade=t=out:st={d-0.25}:d=0.25,noise=alls=6:allf=t+u",
             *VENC, *AENC, "-shortest", out])
    segs.append(out); mula.append(t); t += d
TOTAL = t

def ts(x):
    return f"0:{int(x // 60):02d}:{x % 60:05.2f}"

k2 = 4  # shot pengawal dapat bar BREAKING NEWS
k2a = mula[k2]; k2b = mula[k2] + 7.0
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat Black,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,8,3,2,90,160,640,1
Style: Hook,Montserrat Black,104,&H00FFFFFF,&H00FFFFFF,&H00501E6E,&H64000000,-1,0,0,0,100,100,0,0,1,10,4,8,60,60,250,1
Style: News,Montserrat Black,46,&H00FFFFFF,&H00FFFFFF,&H001A1ACC,&H001A1ACC,-1,0,0,0,100,100,0,0,3,18,0,8,0,0,240,1
Style: Mid,Montserrat Black,110,&H0000D6FF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,10,4,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass += r"Dialogue: 2,0:00:00.00,0:00:02.00,Hook,,0,0,0,,{\fad(0,200)\t(0,150,\fscx120\fscy120)\t(150,300,\fscx100\fscy100)}SENYUM DIA\N{\c&H00D6FF&}BAHAYA!" + "\n"
ass += f"Dialogue: 2,{ts(k2a + 0.2)},{ts(k2b)},News,,0,0,0,,{{\\fad(150,0)}}  BREAKING NEWS  •  AMARAN: JANGAN PANDANG SENYUMAN DIA  \n"
for i, a, b, txt in SUB:
    style = "Mid" if txt.startswith("{\\an5") else "Sub"
    ass += f"Dialogue: 1,{ts(mula[i] + a)},{ts(mula[i] + b)},{style},,0,0,0,,{txt}\n"
open("klip5/subs.ass", "w", encoding="utf-8").write(ass)

with open(f"{SEG}/list.txt", "w") as f:
    for s in segs: f.write(f"file '{os.path.basename(s)}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SEG}/list.txt", "-c", "copy", "klip5/gabung.mp4"])

# campur SFX + overlay sari kata + CTA beg kuning
ins = ["-i", "klip5/gabung.mp4", "-loop", "1", "-i", "tools/beg.png"]
fc, labels = [], []
for n, (f, i, off, g) in enumerate(SFX):
    ins += ["-i", f"sfx/{f}.mp3"]
    ms = int((mula[i] + off) * 1000)
    fc.append(f"[{n+2}:a]volume={g}dB,adelay={ms}|{ms}[s{n}]"); labels.append(f"[s{n}]")
fc.append(f"[0:a]volume=-2dB[a0]")
fc.append(f"[a0]{''.join(labels)}amix=inputs={len(labels)+1}:normalize=0,alimiter=limit=0.95[a]")
cs = mula[-1] + 8.2  # CTA beg kuning lepas SELAMAT
fc.append("[0:v]subtitles=klip5/subs.ass[s]")
fc.append("[1:v]format=rgba,scale=640:-1[b]")
fc.append(f"[s][b]overlay=x=60:y='1300+20*sin(2*PI*(t-{cs})*2.5)':enable='gte(t,{cs})'[v]")
run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
     "-t", f"{TOTAL:.3f}", "-c:v", "libx264", "-crf", "20", "-maxrate", "4600k", "-bufsize", "9200k", "-preset", "slow", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT])
run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-c:v", "libx264", "-crf", "26", "-preset", "medium",
     "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT.replace(".mp4", "-kecil.mp4")])
print("siap", OUT, round(TOTAL, 2), "s", [round(m, 2) for m in mula])
