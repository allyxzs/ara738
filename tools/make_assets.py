#!/usr/bin/env python3
"""Desenha print.png e demo.gif da bancada com PIL (sem navegador)."""
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
LARG, ALT = 1200, 760

# (nome, largura, altura, veredito, nº de achados na tela)
APARELHOS = [
    ("Android básico", 118, 300, "reprovado", 6),
    ("Compacto", 132, 360, "reprovado", 6),
    ("iPhone SE", 140, 330, "reprovado", 6),
    ("Galaxy S23", 150, 390, "reprovado", 6),
    ("Pixel 8", 158, 400, "reprovado", 5),
    ("Tablet 10,9\"", 250, 330, "reprovado", 5),
]
CORES = {"reprovado": (192, 57, 43), "aprovado": (46, 158, 107)}


def fonte(tamanho, negrito=False):
    nome = "DejaVuSans-Bold.ttf" if negrito else "DejaVuSans.ttf"
    for pasta in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        caminho = os.path.join(pasta, nome)
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def cena(lupa_x=None, acesos=6):
    img = Image.new("RGB", (LARG, ALT), (74, 52, 33))          # tampo de madeira
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, LARG, 90):                                # veio da madeira
        d.line([(x, 0), (x + 26, ALT)], fill=(0, 0, 0, 36), width=3)
    d.rounded_rectangle([36, 118, LARG - 36, 668], 18, fill=(29, 92, 77),
                        outline=(20, 66, 54), width=5)          # tapete antiestático
    for x in range(64, LARG - 36, 28):
        d.line([(x, 124), (x, 662)], fill=(255, 255, 255, 14))
    for y in range(146, 668, 28):
        d.line([(42, y), (LARG - 42, y)], fill=(255, 255, 255, 14))
    d.text((56, 132), "TAPETE ANTIESTÁTICO · ESD SAFE", font=fonte(15, True),
           fill=(159, 211, 189))
    d.text((44, 34), "ARA 738 · Testes Mobile", font=fonte(42, True),
           fill=(244, 234, 210))
    d.text((46, 84), "bancada de assistência — aplicativos validados em telas reais",
           font=fonte(21), fill=(230, 211, 171))

    base, x = 560, 78
    centros = []
    for i, (nome, w, h, veredito, n) in enumerate(APARELHOS):
        y = base - h
        centros.append(x + w // 2)
        d.rounded_rectangle([x, y, x + w, base], 20, fill=(20, 24, 28),
                            outline=(44, 52, 60), width=3)      # carcaça
        d.rounded_rectangle([x + 8, y + 10, x + w - 8, base - 10], 12,
                            fill=(253, 253, 248))               # tela acesa
        d.rectangle([x + 8, y + 10, x + w - 8, y + 44], fill=CORES[veredito])
        d.text((x + 16, y + 17), veredito, font=fonte(16, True), fill=(255, 255, 255))
        for j in range(4):                                      # elementos da tela
            ey = y + 62 + j * 44
            d.rounded_rectangle([x + 16, ey, x + w - 16, ey + 28], 6,
                                fill=(21, 101, 192) if j == 1 else (221, 226, 232))
        if i < acesos:                                          # achados acendendo
            for j in range(min(n, 5)):
                cy = y + 76 + j * 44
                d.ellipse([x + w - 30, cy - 9, x + w - 12, cy + 9],
                          fill=(192, 57, 43), outline=(255, 255, 255), width=2)
                d.text((x + w - 25, cy - 8), "!", font=fonte(14, True),
                       fill=(255, 255, 255))
        # etiqueta de serviço amarrada
        d.line([(x + w // 2, base), (x + w // 2 - 8, base + 22)], fill=(201, 182, 120),
               width=2)
        d.rounded_rectangle([x + 2, base + 22, x + w - 2, base + 66], 4,
                            fill=(247, 239, 207))
        d.line([(x + 2, base + 30), (x + w - 2, base + 30)], fill=(201, 182, 120),
               width=2)
        d.text((x + 8, base + 34), nome, font=fonte(13, True), fill=(74, 58, 23))
        d.text((x + 10, base + 50), f"{n} achados", font=fonte(13), fill=(176, 42, 30))
        x += w + 26

    # chave de fenda e pinça sobre o tapete
    d.rounded_rectangle([90, 690, 210, 716], 13, fill=(176, 42, 30))
    for gx in range(104, 204, 16):
        d.line([(gx, 692), (gx, 714)], fill=(143, 33, 24), width=5)
    d.rectangle([210, 700, 330, 707], fill=(185, 193, 201))
    d.polygon([(330, 697), (356, 703), (330, 710)], fill=(139, 147, 156))
    d.text((372, 692), "chave Phillips nº 0 · pinça antiestática",
           font=fonte(17), fill=(230, 211, 171))
    d.polygon([(880, 694), (1080, 700), (1080, 706), (880, 714)], fill=(170, 178, 186))

    # lupa sobre um aparelho, ampliando o alvo pequeno
    cx = lupa_x if lupa_x is not None else centros[2]
    cy, r = 300, 118
    d.line([(cx + 82, cy + 82), (cx + 168, cy + 168)], fill=(110, 69, 32), width=30)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 248, 255, 205),
              outline=(139, 147, 156), width=14)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(86, 94, 102), width=3)
    d.rounded_rectangle([cx - 74, cy - 20, cx + 74, cy + 22], 8, fill=(255, 255, 255),
                        outline=(192, 57, 43), width=4)
    d.text((cx - 62, cy - 12), "Ler os termos", font=fonte(18, True), fill=(21, 101, 192))
    d.text((cx - 44, cy + 34), "alvo de 28dp", font=fonte(19, True), fill=(192, 57, 43))
    d.text((cx - 62, cy + 60), "mínimo: 44dp", font=fonte(16), fill=(68, 68, 85))
    d.text((cx - 56, cy - 78), "sob a lupa:", font=fonte(16, True), fill=(23, 53, 46))
    return img, centros


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    print_img, centros = cena()
    print_img.save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = []
    for i, cx in enumerate(centros):            # lupa varrendo, achados acendendo
        quadro, _ = cena(lupa_x=cx, acesos=i + 1)
        quadros.append(quadro)
    quadros.append(cena(lupa_x=centros[-1], acesos=6)[0])
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=650, loop=0)
    print("assets gerados: print.png, demo.gif")


if __name__ == "__main__":
    main()
