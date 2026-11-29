"""Normalise un fichier de chapitre selon les règles typographiques de lexique.md (§ 2.2).

Usage : python tools/normalize.py chapters/FICHIER.txt [--final-newline]

- espace fine insécable (U+202F) avant ; ! ?
- espace insécable (U+00A0) avant : et à l'intérieur des guillemets « »
- espace fine insécable comme séparateur de milliers (84 000)
- espace insécable entre un nombre et son unité (10 centimètres, 38 degrés…)
- apostrophes droites entre deux lettres -> apostrophes typographiques
- les lignes commençant par « < » (HTML) ne sont pas modifiées
- fins de ligne CRLF ; saut de ligne final seulement avec --final-newline
- les lignes blanches de la version git HEAD sont restituées à l'identique,
  et un avertissement est affiché si le nombre de lignes a changé
"""
import os
import re
import subprocess
import sys

path = sys.argv[1]
final_nl = "--final-newline" in sys.argv
NB = " "
FINE = " "
SP = "[   ]*"
UNITS = ("centimètres|mètres|kilomètres|kilos?|kg|grammes|secondes|minutes|min|"
         "heures|ans|jours|semaines|mois|degrés|calories|litres|%")

with open(path, encoding="utf-8") as f:
    text = f.read().replace("\r\n", "\n").replace("\r", "\n")

out_lines = []
for line in text.split("\n"):
    if line.lstrip().startswith("<"):
        out_lines.append(line)
        continue
    s = line
    s = re.sub(r"(?<=\w)'(?=\w)", "’", s)
    s = re.sub(r"(?<=[^\s;!?])" + SP + r"([;!?])", FINE + r"\1", s)
    s = re.sub(r"(?<=[^\s:|-])" + SP + r":(?=[ *_]|$)", NB + ":", s)
    s = re.sub(r"«" + SP, "«" + NB, s)
    s = re.sub(SP + r"»", NB + "»", s)
    s = re.sub(r"^" + NB + "»", "»", s)
    s = re.sub(r"(?<=\d)[  ](?=\d{3}\b)", FINE, s)
    s = re.sub(r"(?<=\d) (?=(" + UNITS + r"))", NB, s)
    out_lines.append(s)

while out_lines and out_lines[-1] == "":
    out_lines.pop()

# Version d'origine (git HEAD) pour restituer les lignes blanches et contrôler le nombre de lignes
repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rel = os.path.relpath(os.path.abspath(path), repo).replace(os.sep, "/")
try:
    orig = subprocess.run(["git", "-C", repo, "show", "HEAD:" + rel], capture_output=True, check=True).stdout.decode("utf-8")
    o = orig.replace("\r\n", "\n").split("\n")
    while o and o[-1] == "":
        o.pop()
    if len(o) == len(out_lines):
        out_lines = [ol if (ol.strip() == "" and nl.strip() == "") else nl for ol, nl in zip(o, out_lines)]
    else:
        print(f"ATTENTION : {rel} : {len(o)} lignes dans HEAD, {len(out_lines)} maintenant")
except subprocess.CalledProcessError:
    print(f"(pas de version HEAD pour {rel} : contrôle des lignes ignoré)")

result = "\r\n".join(out_lines)
if final_nl:
    result += "\r\n"
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(result)
