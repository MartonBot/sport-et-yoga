"""Ajoute des marges transparentes à gauche et à droite des figures.

Sur liseuse (Kindle), une image étroite et haute affichée sur toute la
largeur du texte prend toute la hauteur de la page et repousse sa légende
sur la page suivante. En élargissant l'image par des bandes transparentes,
on abaisse sa hauteur affichée sans toucher à la photo elle-même.

Deux modes :
  --ratio R    (par défaut, R = 1.0) : chaque image dont le rapport
               largeur/hauteur est inférieur à R est élargie jusqu'à R ;
               les images déjà assez larges ne changent pas.
  --largeur L  : chaque image plus étroite que L pixels est élargie à L
               (toutes les figures à la même échelle).

Les marges sont transparentes : elles prennent la couleur du fond de la
page, en mode clair comme en mode sombre. Le script est idempotent : une
image déjà élargie n'est pas modifiée une seconde fois. Les originaux
restent dans git (git checkout images/figures pour revenir en arrière).

Usage :
  python tools/pad_figures.py                    # rapport 1.0, sur place
  python tools/pad_figures.py --ratio 1.1
  python tools/pad_figures.py --largeur 1973
  python tools/pad_figures.py --sortie build/figures   # sans toucher aux originaux
  python tools/pad_figures.py --essai            # affiche sans écrire
"""

import argparse
import math
from pathlib import Path

from PIL import Image

DOSSIER = Path(__file__).resolve().parent.parent / "images" / "figures"


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--ratio", type=float, default=1.0,
                      help="rapport largeur/hauteur minimal (défaut : 1.0)")
    mode.add_argument("--largeur", type=int,
                      help="largeur minimale en pixels (au lieu du rapport)")
    p.add_argument("--dossier", type=Path, default=DOSSIER,
                   help="dossier des figures (défaut : images/figures)")
    p.add_argument("--sortie", type=Path,
                   help="dossier où écrire les images (défaut : sur place)")
    p.add_argument("--essai", action="store_true",
                   help="affiche ce qui serait fait, sans rien écrire")
    args = p.parse_args()

    sortie = args.sortie or args.dossier
    if not args.essai:
        sortie.mkdir(parents=True, exist_ok=True)

    for f in sorted(args.dossier.glob("*.png")):
        im = Image.open(f).convert("RGBA")
        w, h = im.size
        if args.largeur:
            cible = args.largeur
        else:
            cible = math.ceil(h * args.ratio)
        if w >= cible:
            print(f"  {f.name:50} {w}x{h}  inchangee")
            if sortie != args.dossier and not args.essai:
                im.save(sortie / f.name, optimize=True)
            continue
        print(f"+ {f.name:50} {w}x{h} -> {cible}x{h}")
        if args.essai:
            continue
        neuve = Image.new("RGBA", (cible, h), (255, 255, 255, 0))
        neuve.paste(im, ((cible - w) // 2, 0))
        neuve.save(sortie / f.name, optimize=True)


if __name__ == "__main__":
    main()
