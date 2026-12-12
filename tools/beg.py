"""Lukis ikon CTA 'beg kuning' (PNG lutsinar) untuk overlay akhir video."""
from PIL import Image, ImageDraw, ImageFont
W, H = 760, 300
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
# pil teks
d.rounded_rectangle((0, 40, 560, 200), 80, fill=(20, 20, 20, 235))
f = ImageFont.truetype("C:/Windows/Fonts/Montserrat-Black.ttf", 50)
d.text((40, 85), "KLIK BEG KUNING", font=f, fill=(255, 214, 0, 255))
# beg kuning
bx = 590
d.arc((bx + 30, 0, bx + 130, 110), 180, 360, fill=(255, 196, 0, 255), width=14)
d.rounded_rectangle((bx, 50, bx + 160, 230), 26, fill=(255, 204, 0, 255), outline=(30, 30, 30, 255), width=6)
d.ellipse((bx + 40, 85, bx + 54, 99), fill=(30, 30, 30, 255)); d.ellipse((bx + 106, 85, bx + 120, 99), fill=(30, 30, 30, 255))
# anak panah bawah
d.polygon([(bx + 50, 245), (bx + 110, 245), (bx + 80, 295)], fill=(255, 204, 0, 255))
im.save("tools/beg.png")
