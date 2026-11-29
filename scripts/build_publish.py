# Gera publish/sorteio.html: a mesma página do index.html, com fontes e imagens embutidas
# (data: URI) e sem as tags de esqueleto, no formato que a página online (Artifact) exige.
import base64, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

def data_uri(rel, mime):
    with open(os.path.join(ROOT, rel), "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()

for rel in ["fonts/archivo-latin.woff2", "fonts/archivo-latin-ext.woff2"]:
    src = src.replace(f'url("{rel}")', f'url("{data_uri(rel, "font/woff2")}")')
for rel in ["assets/lado_esq.webp", "assets/lado_dir.webp", "assets/seda_topo.webp"]:
    src = src.replace(f'url("{rel}")', f'url("{data_uri(rel, "image/webp")}")')

src = re.sub(r'<link rel="preload"[^>]*>\n?', "", src)
src = re.sub(r'<meta name="viewport"[^>]*>\n?', "", src)
src = re.sub(r'<meta charset="utf-8">\n?', "", src)
for tag in [r"<!doctype html>", r'<html lang="pt-BR">', r"</html>", r"<head>", r"</head>", r"<body>", r"</body>"]:
    src = re.sub(re.escape(tag) + r"\n?", "", src, flags=re.I)

leftover = re.findall(r'url\("(?!data:)[^"]+"\)', src)
assert not leftover, leftover
out = os.path.join(ROOT, "publish", "sorteio.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(src.strip() + "\n")
print(out, len(src) // 1024, "KB")
