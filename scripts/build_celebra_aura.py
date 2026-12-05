# Gera celebra-aura/Sorteio-Celebra-Aura-offline.html: a página celebra-aura/index.html num arquivo só,
# com fontes e imagens embutidas (data: URI). Abre direto no Chrome sem internet e é a mesma que vai online.
import base64, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "celebra-aura"))
src = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()


def data_uri(rel, mime):
    with open(os.path.normpath(os.path.join(SITE, rel)), "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()


for rel in ["../fonts/archivo-latin.woff2", "../fonts/archivo-latin-ext.woff2"]:
    src = src.replace(f'url("{rel}")', f'url("{data_uri(rel, "font/woff2")}")')
for rel in ["assets/fundo.webp", "assets/logo.webp"]:
    uri = data_uri(rel, "image/webp")
    src = src.replace(f'url("{rel}")', f'url("{uri}")').replace(f'src="{rel}"', f'src="{uri}"')
src = re.sub(r'<link rel="preload"[^>]*>\n?', "", src)

leftover = re.findall(r'(?:url\("|src=")(?!data:)[^"]+"', src)
assert not leftover, leftover  # nada pode depender de arquivo ao lado: o offline é um arquivo só
out = os.path.join(SITE, "Sorteio-Celebra-Aura-offline.html")
open(out, "w", encoding="utf-8").write(src)
print(out, len(src) // 1024, "KB")
