"""v4 'Senyum Dia Bahaya!' versi GEMPAK: cut laju, SFX, gegar, freeze-frame, bar breaking news, kad punchline.
Guna: python tools/cantum4.py   -> ../PurpleStrips-v4.mp4 (+ -kecil)
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
OUT = os.path.join(os.path.dirname(ROOT), "PurpleStrips-v4.mp4")
SEG = "klip4/seg"; os.makedirs(SEG, exist_ok=True)
WM = "delogo=x=855:y=1695:w=95:h=90"          # tanda air ✦ LiveLah
FONT = "C:/Windows/Fonts/Montserrat-Black.ttf"

# Shot: (jenis, sumber, mula, tamat, laju, gegar(a,b) relatif shot atau None)
#  jenis "V" = video, "F" = freeze-frame (sumber, masa, tempoh, teks), "K" = kad hitam (tempoh, [baris])
SHOT = [
 ("V", "klip4/K1.mp4", 0.4, 5.0, 1.0, (1.7, 2.6)),       # senyum → laser gigi → pejabat meletup
 ("F", "klip4/K1.mp4", 5.0, 0.8, "PEKERJA #3:\\NTUMBANG"),
 ("V", "klip4/K1.mp4", 5.0, 8.8, 1.0, None),             # kertas, siren, sorok bawah meja
 ("V", "klip3/02.mp4", 0.0, 14.0, 1.15, None),           # SECURITY masuk slow-mo + bar BREAKING NEWS (K2 berita ditolak LiveLah)
 ("K", 2.4, ["Masalah BESAR...", "penyelesaian KECIK."]),
 ("V", "klip3/03.mp4", 0.3, 8.9, 1.3, None),             # tampal strip tenang (laju 1.3x)
 ("V", "klip4/K3.mp4", 0.0, 10.0, 1.0, None),            # perisai turun, tabik, confetti, CTA
]

# SFX: (fail, masa mutlak dikira dari (indeks shot, ofset dalam shot keluaran), gain dB)
SFX = [
 ("sfx_ding", 0, 0.7, -4), ("sfx_boom", 0, 1.6, 0), ("impact", 0, 3.2, -2), ("sfx_whoosh", 0, 3.0, -6),
 ("huh", 1, 0.1, 0), ("slip", 1, 0.0, 0),
 ("error", 2, 2.4, -6), ("error", 2, 3.1, -6),
 ("riser", 3, 0.0, -10), ("impact", 3, 3.6, -6), ("dundun", 3, 3.9, -4), ("huh", 3, 9.2, -4),
 ("cricket", 4, 0.0, -2),
 ("sfx_whoosh", 5, 0.0, -6), ("sfx_ding", 5, 1.6, -6),
 ("punch", 6, 0.0, -4), ("sfx_ding", 6, 1.6, -4), ("huh", 6, 3.2, -2), ("yay", 6, 4.4, -6),
 ("wow", 6, 4.6, -10), ("sfx_whoosh", 6, 7.0, -8),
]

# Sari kata: (indeks shot, mula, tamat, teks)
SUB = [
 (2, 0.2, 2.2, r"Aduh, {\c&H00D6FF&}MATA AKU!"),
 (3, 5.2, 8.6, r"Puan, tolong... jangan {\c&H00D6FF&}SENYUM."),
 (3, 9.0, 12.0, r"Aku cuma nak senyum ja..."),
 (5, 0.3, 3.5, r"Strip {\c&H00D6FF&}UNGU V34."),
 (5, 3.5, 6.6, r"Tampal, tunggu {\c&H00D6FF&}30 MINIT."),
 (6, 4.2, 6.6, r"{\c&H00D6FF&}SELAMAT!"),
 (6, 7.0, 9.8, r"Ada {\c&H00D6FF&}COD!"),
]

def run(c): subprocess.run(c, check=True)
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
VENC = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30"]
PUNCH = ("scale=w='1080*(1+0.08*max(0,1-t/0.35))':h=-2:eval=frame,crop=1080:1920,"
         "fade=t=in:st=0:d=0.15:color=white")

def gegar(a, b):
    e = f"between(t,{a},{b})"
    return (f"crop=1020:1813:x='30+28*sin(t*90)*{e}':y='53+28*cos(t*77)*{e}',scale=1080:1920")

segs, mula = [], []
t = 0.0
for i, s in enumerate(SHOT):
    out = f"{SEG}/{i:02d}.mp4"
    if s[0] == "V":
        _, src, a, b, sp, gg = s
        vf = [WM, "scale=1080:1920", f"setpts=PTS/{sp}" if sp != 1 else "null", PUNCH]
        if gg: vf.append(gegar(*gg))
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
             "-vf", "scale=1080:1920,eq=saturation=0.3:contrast=1.2,zoompan=z='1.0+0.15*on/25':d=1:s=1080x1920:fps=30",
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
             "-vf", f"fade=t=in:st=0:d=0.25,fade=t=out:st={d-0.25}:d=0.25",
             *VENC, *AENC, "-shortest", out])
    segs.append(out); mula.append(t); t += d
TOTAL = t

def ts(x):
    return f"0:{int(x // 60):02d}:{x % 60:05.2f}"

k2 = 3  # shot SECURITY dapat bar BREAKING NEWS
k2a, k2b = mula[k2], mula[k2] + (SHOT[k2][3] - SHOT[k2][2]) / SHOT[k2][4]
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
open("klip4/subs.ass", "w", encoding="utf-8").write(ass)

with open(f"{SEG}/list.txt", "w") as f:
    for s in segs: f.write(f"file '{os.path.basename(s)}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SEG}/list.txt", "-c", "copy", "klip4/gabung.mp4"])

# campur SFX + overlay sari kata + CTA beg kuning
ins = ["-i", "klip4/gabung.mp4", "-loop", "1", "-i", "tools/beg.png"]
fc, labels = [], []
for n, (f, i, off, g) in enumerate(SFX):
    ins += ["-i", f"sfx/{f}.mp3"]
    ms = int((mula[i] + off) * 1000)
    fc.append(f"[{n+2}:a]volume={g}dB,adelay={ms}|{ms}[s{n}]"); labels.append(f"[s{n}]")
fc.append(f"[0:a]volume=-2dB[a0]")
fc.append(f"[a0]{''.join(labels)}amix=inputs={len(labels)+1}:normalize=0,alimiter=limit=0.95[a]")
cs = mula[-1] + 6.9  # CTA beg kuning pada shot akhir (lepas SELAMAT)
fc.append("[0:v]subtitles=klip4/subs.ass[s]")
fc.append("[1:v]format=rgba,scale=640:-1[b]")
fc.append(f"[s][b]overlay=x=60:y='1300+20*sin(2*PI*(t-{cs})*2.5)':enable='gte(t,{cs})'[v]")
run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
     "-t", f"{TOTAL:.3f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT])
run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-c:v", "libx264", "-crf", "26", "-preset", "medium",
     "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT.replace(".mp4", "-kecil.mp4")])
print("siap", OUT, round(TOTAL, 2), "s", [round(m, 2) for m in mula])
