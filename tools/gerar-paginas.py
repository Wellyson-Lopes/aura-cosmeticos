"""Gera as páginas de produto (p/<nome>.html) usadas na pré-visualização do WhatsApp.

Cada página declara título, descrição e foto (Open Graph), que é o que o WhatsApp
lê para montar o cartão com a imagem. Rode de novo quando adicionar/alterar produtos:

    python tools/gerar-paginas.py
"""
import os
from html import escape
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://aura-cosmeticos.onrender.com'

# (arquivo da foto em f/, nome, descrição, coleção)
PRODUTOS = [
 ('camomila','Camomila e flor de laranjeira','Floral suave, com doçura delicada.','Floral Herbal'),
 ('hortela','Hortelã e alecrim','Herbal fresco, com toque mentolado.','Floral Herbal'),
 ('jasmim','Jasmim e lavanda','Floral delicado, com um fundo herbal.','Floral Herbal'),
 ('hibisco','Hibisco e rosas','Floral vivo, com a delicadeza das rosas.','Floral Herbal'),
 ('erva-doce','Erva-doce e capim-limão','Doçura herbal com um toque cítrico.','Floral Herbal'),
 ('bambu','Bambu e algodão','Frescor verde com um toque suave.','Floral Herbal'),
 ('alfazema','Alfazema','Floral suave, com um toque herbal.','Floral Herbal'),
 ('argila-verde','Argila verde e alecrim','Limpeza com sensação de frescor.','Minerium'),
 ('argila-branca','Argila branca e rosa mosqueta','Limpeza suave, com toque macio.','Minerium'),
 ('carvao','Carvão ativado','Ajuda a remover impurezas na lavagem.','Minerium'),
 ('aveia-mel','Aveia e mel','Aroma adocicado e sensação de maciez.','Grano'),
 ('cafe-baunilha','Café e baunilha','Café torrado com a doçura da baunilha.','Grano'),
 ('canela','Canela','Aroma quente e levemente adocicado.','Grano'),
 ('tangerina','Tangerina','Cítrico, fresco e levemente doce.','Pomar'),
 ('maracuja','Maracujá','Frutado tropical, com um toque azedinho.','Pomar'),
 ('melancia','Melancia','Frutado leve, doce e refrescante.','Pomar'),
 ('pitaya','Pitaya','Frutado suave, com doçura delicada.','Pomar'),
 ('coco','Coco','Aroma tropical, suave e levemente adocicado.','Pomar'),
 ('outubro-rosa','Sabonetes para eventos','Para festas, campanhas e ações da sua empresa.','Eventos e datas'),
 ('divertidas-mentes','Lembrancinhas para os seus clientes','Coloridos e cheios de personalidade, ótimos para festas.','Eventos e datas'),
 ('natal','Sabonetes para datas comemorativas','Laços e detalhes especiais para presentear em cada data.','Eventos e datas'),
]

MODELO = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · AURA Cosméticos Artesanais</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AURA Cosméticos Artesanais">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/images/profile.jpg">
<style>
body{{margin:0;background:#F3EBE0;color:#3d3128;font-family:Georgia,serif;text-align:center}}
main{{max-width:520px;margin:0 auto;padding:24px 16px 40px}}
img{{width:100%;border-radius:20px;display:block}}
small{{letter-spacing:.2em;text-transform:uppercase;color:#4F6B4A;font:12px sans-serif}}
h1{{font-weight:500;color:#6B4F3A;margin:8px 0}}
p{{color:#6B4F3A;opacity:.85}}
a.b{{display:inline-block;margin-top:12px;background:#4F6B4A;color:#fff;text-decoration:none;padding:12px 24px;border-radius:999px;font:15px sans-serif}}
</style>
</head>
<body>
<main>
<small>{colecao}</small>
<h1>{nome}</h1>
<img src="../p/img/{slug}.jpg" alt="Sabonete artesanal {nome}">
<p>{desc}</p>
<a class="b" href="../#colecoes">Conhecer a AURA</a>
</main>
</body>
</html>
"""

os.makedirs(os.path.join(RAIZ, 'p', 'img'), exist_ok=True)
for slug, nome, desc, colecao in PRODUTOS:
    # foto maior para o WhatsApp mostrar o cartão grande
    src = Image.open(os.path.join(RAIZ, 'f', slug + '.jpg')).convert('RGB')
    w = 1200
    h = round(src.height * w / src.width)
    src.resize((w, h), Image.LANCZOS).save(os.path.join(RAIZ, 'p', 'img', slug + '.jpg'), quality=85)
    titulo = f'{nome} · {colecao}' if colecao != 'Eventos e datas' else nome
    html = MODELO.format(titulo=escape(titulo), desc=escape(desc), nome=escape(nome), colecao=escape(colecao),
                         url=f'{SITE}/p/{slug}.html', img=f'{SITE}/p/img/{slug}.jpg', w=w, h=h, slug=slug)
    open(os.path.join(RAIZ, 'p', slug + '.html'), 'w', encoding='utf-8').write(html)
print(len(PRODUTOS), 'páginas geradas')
