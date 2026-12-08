# Folha de contato: os 6 últimos posts de cada perfil lado a lado, um perfil por linha, com o rótulo à esquerda.
# Uso: python3 -I ferramentas/prospeccao/politicos/folha.py folha.jpg <pasta th> "Rótulo 1=usuario1" "Rótulo 2=usuario2" ...
#   <pasta th>: onde o ig-lote.py (ou o automotivo/ig-carros.py) gravou as fotos, uma subpasta por @
# Serve para qualquer ramo. Olhe todas as folhas: foto de rua, de loja ou de estoque vale mais que arte pronta.
import sys, glob
from PIL import Image, ImageDraw, ImageFont
out, base, *us = sys.argv[1:]
W, H, N = 200, 250, 6
img = Image.new('RGB', (W * N + 260, H * len(us)), 'white')
d = ImageDraw.Draw(img)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
except Exception: f = None
for i, u in enumerate(us):
    lab, u = u.split('=', 1)
    d.text((6, i * H + 10), '\n'.join([lab[k:k+26] for k in range(0, len(lab), 26)]), fill='black', font=f)
    for j, p in enumerate(sorted(glob.glob(f'{base}/{u}/*.jpg'))[:N]):
        try:
            t = Image.open(p).convert('RGB'); t.thumbnail((W - 6, H - 6)); img.paste(t, (260 + j * W, i * H + 3))
        except Exception: pass
img.save(out, quality=80)
