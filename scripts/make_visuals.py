from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1350
OUT = "out"
os.makedirs(OUT, exist_ok=True)

NAVY = (11, 31, 58)
GOLD = (201, 162, 39)
IVORY = (245, 241, 232)
TEAL = (31, 111, 120)
GREY = (120, 130, 150)

title_font = ImageFont.load_default(size=72)
hook_font = ImageFont.load_default(size=44)
body_font = ImageFont.load_default(size=34)
label_font = ImageFont.load_default(size=30)
small_font = ImageFont.load_default(size=26)

def base():
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 120), fill=NAVY)
    d.text((60, 30), "THE SOVEREIGN GRID", font=label_font, fill=GOLD)
    d.text((60, 70), "Season One - The Silent Handover", font=small_font, fill=IVORY)
    return img, d

def wrap(text, width=28):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = (cur + " " + w).strip()
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_title(d, text, y=170):
    d.text((60, y), text, font=title_font, fill=NAVY)

def draw_hook(d, text, y=300):
    for i, line in enumerate(wrap(text, 26)):
        d.text((60, y + i * 56), line, font=hook_font, fill=TEAL)

def draw_body(d, text, y=520):
    for i, line in enumerate(wrap(text, 34)):
        d.text((60, y + i * 44), line, font=body_font, fill=NAVY)

def draw_footer(d, text):
    d.text((60, H - 80), text, font=small_font, fill=GREY)

img, d = base()
draw_title(d, "EP 022")
draw_hook(d, "CFD work eats over 40% of the aircraft design cycle.")
x0, yb, bw = 60, 900, 960
d.rectangle((x0, yb - 60, x0 + bw, yb), outline=NAVY, width=3)
d.rectangle((x0, yb - 60, x0 + int(bw * 0.40), yb), fill=GOLD)
d.text((x0, yb + 20), "Geometry prep + meshing", font=label_font, fill=NAVY)
d.text((x0 + int(bw * 0.40) + 10, yb - 90), "40%", font=hook_font, fill=GOLD)
draw_body(d, "A charter operator waits weeks for a cabin change to clear aerodynamic review. The steward runs the same checks overnight and returns a clear yes or no.")
draw_footer(d, "Source: OpenVSP/ANSYS wing design study, 2025")
img.save(os.path.join(OUT, "episode-022.png"))

img, d = base()
draw_title(d, "EP 023")
draw_hook(d, "The refit market is USD 5.5B in 2025.")
d.text((60, 560), "5.5", font=ImageFont.load_default(size=180), fill=GOLD)
d.text((360, 640), "billion USD", font=hook_font, fill=NAVY)
d.text((60, 820), "Global yacht refit market, 2025", font=label_font, fill=TEAL)
draw_body(d, "A refit yard holds thirty yachts and one late berth. The steward reads the schedule and flags the slip before the owner calls.")
draw_footer(d, "Source: Dataintelo, 2025")
img.save(os.path.join(OUT, "episode-023.png"))

img, d = base()
draw_title(d, "EP 024")
draw_hook(d, "New luxury watch sales reached USD 58.13B in 2025.")
d.text((60, 560), "58.13", font=ImageFont.load_default(size=160), fill=GOLD)
d.text((60, 740), "billion USD", font=hook_font, fill=NAVY)
d.text((60, 820), "Global new luxury watch sales, 2025", font=label_font, fill=TEAL)
draw_body(d, "A dealer holds forty watches and a buyer who wants proof. The steward checks serial and provenance before the handshake.")
draw_footer(d, "Source: Bain and Altagamma, 2025")
img.save(os.path.join(OUT, "episode-024.png"))

print("done")
