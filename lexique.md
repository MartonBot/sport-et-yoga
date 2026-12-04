# Lexique et règles de correction — *Sport et Yoga*

Document de référence pour la correction du livre (fichiers `chapters/00-table-des-matieres.txt` à `chapters/24-liste-des-illustrations.txt`, nommés `xx-[yy-]titre-du-chapitre-ou-partie.txt`, où `yy` est le numéro romain du chapitre : `04-I-l-histoire-veridique-d-un-enfant-souffreteux.txt`). Il remplace toute consigne antérieure.

**Ordre de priorité en cas de doute :** § 1 (décisions de l'auteur) > § 6 (décisions par fichier) > § 2 à 4 (règles et conventions) > § 5 (lexique).

**Fichiers :** 00 Table des matières · 01 Préface · 02 Avant-propos · 03 Première partie · 04 I · 05 II · 06 III · 07 IV · 08 V · 09 VI · 10 VII · 11 VIII · 12 IX · 13 Deuxième partie · 14 X · 15 XI · 16 XII · 17 XIII · 18 XIV · 19 XV · 20 XVI · 21 XVII · 22 XVIII · 23 Liste des illustrations.

**Notation :** « 18×12 » = 12 occurrences dans le fichier 18.

**Sommaire :** 1. Décisions générales de l'auteur · 2. Orthographe et typographie · 3. Règles de correction · 4. Sanskrit · 5. Lexique · 6. Décisions par fichier · 7. Points de fond laissés tels quels · 8. Outils, méthode et avancement

---

## 1. Décisions générales de l'auteur

Ces décisions s'appliquent à tout le livre. Les décisions propres à un fichier sont au § 6.

| Sujet | Décision |
|---|---|
| Orthographe | Rectifications de 1990, sauf l'accent circonflexe (§ 2.1). |
| Espaces | Espace fine insécable là où la règle la demande (§ 2.2). |
| Imparfait du subjonctif | Gardé (*pût*, *dégringolât*, *eût profité*). |
| Translittération du sanskrit | *sh*, *ch*, voyelles longues ā ī ū conservées, sans points souscrits (§ 4). |
| Hatha-yoga | **Hatha-yoga** avec majuscule, partout (« le Hatha-yoga »). De même **Rāja-yoga**, **Jnāna-yoga**, **Karma-yoga**. Mais **hatha-yogin** et **hatha-yoguique** en minuscules. |
| MOI, SUR-MOI | Toujours en capitales : **MOI**, **SUR-MOI**. |
| Kundalinī | **Kundalinī** pour la déesse personnifiée (et sa « montée ») ; **la kundalinī** pour l'énergie. |
| Noms propres | **Shrīmat Kuvalayānanda** ; **Lonavala** (et non Lonavla). |
| « hindou », « Esquimau » | Gardés, au sens de l'auteur. |
| Titres | Pas de point final ; majuscule au premier mot seulement (§ 2.3). |
| Niveaux de titres | Partie en `# ` (« # PREMIÈRE PARTIE ») ; chapitre en `## ` (« ## IX. … ») ; sous-titres de chapitre en `### `, puis `#### `. |
| Rubriques techniques | Sur leur propre ligne, sans deux-points (§ 3.4) : fichiers 17, 18 et 19. |
| Nombres dans les mesures | Les mesures chiffrées s'écrivent en chiffres (20 : « 55 kilos », « 3,5 kilos » ; 07 : « 1,5 litre », « 5 litres »). Les poids racontés dans un récit ou un dialogue restent en lettres (10). Les pourcentages restent en lettres (06, 07, 09). |
| Ponctuation et italique | La ponctuation qui suit un terme ou un segment en italique commencé en cours de phrase reste en romain (*sarvāngāsana*, ; *une fin en soi*.). Elle reste en italique quand l'italique couvre la phrase entière (poèmes, maximes, phrases soulignées). |

---

## 2. Orthographe et typographie

### 2.1 Orthographe rectifiée (1990)

**Appliquée :**
- accent grave au futur et au conditionnel des verbes du type *céder* (*révèlera*, *cèderait*), et dans *évènement*, *règlementaire* ;
- soudure des composés en *auto-*, *contre-*, *entre-*, *extra-*, *intra-*, *sur-* (*autoéducation*, *autosuggestion*, *entretemps*), sauf si la rencontre de deux voyelles gêne la lecture (*intra-abdominal*) ;
- pluriels réguliers des noms composés (*des après-midis*) ;
- verbes en *-eler* et *-eter* conjugués comme *peler* et *acheter* (*il ruissèle*), sauf *appeler*, *jeter* et leurs composés ;
- tréma déplacé (*aigüe*, *ambigüe*) ;
- numéraux composés reliés par des traits d'union (*vingt-et-un*, *trente-et-une*, *trois-cents*).

**Non appliquée :** la suppression de l'accent circonflexe sur *i* et *u* (*maîtrise*, *connaître*, *paraître* restent), sauf demande explicite.

### 2.2 Espaces

| Contexte | Caractère |
|---|---|
| Avant ; ! ? | espace fine insécable U+202F |
| Avant : | espace insécable U+00A0 |
| À l'intérieur des guillemets « » | espace insécable U+00A0 |
| Séparateur de milliers (84 000) | espace fine insécable U+202F |
| Entre un nombre et son unité (10 centimètres, 38 degrés, 5 min), après n° | espace insécable U+00A0 |

Le script `tools/normalize.py` applique ces règles (§ 8). Il ne connaît pas l'unité « litre » au singulier : insérer l'espace insécable à la main.

### 2.3 Autres règles

- **Apostrophe** typographique ’ partout.
- **Guillemets** français « » ; guillemets anglais “ ” seulement à l'intérieur d'une citation.
- **Tiret d'incise** : tiret long « — », jamais « – » ni « - ».
- **Points de suspension** : caractère « … » ; « etc. », jamais « etc… ».
- **Titres** (tous niveaux) : pas de point final ; majuscule au premier mot seulement (« L'histoire véridique d'un enfant souffreteux », « Première semaine »). Les titres entièrement en capitales dans l'original restent en capitales (« ## PRÉFACE », « # PREMIÈRE PARTIE », « HATHA-YOGA PRATIQUE » en sous-titre).
- **Sous-titres** : un sous-titre qui accompagne un titre sans ouvrir de section s'écrit sur la ligne qui suit le titre, sans signe `#`, en italique et centré : `<div class="sous-titre"><em>Postures du corps</em></div>`, suivi d'une ligne vide ; il garde ses capitales éventuelles.
- **Mise en page (EPUB)** : la présentation passe par la feuille de style `styles/livre.css`, à fournir au convertisseur (`pandoc … --css styles/livre.css`) ; elle centre les titres de niveaux 1 et 2 (`#`, `##`) et la classe `sous-titre`, et aligne à droite la classe `attribution`. Les titres restent en Markdown ; aucun style inline (`style="…"`) dans les chapitres. Cas : 13, 16, 17, 18. Dans la table des matières (00), titre et sous-titre sont réunis par un tiret long (« XIV. Āsanas — Postures du corps »).
- **Nombres** :
  - en lettres pour les âges, les durées et les petites quantités dans le récit (« à quinze ans », « trente-deux secondes ») ;
  - en chiffres pour les mesures, les dates, les grandes quantités et les tableaux (« 10 centimètres », « 1879 », « 6 000 ans », « 84 000 postures ») ;
  - ne pas commencer une phrase par un chiffre ;
  - dans les consignes techniques, garder l'écriture de l'auteur si elle est cohérente dans l'exercice.
- **Numéro** : « n° 1 », jamais « N° 1 ».
- **Renvois** : « voir », jamais « cf. » ; figure insérée comme image dans son propre paragraphe, `![Figure 9 — Padmāsana](../images/figures/fig-09-padmasana.png)`, le texte alternatif reprenant le numéro et la légende de la liste des illustrations (23) ; une image regroupant deux figures porte les deux légendes, séparées par un point ; dans les chapitres XIII et XIV (17, 18), les images d'une section suivent immédiatement le texte de sa description (*Description*, *Exécution*, *Première variante — Exécution*), et celles d'une variante suivent la rubrique *Variante* (Fig. 33) ou la phrase qui la décrit (Fig. 24, 25) ; dans le chapitre XV (19), l'image d'un exercice suit le texte de sa description (pour le *Lancement du javelot*, avant le paragraphe de commentaire « Beaucoup de sportifs… » ; pour la *Lutte*, avant le paragraphe général qui clôt la série) ; dans une phrase, « la figure 16 ».
- **Poèmes et vers** : un vers par ligne, chaque ligne précédée de `| ` (*line block* pandoc), sinon les vers sont fusionnés en un seul paragraphe dans l'EPUB ; ni deux espaces ni barre oblique inverse en fin de ligne. Exemple : `| *Toi seul peux y entrer !*` (02).
- **Paragraphes** : alinéa de 1,5 em et pas de blanc entre les paragraphes, définis dans `styles/livre.css` (règle `p`) ; rien à ajouter dans les chapitres.
- **Astérismes** : un séparateur ⁂ s'écrit `<div class="asterisme">⁂</div>`, entouré de lignes vides, centré par la feuille de style (17, 18, 21).
- **Signatures et attributions** : sans point final, alignées à droite par `<div class="attribution">Nom</div>` (style dans `styles/livre.css`) sur leur propre ligne, entourée de lignes vides (01, 02, 21).
- **Légendes** : sous chaque image, sur la ligne suivante, `<div class="legende">Padmāsana</div>`, centrée par la feuille de style ; texte repris de la liste des illustrations (23), sans le préfixe « Figure 9 — » ; pour une image regroupant deux figures, les deux légendes séparées par `<br>` ; figures 2 à 4 sans légende (celle de la figure 1 vaut pour la série) et figure 5 sans légende, sur décision de l'auteur ; le numéro répété en fin de légende de la liste (« …, premier stade, 6 ») n'est pas repris. Style dans `styles/livre.css` ; convertir avec `pandoc -f markdown-implicit_figures` pour éviter une légende en double tirée du texte alternatif.
- **Ancres de figure** : chaque image est précédée d'une ligne `<a id="figure-9"></a>` (deux ancres sur la même ligne pour une image regroupant deux figures), puis d'une ligne vide ; cible des liens de la liste des illustrations (23), portés par la légende (`| 9 | [Padmāsana](18-XIV-asanas.txt#figure-9) |` ; une ligne regroupant plusieurs figures pointe vers la première). +2 lignes par image (12, 15, 17, 18, 19).
- **Illustrations** : l'image et sa légende sont entourées de `<div class="illustration">` (ligne avant l'image) et `</div>` (ligne après la légende, ou après l'image si elle n'en a pas), sans ligne vide à l'intérieur ; la feuille de style empêche la liseuse de séparer l'image de sa légende entre deux pages et limite la hauteur de l'image (12, 15, 17, 18, 19).
- **Rubriques d'exercice** (XIII, XIV) : *Exécution*, *Effet thérapeutique*, *Effet psychique*, *Description*, *Variante* s'écrivent `<div class="rubrique">*Exécution*</div>`, sur leur propre ligne entourée de lignes vides ; la feuille de style les sépare du paragraphe précédent par un blanc, sans alinéa.
- **Ancres d'exercice** (XIII, XIV) : une seule ancre par exercice, sur sa propre ligne juste avant le titre, suivie d'une ligne vide : `<a id="kumbhaka"></a>` puis `### 2. Kumbhaka` (identifiant sans numéro, en minuscules sans diacritiques, mots séparés par des traits d'union) ; cible de la table des matières (00) et du programme du 22. Seule exception : `<div class="rubrique"><a id="vakrasana-2"></a>*Seconde variante — Exécution*</div>`, la seconde variante n'ayant pas de titre propre.
- **Ancres de section** : pour les titres sans ancre d'exercice, `<a id="section-siddhasana"></a>` en fin de titre (préfixe `section-`, nom sans numéro, sans parenthèse finale, en minuscules sans diacritiques, *œ* → *oe*).
- **Liens internes** : vers une section d'un autre chapitre, `[texte](17-XIII-pranayama.txt#kumbhaka)`, vers l'ancre d'exercice ou, à défaut, l'ancre de section.
- **Majuscules** :
  - Occident, Orient ; les Occidentaux, l'Occidental, les Orientaux (noms) ; occidental, oriental (adjectifs) ;
  - « le dieu Shiva » (minuscule devant un nom de divinité) ; Dieu (absolu) ;
  - université, laboratoire, institut en minuscule, sauf en tête d'un nom officiel ;
  - Vie, Être, Conscience prennent la majuscule quand ils désignent le principe, de façon cohérente dans un même passage ;
  - « notre mère la Nature » (Nature personnifiée).
- **Italique** : titres d'ouvrages, sans guillemets (*L'esprit est tout*, *Hatha-yoga-pradīpikā*) ; mots et locutions latins (*Medicus curat, natura sanat*, *unio mystica*, *Mens sana in corpore sano*, *rectus abdominis*, *quadratus lumborum*). Ponctuation : voir le § 1.

### 2.4 Mots français à harmoniser

| Correct | Variantes |
|---|---|
| côlon | colon |
| goitre | goître |
| au-delà, par-delà, par-dessus | au delà, par delà, par dessus |
| entretemps | entre-temps |
| miroir | psyché, psychée |
| débutants | commençants |
| fakir | faquir |
| en Inde | dans l'Inde, aux Indes ; sauf avec un adjectif (« dans l'Inde ensoleillée », « l'Inde ancienne ») |

---

## 3. Règles de correction

### 3.1 Principes

1. **Ne jamais changer le sens**, ni les consignes techniques (durées, nombres de respirations ou de répétitions, côtés droit et gauche, précautions et contre-indications), sans le signaler dans les questions.
2. **Structure markdown intacte** : niveaux de titres, listes, tableaux, liens, images (y compris le texte alternatif), balises HTML (`<div class=…>`), lignes vides, nombre de lignes. Seules exceptions : les rubriques techniques (§ 3.4) et les ajouts décidés au § 6 (18, 00).
3. **Citations et textes traditionnels** (Bible, Ramacharaka, Gates, Völgyesi, ayurvéda, Paracelse, Vivekānanda, Bouddha, Rukmini Devi, Ramana Maharshi, proverbes, poèmes de l'auteur) : ne pas toucher au fond. On corrige seulement la typographie, l'orthographe et la graphie des noms.
4. **Aucun ajout ni aucune suppression de substance** (nouveau paragraphe, traduction) sans accord.
5. **Nom sanskrit douteux** : ne pas l'inventer, le signaler.

### 3.2 Ce qu'on corrige

- **Orthographe, grammaire, conjugaison, accords**, en orthographe de 1990.
- **Syntaxe et style** : phrases peu claires, lourdes, ambiguës ou redondantes, avec le moins d'intervention possible. On garde la voix de l'auteur, sans lisser : vouvoiement du lecteur, tutoiement des poèmes et des dialogues avec le maître, ellipses expressives (« Nombreux ceux qui… »).
- **Ponctuation** : virgules pour la lisibilité (après un complément circonstanciel en tête de phrase, autour des incises) ; points-virgules entre propositions juxtaposées.
- **Vocabulaire daté**, sauf choix stylistique manifeste ou citation : *dérangement* → *trouble* ; *je puis* → *je peux* ; *commencer de* → *commencer à* ; *atteindre à* → *atteindre* ; *il s'en faut de beaucoup que… ne* → *être loin de*.
- **Anglicismes et impropriétés** : *radiation* → *rayonnement* ; *convolutions* → *circonvolutions* ; *vortex* → *tourbillon* ; *positif* (au sens de net) → *net* ; *nous frappe comme* → *nous paraît* ; *pour les fins de* → *à* ; *venir à l'existence* → *naître* ; *suppression* (sens psychologique) → *refoulement* ; *pathogénique* → *pathogène* ; *réjuvénation* → *rajeunissement* (sauf au 17, § 6) ; *s'irradier* → *rayonner* (l'emploi transitif d'*irradier* est gardé) ; *émaner quelque chose* → *quelque chose émane de nous*.
- **Répétitions proches** : un synonyme naturel, sans recherche.
- **Incohérences factuelles évidentes** (une seule thyroïde, renvoi à un chapitre inexistant) : corrigées et signalées dans le journal. Pour une question de fond, on signale seulement (§ 7).

### 3.3 Exceptions conservées

Les formes ci-dessous contredisent les règles générales, mais l'auteur a décidé de les garder (détail au § 6) :
- « est : Yoga. » (05) ;
- « Ayurvéda » (06) ;
- *Hatha Yoga Pradīpikā* (10) ;
- « réjuvénateur », « réjuvénation » (17) ;
- « Maharaja » et la formulation du laboratoire (07).

### 3.4 Rubriques techniques (17, 18, 19)

L'original écrit la rubrique en tête de paragraphe, suivie d'un deux-points :

```
*Effet thérapeutique :* Magnifique détente pour le cœur. Réduit…
```

La forme corrigée met la rubrique sur sa propre ligne, sans deux-points, suivie d'une ligne vide puis du texte :

```
*Effet thérapeutique*

Magnifique détente pour le cœur. Réduit…
```

- **17 et 18** : *Exécution*, *Effet thérapeutique*, *Effet psychique*, *Description*, *Variante* ; rubriques composées au format « *Première variante — Exécution* ».
- **19** : les 14 intitulés d'exercices (*Lancement du javelot*, *Escrime*, *Poids et haltères*, *Refente des bûches*, *Course*, *Boxe*, *Natation*, *Fauchage*, *Se hisser à la force des bras*, *Marche à quatre pattes*, *Puiser de l'eau*, *Tirer sur une corde*, *Grimper à la corde*, *Lutte*).

Les autres paragraphes ne bougent pas. Le nombre de lignes augmente : l'avertissement du script est attendu.

---

## 4. Sanskrit

| Point | Règle |
|---|---|
| Translittération | ś/ṣ → *sh* ; c → *ch* ; ṛ → *ri* ; ñ, ṅ, ṇ, ṃ → *n* ou *m* ; ṭ, ḍ → *t*, *d* ; ā ī ū conservés. Ex. : ākāśa → *ākāsha* ; dṛṣṭi → *drishti* ; ājñā → *ājnā* ; siṃha → *simha*. |
| Italique | Noms de techniques et termes sanskrits rares dans le texte courant (*sarvāngāsana*, *kumbhaka*, *nādī*, *yama*). |
| Romain | Termes génériques ou entrés en français : yoga, yogin, āsana, prānāyāma, prāna, chakra, gourou, ashram, fakir, brahmane, karma, rishi, Hatha-yoga. Romain aussi dans les titres, les tableaux, la table des matières et les légendes. |
| Majuscules | Minuscule dans le texte courant (« le *padmāsana* »). Majuscule initiale en début de titre, de cellule de tableau ou de ligne de table des matières. Second élément d'un composé en minuscule (*Ardha-matsyendrāsana*). Majuscule aux noms propres : divinités, chakras, personnes, lieux. |
| Pluriel | -s à la française : āsanas, chakras, yogins, mudrās, prānāyāmas. |
| Genre | Masculin : āsana, prānāyāma, prāna, bandha, chakra, kumbhaka, kapālabhāti, yoga-mudrā, simha-mudrā, uddīyāna. Féminin : nauli, bhastrikā, viparīta-karanī, nādī, kundalinī, *Hatha-yoga-pradīpikā*. |
| Sanskrit + traduction | Titres et table des matières : `Padmāsana (pose du lotus)`, traduction en minuscules. Dans le texte courant, le sanskrit seul, comme l'auteur ; ne pas ajouter de traduction. |

---

## 5. Lexique

Colonne « Variantes » : formes à rechercher et à corriger.

### 5.1 Voies du yoga

| Canonique | Variantes | Remarque |
|---|---|---|
| yoga, pl. yogas | Yoga hors début de phrase | « le yoga du corps ». Exception : 05 (§ 3.3). |
| Hatha-yoga | Hatha-Yoga, Hatha yoga, Hatha Yoga, hatha-yoga | HATHA-YOGA dans un titre en capitales. |
| hatha-yogin, pl. hatha-yogins | Hatha-Yogin, Hatha-yogin | |
| hatha-yoguique | Hatha yoguique(s) | |
| Rāja-yoga, Jnāna-yoga, Karma-yoga | Raja-Yoga, Rāja yoga, Rāja-Yoga, Jnana-Yoga, Jnāna-Yoga, Karma-Yoga | |
| yogin, pl. yogins | Yogin hors début de phrase ; yogi | |
| yoguique | yogique | |

### 5.2 Āsanas

| Canonique | Traduction (titres, table des matières) | Variantes |
|---|---|---|
| āsana (masc.) | — | asana(s) ; « āsanas accompagnées » |
| padmāsana | pose du lotus | |
| siddhāsana | pose de méditation | |
| supta-vajrāsana | — | |
| ardha-matsyendrāsana | — | Ardha-Matsyendrāsana |
| vakrāsana, pl. vakrāsanas | posture tordue | |
| matsyāsana | pose du poisson | |
| pashchimottānāsana | — | Pashchimatāna, pashchimatāna, pashchimatāsana |
| pādahastāsana | pose de la cigogne | padahastāsana, Padahastāsana |
| trikonāsana | pose triangulaire | |
| bhujangāsana ; *bhujanga* | pose du cobra | |
| ardha-bhujangāsana | — | |
| shalabhāsana ; *shalabha* | pose de la sauterelle | |
| ardha-shalabhāsana | — | |
| dhanurāsana ; *dhanus* | pose de l'arc | |
| mayūrāsana ; *mayūra* | pose du paon | |
| sarvāngāsana ; *anga*, *sarva* | pose du corps tout entier | sarvangāsana |
| viparīta-karanī (fém.) ; *viparīta*, *karanī* | — | viparītā-karanī, Viparītā-karanī ; « le viparīta-karanī » |
| shīrshāsana ; *shīrsha* | — | shirshāsana ; *shīrsh* |
| halāsana ; *hala* | pose de la charrue | |
| simhāsana | pose du lion | |
| shavāsana ; *shava* | pose du cadavre | |
| eka-hasta-bhujāsana | — | 17, appendice (exercices pour élèves avancés) ; figures 57-58 |
| bhujapīdāsana | — | 17, appendice (exercices pour élèves avancés) ; figure 59 |
| nāvāsana | — | 17, appendice (exercices pour élèves avancés) ; figure 60 |
| bhekāsana | — | 17, appendice (exercices pour élèves avancés) ; figure 61 |
| bakāsana | — | 17, appendice (exercices pour élèves avancés) ; figure 62 |
| kukkutāsana | — | 17, appendice (exercices pour élèves avancés) ; figure 63 |
| pādāngushthāsana | — | 17, appendice (exercices pour élèves avancés) ; figure 64 |
| vrikshāsana | — | 17, appendice (exercices pour élèves avancés) ; figure 65 |
| *prānāyāma-āsana* | — | autre nom du shalabhāsana (15) |

### 5.3 Prānāyāma et respiration

| Canonique | Variantes | Remarque |
|---|---|---|
| prānāyāma (masc.), pl. prānāyāmas | pranayama | |
| *kumbhaka* (masc.) | | rétention du souffle |
| *pūraka*, *rechaka* | | inspiration, expiration |
| *ujjāyī* | | « Ujjāyī « SSS » » (22) gardé |
| *kapālabhāti* (masc.) | « la kapālabhāti » | |
| *bhastrikā* (fém.) | | |
| *sukha-pūrvaka* | Sukha Purvak, Sukha Pūrvak | sous-titre : « le prānāyāma confortable » |
| souffle « HA » | « Ha » | Le son en capitales ; les lettres *ha* et *tha* (05) en italique minuscule. |
| prānique | | |

### 5.4 Mudrās, bandhas, kriyās, drishtis

| Canonique | Variantes | Remarque |
|---|---|---|
| *mudrā*, pl. *mudrās* | mudra, mudras | |
| *yoga-mudrā* (masc.), *simha-mudrā* (masc.) | yoga-mudra, Yoga-mudra, simha-mudra | |
| *bandha* (masc.) | | |
| *uddīyāna-bandha* ; *uddīyāna* (masc.) | uddiyāna, Uddiyāna, uddiyāna-bandha | Appelé « exercice », pas āsana (15, 18). |
| *jihvā-bandha* | | contraction de la langue |
| *nauli* (fém.) ; *dakshina-nauli*, *vāma-nauli* | « le nauli » | Appelée « exercice », pas āsana. |
| *nauli-kriyā* | nauli-kriya | |
| *bhrū-madhya-drishti* | | concentration entre les sourcils |
| *nāsāgra-drishti* | | concentration sur le bout du nez |

### 5.5 Corps subtil

| Canonique | Variantes | Remarque |
|---|---|---|
| prāna (masc.) | | |
| *ākāsha* | ākāśa | |
| Kundalinī / la kundalinī | | § 1 |
| chakra, pl. chakras | | |
| *padma*, pl. *padmas* | | lotus |
| *nādī* (fém.) ; *idā-nādī*, *pingalā-nādī*, *sushumnā-nādī* | nādi, idā-nādi, pingalā-nādi | En italique, sans guillemets. |
| Mūlādhāra, Svādhishthāna, Manipūra, Anāhata, Vishuddha, Ājnā, Sahasrāra | Muladara, Svadischtana, Manipura, Anahata, Vischuda, Adschna, Sahasrara | Graphies du texte courant et du texte alternatif de l'image (12). Les intitulés en gras capitales du 12 restent sans diacritiques (**MULADHARA**, **SVADHISHTHANA**, **MANIPURA**, **ANAHATA**, **VISHUDDHA**, **AJNA**, **SAHASRARA**). |
| *samādhi* | | |

### 5.6 Autres termes

| Canonique | Variantes | Remarque |
|---|---|---|
| gourou | Gourou | romain, minuscule |
| ashram, pl. ashrams | | romain |
| *chela* | « Chela » | italique, sans guillemets |
| rishi, pl. rishis | | romain |
| *maharshi* (nom commun) ; Maharshi (titre) | | |
| *yama*, *niyama* | | |
| *jīvan-mukta* | Jivan-mukti | |
| l'ayurvéda | Ayurvéda | exception au 06 (§ 3.3) |
| brahmane, fakir, hindou, hindouisme, sanskrit | faquir | |
| maharaja | Maharaja | exception au 07 (§ 3.3) |
| Shrī, Bhagavān | | |
| *dhandal*, *bhasky* (19) | | Inchangés : non identifiés avec certitude. |
| *Indian crawling* | « Indian crawling » | italique, sans guillemets |

### 5.7 Divinités et concepts

| Canonique | Variantes |
|---|---|
| Shiva (« le dieu Shiva »), Vishnou (« le dieu Vishnou ») | le Dieu Vishnou |
| Bouddha, Allah, Dieu, Jésus-Christ, Salomon, Adam, Éden, Paradis, le Seigneur, Homme-Dieu | |
| MOI | Moi |
| SUR-MOI | Sur-Moi, Sur-moi |
| Vie, Être, Conscience (principe) ; « notre mère la Nature » | § 2.3 |

### 5.8 Textes et ouvrages

| Canonique | Variantes |
|---|---|
| la *Hatha-yoga-pradīpikā* (fém.) | « le Hatha-yogin Pradipika » ; *Hatha Yoga Pradīpikā* gardé au 10 (§ 3.3) |
| la Bible ; l'Évangile selon saint Jean | |
| *L'esprit est tout* (Völgyesi) | |

### 5.9 Personnes

| Canonique | Variantes, remarque |
|---|---|
| Selvarajan Yesudian, Jean Herbert, Mohan Singh | |
| Elisabeth Haich | Elizabeth |
| Ramacharaka, Gates, Horace Fletcher, Lorand, Sajous, Pel, Völgyesi, Robert Heilig | |
| Hans Hoff | Hans Holff |
| Paracelse, Épicure, Archimède, Pestalozzi, Bircher-Benner | |
| Kahanamoku, « le champion hawaïen » | « le prince hawaïen » |
| John Kennedy | John E. Kennedy |
| Madame Potter | en toutes lettres |
| W. G. Anderson | |
| Eugène Sandow, « l'athlète d'origine prussienne, vedette des années 1890 » | « l'athlète allemand, la vedette de 1880 » |
| Vivekānanda ; A. Rukmini Devi | |
| Shrī Ramana Maharshi | Rāmana |
| Shrīmat Kuvalayānanda | Shrīmāth, Shrīmad |
| Matsyendra (« le yogin Bhagavān Matsyendra ») | |
| Sir Natwarsinhji Sahib Bahadur, Maharaja Rana de Porbandar (07) | Sir Natawarsinhaji ; une seule personne |

### 5.10 Lieux et institutions

| Canonique | Variantes, remarque |
|---|---|
| en Inde | dans l'Inde, aux Indes (§ 2.4) |
| Lonavala | Lonavla |
| le Laboratoire scientifique de recherches yoguiques de Lonavala | Libellé unique en 06, 09 et 18×2, sans capitales internes. Exception au 07 : « dans la ville de Lonavala (Poona) l'institut Kaivalyadhama, un laboratoire de recherche scientifique sur le yoga ». |
| l'université de Yale | Université de Yale |
| Madras, Calcutta, Poona, Porbandar, Chittoor | inchangés (noms d'époque) |
| Australie, Tibet, États-Unis, Newark, Waikiki, Hawaï | inchangés |

---

## 6. Décisions par fichier

Corrections non triviales appliquées (P2 = passe 2, P3 = passe 3) et formes laissées telles quelles sur décision de l'auteur. Toutes les corrections listées sont faites. Les images sont placées : chaque renvoi *[Fig. …]* a été remplacé par l'image correspondante.

| Fichier | Corrections appliquées | Laissé tel quel |
|---|---|---|
| 00 | P2 : table alignée sur les titres corrigés ; format `Padmāsana (pose du lotus)` ; graphies du lexique ; « ## HATHA-YOGA PRATIQUE » en capitales ; IV : « nous ne savons pas respirer » ; entrée 5 : « Sukha-pūrvaka (le prānāyāma confortable) » ; entrée 23 éclatée en trois lignes (Bhrū-madhya-drishti, Nāsāgra-drishti, Mouvements latéraux…), +2 lignes. Liste des illustrations déplacée dans le fichier 23. Tableaux remplacés par une liste imbriquée (parties, chapitres, sections ; numéros de section échappés, `1\. Respiration yoguique complète`) ; colonne des pages supprimée ; « # PREMIÈRE PARTIE », « # DEUXIÈME PARTIE » et « ## HATHA-YOGA PRATIQUE » deviennent des entrées de premier niveau (« DEUXIÈME PARTIE — HATHA-YOGA PRATIQUE ») ; entrée 23 renommée « Exercices des yeux » comme dans le 18, avec ses trois sous-entrées. Chaque entrée est un lien : vers le fichier pour les textes liminaires, les parties et les chapitres, vers l'ancre du titre pour les sections des chapitres XIII et XIV (`[2. Kumbhaka](17-XIII-pranayama.txt#section-kumbhaka)`, l'échappement `1\.` devient inutile) ; entrée « Liste des illustrations » ajoutée en dernier. Entrées raccourcies : sous-titres des chapitres XII, XIII et XIV (« — Le secret de la longévité »…) et traductions entre parenthèses (« (pose du cobra) »…) retirés ; les titres dans les chapitres les gardent. Sections des chapitres XIII et XIV retirées de la table : chacun de ces deux chapitres a désormais son propre sommaire en tête (`<div class="sommaire">`, voir 17 et 18). | |
| 01 | Signature : style inline remplacé par `<div class="attribution">` (`styles/livre.css`). | « si l'on ne dépasse pas le minimum de secondes prescrit » |
| 02 | P2 : Elizabeth → Elisabeth Haich ; par delà → par-delà. Signature : style inline remplacé par `<div class="attribution">` (`styles/livre.css`). | « Soyez conscient » au singulier ; MOI, SUR-MOI déjà en capitales |
| 04 | P2 : faquir → fakir. | |
| 05 | P3 : Moi → MOI (×11). | « est : Yoga. » ; « irradier » transitif ; phrase « L'homme porte en soi les caractères de son être qui envoient du positif… » (claire dans son contexte) |
| 06 | P2 : Hans Holff → Hans Hoff ; Lonavla → Lonavala ; libellé du laboratoire. P3 : Moi → MOI (×19), Sur-Moi → SUR-MOI. | « connue sous le nom d'Ayurvéda » ; « irradier » transitif |
| 07 | P2 : Lonavla → Lonavala ; guillemet fermant orphelin supprimé (paragraphe « *L'homme civilisé ne sait pas respirer !* »). P3 : volumes pulmonaires en chiffres (« que 0,5 litre d'air », « encore 1,5 litre », « Un autre volume de 1,5 litre passe », « 3,5 litres », « encore 1,5 litre d'air résiduel », « environ 5 litres ») ; « notre Mère, la Nature » → « notre mère la Nature ». | « Sir Natwarsinhji Sahib Bahadur, Maharaja Rana de Porbandar » ; « l'institut Kaivalyadhama, un laboratoire de recherche scientifique sur le yoga » ; « régénérer toute la race » |
| 08 | P2 : *ākāśa* → *ākāsha* ; titre en `## ` (« ## V. Qu'est-ce que le « prāna » ? »). P3 : Moi → MOI, Sur-Moi → SUR-MOI. | « médium » (personne hypnotisée) |
| 09 | P2 : apostrophes droites (328) ; « le *Bhastrika* » → « le *sukha-pūrvaka* » (la description est celle d'une respiration alternée) ; « aflachi » → « affaibli » ; Lonavla → Lonavala ; libellé du laboratoire. P3 : Moi → MOI. | Formulations des consignes de la respiration complète (« nous respirons ; en ce faisant », « encore au moins autant qu'on ne l'avait fait ») |
| 10 | P2 : « le Hatha-yogin Pradipika » → « la *Hatha Yoga Pradīpikā* » ; « John E. Kennedy » → « John Kennedy » ; « le prince hawaïen » → « le champion hawaïen » ; « canaque » → « un surfeur de la plage de Waikiki » ; « Dans l'après-midi, peu après le coucher du soleil » → « En fin de journée, peu après le coucher du soleil » ; règle de natation clarifiée (« nous ne devrions jamais nager plus d'une demi-heure à la fois et, les jours où nous nageons, nous devrions supprimer les exercices de respiration que nous faisons chez nous ») ; titre en `## `. | *Hatha Yoga Pradīpikā* ; « quelques semaines » / « plusieurs mois » à Madras ; poids en lettres (récit) |
| 11 | P2 : « races primitives » → « peuples primitifs » ; citrons « amers » → « acides » ; titre en `## `. P3 : Moi → MOI. | « régime varié » puis « régime mixte » ; « fruits à noyau » |
| 12 | P2 : « Dans le premier chapitre » → « Dans le chapitre II » ; noms des chakras et texte alternatif de l'image ; Kundalinī / kundalinī selon le sens (« l'énergie que nous appelons kundalinī », « libère la kundalinī », « le siège de la kundalinī ») ; *nādī* ; « le Dieu Vishnou » → « le dieu Vishnou » ; « Rāja yoga » → « Rāja-yoga » ; « Hatha yoguiques » → « hatha-yoguiques » ; *chela* ; titre en `## `. P3 : Moi → MOI, Sur-Moi → SUR-MOI ; double espace. Légendes `<div class="legende">` ajoutées sous les images. | « Sahasrāra : c'est Vishnou » ; intitulés des chakras en gras capitales sans diacritiques |
| 13 | Sous-titre « ## HATHA-YOGA PRATIQUE » → « *HATHA-YOGA PRATIQUE* » (§ 2.3, sous-titres). Sous-titre centré par `<div class="sous-titre">…</div>` (feuille de style `styles/livre.css`). | « HATHA-YOGA PRATIQUE » en capitales |
| 14 | P2 : titre → « X. Le pouvoir constructeur de la conscience » ; *viparīta-karanī* ; côlon ; « gel » → « gelures » ; titre en `## `. P3 : Moi → MOI (×13). | |
| 15 | P2 : macrons (sarvāngāsana, shīrshāsana, uddīyāna, pādahastāsana, pashchimottānāsana) ; « le nauli » → « la nauli » ; *simha-mudrā* ; « la pituite » → « l'hypophyse » ; « acide carbonique » → « gaz carbonique » ; *uddīyāna*, *nauli*, *jihvā-bandha* appelés « exercices » (« dans les exercices *uddīyāna* et *nauli* », « parmi les exercices les plus difficiles », « Les exercices suivants conviennent… ») ; titre en `## `. Ajout, à la demande de l'auteur, du renvoi *[Fig. 1, 2, 3, 4]* sous le titre. Légendes `<div class="legende">` ajoutées sous les images. | |
| 16 | P2 : macrons (sarvāngāsana, shīrshāsana, uddīyāna-bandha, viparīta-karanī). P3 : « ### Le secret de la longévité » (au lieu des capitales), puis sous-titre « *Le secret de la longévité* » (§ 2.3). Sous-titre centré par `<div class="sous-titre">…</div>` (feuille de style `styles/livre.css`). | |
| 17 | P2 : rubriques techniques (§ 3.4) ; « Sukha Purvak » → « Sukha-pūrvaka » ; kapālabhāti au masculin ; « commençants » → « débutants » ; « etc… » → « etc. » ; « médium » (doigt) → « médius ». P3 : « ### Exercices respiratoires » (aujourd'hui sous-titre « *Exercices respiratoires* », § 2.3), « ### 1. Respiration yoguique complète » (au lieu des capitales). Ajout, à la demande de l'auteur, des renvois *[Fig. 6]*, *[Fig. 7]*, *[Fig. 8]* sous les titres Respiration abdominale, médiane et supérieure. Ancres `<a id="…"></a>` ajoutées en fin des rubriques *Exécution* des exercices (17 ancres, dont `pranayama-1` à `pranayama-7` pour les sept petits exercices), cibles des liens du 22. Ancres `<a id="section-…"></a>` en fin des titres de sections (### et, pour le 18, les sous-titres de la section 23), cibles de la table des matières. Sous-titre centré par `<div class="sous-titre">…</div>` (feuille de style `styles/livre.css`). Légendes `<div class="legende">` ajoutées sous les images. | « effet réjuvénateur », « une réjuvénation de l'organisme » (41) |
| 18 | P2 : rubriques techniques (§ 3.4), dont « *Première variante — Exécution* » ; ardha-matsyendrāsana : « le *matsyendrāsana* » → « le *matsyāsana* » (flexions arrière), et « avec la main gauche saisir la cheville gauche » → « passer le bras gauche derrière le dos et, avec la main gauche, saisir la cuisse droite » ; trikonāsana : « fléchir de même le tronc vers la gauche en expirant » ajouté ; bhrū-madhya-drishti : description de la *nāsāgra-drishti* ajoutée (+2 lignes) ; shīrshāsana : la fin du passage devient « Voir, à ce sujet, les effets thérapeutiques du sarvāngāsana, similaires au shīrshāsana que les yogins appellent « roi des āsanas ». » ; *karanī* : « signifie « action », « pratique » ou « ce qui est fait » » ; Shrīmāth, Shrīmad → Shrīmat Kuvalayānanda ; « au chapitre I sur la colonne vertébrale » → « au chapitre II » ; « (cf. *viparītā-karanī*.) » → « (voir *viparīta-karanī*.) » ; « pour le viparītā-karanī » → « pour la viparīta-karanī » ; colon → côlon ; goître → goitre ; au delà → au-delà ; par dessus → par-dessus ; « aux Indes » → « en Inde » ; Occidentaux, Orientaux (noms) ; Lonavla → Lonavala ; « muscles rectaux » → « grands droits (de l'abdomen) » ; « enfants attardés » → « enfants en retard de développement ». P3 : « ### Postures du corps » (au lieu des capitales ; aujourd'hui sous-titre « *Postures du corps* », § 2.3) ; Moi → MOI.  Ajout, à la demande de l'auteur, du § « 25. Exercices pour élèves avancés » (figures 57 à 65), rédigé d'après les photos ; Shavāsana renuméroté 26. Renvois de figures recalés sur la liste des illustrations (aujourd'hui 23) : § 10 → Fig. 23 en tête et Fig. 24, 25 après la phrase sur le *padmāsana* ; § 11 → 26 à 29 ; § 12 → 30 ; § 13 → 31 ; § 14 → 32, 33 ; § 19 → 39, 40. Renvois ajoutés : § 5 → Fig. 16, 17 ; § 22 → Fig. 49, 50, 51. Ancres `<a id="…"></a>` ajoutées en fin des rubriques *Exécution* des āsanas cités au 22 (24 ancres, dont `vakrasana-2` sur *Seconde variante — Exécution*). Ancres `<a id="section-…"></a>` en fin des titres de sections (### et, pour le 18, les sous-titres de la section 23), cibles de la table des matières. Sous-titre centré par `<div class="sous-titre">…</div>` (feuille de style `styles/livre.css`). Légendes `<div class="legende">` ajoutées sous les images. | |
| 19 | P2 : psyché, psychée → miroir ; *Indian crawling* ; « encore qu'il nous faille voir sous des formes musculaires parfaites » → « encore qu'il nous faille alors imaginer des formes musculaires parfaites » ; « Il n'y a pas de poumons » → « Il n'y a pas de muscles » ; « la pose désaxée du boxeur » → « la garde du boxeur » ; titre en `## `. P3 : 14 rubriques sur leur propre ligne (§ 3.4, +28 lignes). Ajout, à la demande de l'auteur, du renvoi *[Fig. 69, p. 233]* avant *Poids et haltères*. Légendes `<div class="legende">` ajoutées sous les images. | *dhandal*, *bhasky* |
| 20 | P2 : Sandow → « l'athlète d'origine prussienne Eugène Sandow, vedette des années 1890 » ; « Université de Yale » → « université de Yale » ; « Jnāna-Yoga » → « Jnāna-yoga » ; « qu'un seul mental » → « que le mental » ; mesures de l'expérience Anderson en chiffres (55 kilos, 3 kilos, 3,5 kilos) ; titre en `## `. P3 : Moi → MOI. | |
| 21 | P2 : « Shrī Rāmana Maharshi » → « Shrī Ramana Maharshi ». P3 : Moi → MOI. Attributions des citations (Bouddha ×2, Pestalozzi, A. Rukmini Devi, Shrī Ramana Maharshi) sans point final et alignées à droite, au format des signatures de 01 et 02 : `<div class="attribution">Bouddha</div>`. | Deux espaces de fin de ligne (sauts de ligne markdown) |
| 22 | P2 : « Ardha-Matsyendrāsana » → « Ardha-matsyendrāsana » ; « āsanas accompagnées » → « accompagnés » ; Sukha-pūrvaka, Uddīyāna, Pashchimottānāsana, Pādahastāsana, Viparīta-karanī ; « N° » → « n° » ; sous-titres « ### Première semaine »… (au lieu de « Première Semaine ») ; souffle « HA » ; « 10 - 20 secondes » → « 10 à 20 secondes » ; « secondes » ajouté en 21ᵉ semaine ; « min. » → « min » ; « Vakrāsana, premier stade ». P3 : Moi → MOI ; semaine 1 : « rétention du souffle, 10 à 20 secondes » → « rétention du souffle — 10 à 20 secondes ». Tableaux d'exercices : signe de répétition « » » remplacé par l'unité qu'il répète (145 « fois », 21 « minutes » pour le *shavāsana*, qui suit la méditation en minutes) ; « min » écrit « minutes » ; renvois de page « (p. 135) » remplacés par un lien vers la rubrique *Exécution* de l'exercice (« Vakrāsana, deuxième stade » → *Seconde variante*) (`[Kumbhaka…](17-XIII-pranayama.txt#kumbhaka)`), deux liens pour « Nauli ou trikonāsana » et variantes ; « Méditation » renvoie au *padmāsana* (p. 154 de l'original). | Répétitions manquantes en 17ᵉ semaine ; « Kapālabhāti 3 » (2ᵉ semaine) ; pages de renvoi incohérentes ; signes « idem » (« 3 » ») |
| 23 | Appendice « Exercices pour élèves avancés » (figures 57 à 65), sorti du § 25 du chapitre XIV (18) ; titre en `# `, exercices en `### `. Shavāsana renuméroté 25 dans le 18 et la table des matières (00). | |
| 24 | (ancien 23) Fichier créé en séparant la liste des illustrations de la table des matières (00). Figures 52 à 56 retirées (images et légendes), car elles prêtaient à confusion ; figures 57 à 65 (« Exercices pour élèves avancés ») éclatées en une ligne par figure, avec le nom de l'exercice. Noms identifiés d'après les photos, l'original ne les donne pas ; 59 (Bhujapīdāsana) incertaine, 62 d'abord en légende descriptive, puis nommée Bakāsana (choix de l'auteur). Colonne « Page » remplacée par « Référence » : fichier (et section, pour le chapitre XIV) où la figure est appelée, « — » si aucun renvoi. Chaque numéro de figure est un lien vers l'image dans le texte (`[9](18-XIV-asanas.txt#figure-9)`). Colonne « Référence » supprimée (la liste n'a plus que « Figure » et « Légende »). | « # Liste des illustrations » |
| Tous | P3 : ponctuation sortie des italiques (94 cas, § 1). | |

---

## 7. Points de fond laissés tels quels

Ils ont été signalés à l'auteur, qui a choisi de ne pas les corriger. Aucun point ne reste ouvert.

- **05** : l'étoile à six pointes « dans toutes les religions ».
- **06** : les « 6 000 ans » de connaissance des microbes ; le café noir administré au malade.
- **07** : les volumes d'air « jusqu'à deux fois et demie [… dix, vingt fois] la capacité des poumons ».
- **09** : la tuberculose définie comme un manque de vitalité ; la masturbation « dangereuse » menant à la tuberculose ; l'oxydation de la nourriture « avant » la digestion ; « ni asthmatiques ni sclérotiques ».
- **10** : la thyroïde qui règle le poids ; la natation qui fait maigrir ou grossir selon les cas.
- **11** : le froid et le chaud qui « préparent » au cancer ; l'ail meilleur préventif du cancer ; la grippe réservée à ceux qui mangent trop ; la citation attribuée à Épicure.
- **12** : le courant électrique dans la colonne vertébrale ; la « catalepsie ».
- **14** : le cyanure qui traverse « intact » le tube digestif ; le lièvre et la girafe (vision lamarckienne) ; les bacilles qui « triomphent » des pieds froids.
- **15** : la guérison des varices par les āsanas ; les 84 000 postures montrées par le dieu Shiva.
- **17** : la guérison de cardiopathies « incurables », de l'asthme, des maladies chroniques ; la thyroïde guérie par la respiration ; les pieds plats à l'origine de l'hypertension.
- **18** : la terre qui émet des courants négatifs ; le *sarvāngāsana* qui guérit varices et diabète ; la thyroïde « organe du sens du temps » ; les facultés occultes ; les conseils sur le soleil ; les plages d'« Europe centrale » ; « l'apanage de nos futurs enfants ».
- **19** : la conscience qui transforme la structure osseuse ; le « cœur d'athlète ».
- **20** : les expériences d'Anderson ; Sandow et Anderson « premiers » à appliquer le système indien.
- **21** : la position cosmique de la terre avant minuit ; les rayonnements terrestres absorbés par les pieds ; le lavage du nez au bicarbonate ; le brossage à la branche de chêne.

---

## 8. Outils, méthode et avancement

### 8.1 Script

`python tools/normalize.py chapters/FICHIER.txt [--final-newline]`

Le script fait les opérations suivantes :
- il applique les espaces du § 2.2 et convertit les apostrophes droites ;
- il écrit en UTF-8 avec des fins de ligne CRLF ;
- il restitue les lignes blanches de la version git HEAD et signale tout écart du nombre de lignes.

Ne passer `--final-newline` que si le fichier se termine déjà par un saut de ligne (vérifier avec `tail -c2 FICHIER | od -c`). lexique.md, lui, garde des fins de ligne LF.

### 8.2 Méthode

- Corriger directement dans `chapters/`, puis passer le script.
- Contrôler chaque fichier :
  - `git diff --word-diff=plain FICHIER` : aucune suppression involontaire ;
  - nombre de lignes inchangé, sauf exceptions attendues (17 et 18 : rubriques ; 18 : +2 ; 19 : +28 ; 00 : +2). Comparer à l'état courant, pas à l'original.
- Livrer à l'auteur :
  - un journal des changements non triviaux (tableau Ancien / Nouveau / Raison) et un résumé chiffré par catégorie et par fichier ;
  - les questions numérotées pour tout ce qui n'est pas sûr.
- Attendre le « ok » de l'auteur avant de modifier. Reporter ses décisions dans ce fichier (§ 1, § 3.3, § 6 ou § 7).
- Ne jamais commiter : l'auteur commite lui-même.

### 8.3 Avancement

- **Passe 2** (correction fichier par fichier, lots 1 à 8 : 01–03, 04–06, 07–09, 10–12, 13–15, 16–18, 19–21, 22 et 00, dans la numérotation actuelle) : terminée. Le fichier 23 a été créé ensuite à partir de la table des matières (00), puis la table des matières est passée en tête (00) et les autres fichiers ont été décalés d'un rang.
- **Passe 3** (vérification transversale : variantes du lexique, typographie, structure markdown, nombres, concordance avec la table des matières, majuscules, genres) : terminée.
- **Placement des images** : terminé. Les 69 images de `images/figures` sont insérées une fois chacune, à l'emplacement des anciens renvois *[Fig. …]* (12, 15, 17, 18, 19) ; chemin de l'image du chapitre IX corrigé.
- Étape suivante : aucune prévue.
