from pathlib import Path
import sys


if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    RAIZ_PROJETO = Path(sys._MEIPASS)
else:
    RAIZ_PROJETO = Path(__file__).resolve().parent.parent


def imagem(nome):
    return str(RAIZ_PROJETO / "imagens" / nome)


def som(nome):
    return str(RAIZ_PROJETO / "songs" / nome)