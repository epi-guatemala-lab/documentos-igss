import sys
from PIL import Image, ImageDraw, ImageFont
import qrcode

url, logo_path, out = sys.argv[1:4]
G_D = (27, 94, 32); G = (46, 125, 50); GOLD = (218, 165, 32); W = (255, 255, 255); GRAY = (100, 100, 100)

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=24, border=2)
qr.add_data(url); qr.make(fit=True)
q = qr.make_image(fill_color=G_D, back_color=W).convert("RGBA"); qw, qh = q.size

logo = Image.open(logo_path).convert("RGBA"); ls = int(qw * 0.22)
logo.thumbnail((ls, ls), Image.LANCZOS); cs = max(logo.size) + 32
c = Image.new("RGBA", (cs, cs), (0, 0, 0, 0))
ImageDraw.Draw(c).ellipse([0, 0, cs - 1, cs - 1], fill=W, outline=G_D, width=6)
q.paste(c, ((qw - cs) // 2, (qh - cs) // 2), c)
q.paste(logo, ((qw - logo.size[0]) // 2, (qh - logo.size[1]) // 2), logo)

HB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"; HR = "/System/Library/Fonts/Supplemental/Arial.ttf"
f = lambda p, s: ImageFont.truetype(p, s)
cw = qw + 160; top = 330; ch = top + qh + 300
card = Image.new("RGB", (cw, ch), W); d = ImageDraw.Draw(card)


def center(t, y, font, fill):
    b = d.textbbox((0, 0), t, font=font)
    d.text(((cw - (b[2] - b[0])) // 2, y), t, fill=fill, font=font)


d.rectangle([0, 0, cw, 16], fill=G_D); d.rectangle([0, 16, cw, 24], fill=GOLD)
center("IGSS", 52, f(HB, 72), G_D)
center("Acuerdo No. 26/2018 de Gerencia", 146, f(HB, 40), G)
center("Instructivo de suspensión de labores e", 206, f(HR, 28), G_D)
center("incapacidad temporal (deroga el Acuerdo 32/2007)", 246, f(HR, 28), G_D)
card.paste(q, ((cw - qw) // 2, top), q)
y = top + qh + 20
center("Escanee para descargar el documento", y, f(HB, 28), G_D)
center(url.replace("https://", ""), y + 48, f(HR, 22), GRAY)
d.rectangle([0, ch - 16, cw, ch], fill=G_D); d.rectangle([0, ch - 24, cw, ch - 16], fill=GOLD)
center("Sección de Epidemiología — Departamento de Medicina Preventiva", ch - 80, f(HR, 24), (130, 130, 130))
card.save(out, dpi=(300, 300))
print(card.size)
