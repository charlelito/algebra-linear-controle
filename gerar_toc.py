"""Monta livro/_toc.yml a partir das pastas. Cada pasta com index.md vira um item da barra lateral."""
from pathlib import Path

LIVRO = Path(__file__).parent / "livro"


def filhos(pasta):
    itens = []
    for p in sorted(pasta.iterdir()):
        if p.name.startswith(("_", ".")):
            continue
        if p.is_dir() and (p / "index.md").exists():
            itens.append((p / "index.md", p))
        elif p.suffix == ".ipynb":
            itens.append((p, None))
    return itens


def escrever(arquivo, pasta, recuo, linhas):
    linhas.append(f"{recuo}- file: {arquivo.relative_to(LIVRO).with_suffix('').as_posix()}")
    netos = filhos(pasta) if pasta else []
    if netos:
        linhas.append(f"{recuo}  sections:")
        for a, p in netos:
            escrever(a, p, recuo + "  ", linhas)


linhas = ["format: jb-book", "root: intro", "parts:"]
for _, parte in filhos(LIVRO):
    titulo = (parte / "index.md").read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
    linhas += [f'  - caption: "{titulo}"', "    chapters:"]
    for arquivo, pasta in filhos(parte):
        escrever(arquivo, pasta, "      ", linhas)

(LIVRO / "_toc.yml").write_text("\n".join(linhas) + "\n", encoding="utf-8")
