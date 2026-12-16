"""Construye index.html a partir de src.html + imgs.json.

Uso (desde la carpeta principal del repositorio):
    python3 fuentes/construir.py
"""
from pathlib import Path

base = Path(__file__).resolve().parent
src = (base / "src.html").read_text(encoding="utf-8")
imgs = (base / "imgs.json").read_text(encoding="utf-8").strip()
html = src.replace("/*IMGS*/{}", imgs, 1)
salida = '<!DOCTYPE html>\n<html lang="es">\n<meta charset="utf-8">\n' + html + "\n</html>\n"
(base.parent / "index.html").write_text(salida, encoding="utf-8")
print("index.html creado")
