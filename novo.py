"""Uso: python novo.py <pasta-da-etapa> <nome-do-exercicio>"""
import shutil
import sys
from pathlib import Path

if len(sys.argv) != 3:
    sys.exit(__doc__)

raiz = Path(__file__).parent
destino = raiz / sys.argv[1] / sys.argv[2]
if destino.exists():
    sys.exit(f"Já existe: {destino}")
shutil.copytree(raiz / "_modelo", destino)
print(f"Criado: {destino}")
