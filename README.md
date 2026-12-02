# sport-et-yoga

## Générer l'EPUB

Depuis la racine du dépôt :

```
pandoc metadata.yaml chapters/*.txt -f markdown-implicit_figures --resource-path=chapters --lua-filter tools/epub-links.lua --split-level=2 -o sport-et-yoga.epub
```

- `metadata.yaml` : titre, auteurs, langue, couverture (`images/cover-epub.jpg`) et feuille de style (`styles/livre.css`).
- `-f markdown-implicit_figures` : pas de légende en double tirée du texte alternatif des images (voir lexique.md).
- `--resource-path=chapters` : les images sont référencées en `../images/…` depuis les chapitres.
- `tools/epub-links.lua` : rend internes les liens entre chapitres (table des matières, liste des illustrations).
- `--split-level=2` : un fichier XHTML par chapitre (`##`), et non par partie (`#`).

La couverture se régénère avec `python tools/make_cover.py`.

##  Todos

- put the text in libreoffice with spell check
- Check that all apostrophes use curly apostrophe character ’
- Check that all occurrences of Hatha Yoga are consistent
- Check that all asana and pranayama names are using consistent accentuation
- au-delà avec un trait d'union
- faire une passe avec "si tu rencontres des tournures inelegantes ou maladdroites, propose une alternative" ainsi que "termes desuets, surannes ou maladroits"
- decouper toutes les images et illustrations avec leur numero. Elles seront placees au mieux.
- Pashchimatāna -> paschimottanasana
- remplacer Cf. par voir
- *Effet thérapeutique :* mettre sur sa propre ligne, enlever le :
- le/la viparītā-karanī
- Shrīmad Kuvalayānanda a Lonavala
- faire une passe pour ajouter des virgules la ou elles manquent dans les phrases. Aussi harmoniser les etc. et les points de suspension.
- psyché -> miroir
- verifier les exercices de pranayama et asana, et que leur description correspond bien a leur nom
- references a des figures cassees (les enlever)
- enlever les pages dans le tableau d'exercices et mettre des liens vers la description


PROBLEMES
- passages en italiques sur une seule ligne (Ami, toi seul est ton secret)
- pas d'alineas en debut de paragraphes
- l'ancre vers l'execution des exercices doit etre placee juste avant le "execution"