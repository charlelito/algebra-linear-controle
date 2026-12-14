"""Executa os notebooks, converte para HTML e monta o índice em _site/."""
import html
import shutil
from pathlib import Path

import nbformat
from nbconvert import HTMLExporter
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = Path(__file__).parent
SITE = RAIZ / "_site"
ETAPAS = {
    "01-strang-18.06": "1. Base (Strang / MIT 18.06)",
    "02-ee263": "2. Sistemas lineares (EE263)",
    "03-data-driven": "3. Dados e machine learning",
}

shutil.rmtree(SITE, ignore_errors=True)
SITE.mkdir()
exporter = HTMLExporter()
indice = []

for pasta, nome in ETAPAS.items():
    indice.append(f"<h2>{html.escape(nome)}</h2><ul>")
    notebooks = sorted((RAIZ / pasta).glob("*/exercicio.ipynb"))
    for caminho in notebooks:
        nb = nbformat.read(caminho, as_version=4)
        # Um erro ou assert falho interrompe a publicação.
        ExecutePreprocessor(timeout=120).preprocess(nb, {"metadata": {"path": str(caminho.parent)}})
        titulo = nb.cells[0].source.splitlines()[0].lstrip("# ")
        pagina = f"{pasta}/{caminho.parent.name}.html"
        corpo, _ = exporter.from_notebook_node(nb)
        volta = '<p style="padding:12px"><a href="../index.html">&larr; Índice</a></p>'
        corpo = corpo.replace("</main>", volta + "</main>", 1)
        (SITE / pasta).mkdir(exist_ok=True)
        (SITE / pagina).write_text(corpo, encoding="utf-8")
        indice.append(f'<li><a href="{pagina}">{html.escape(titulo)}</a></li>')
    if not notebooks:
        indice.append("<li>Em breve</li>")
    indice.append("</ul>")

(SITE / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Álgebra linear para controle e ML</title>
<style>body{{font-family:system-ui,sans-serif;max-width:720px;margin:40px auto;padding:0 16px;line-height:1.6}}</style>
</head><body>
<h1>Álgebra linear para controle e machine learning</h1>
<p>Exercícios resolvidos passo a passo e verificados em Python.</p>
{"".join(indice)}
</body></html>""", encoding="utf-8")
print("Site gerado em _site/")
