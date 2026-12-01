# Lexique et règles de correction — *Sport et Yoga*

Document de référence pour la correction du livre (fichiers `chapters/00_…` à `chapters/22_…`). Il remplace toute consigne antérieure.

**Ordre de priorité en cas de doute :** § 1 (décisions de l'auteur) > § 6 (corrections décidées par fichier) > § 2–4 (règles et conventions) > § 5 (lexique).

Numérotation des fichiers : 00 Préface · 01 Avant-propos · 02 Première partie · 03 I · 04 II · 05 III · 06 IV · 07 V · 08 VI · 09 VII · 10 VIII · 11 IX · 12 Deuxième partie · 13 X · 14 XI · 15 XII · 16 XIII · 17 XIV · 18 XV · 19 XVI · 20 XVII · 21 XVIII · 22 Table des matières. Dans les tableaux, « 17×12 » signifie 12 occurrences dans le fichier 17.

---

## 1. Décisions de l'auteur (prioritaires)

| Sujet | Décision |
|---|---|
| Translittération du sanskrit | *sh*, *ch*, voyelles longues ā ī ū conservées, sans points souscrits (détail au § 4). |
| Hatha-yoga | **Hatha-yoga** avec majuscule, partout (« le Hatha-yoga », « du Hatha-yoga »). De même **Rāja-yoga**, **Jnāna-yoga**, **Karma-yoga**. Mais **hatha-yogin** et **hatha-yoguique** en minuscules. |
| MOI / SUR-MOI | Partout, en capitales : **MOI**, **SUR-MOI** (décision de la passe 3 ; remplace « Moi », « Sur-Moi » dans tout le corpus). |
| Kundalinī | Majuscule pour la déesse personnifiée (**Kundalinī**), minuscule pour l'énergie (**la kundalinī**). |
| Kuvalayānanda | **Shrīmat Kuvalayānanda**. |
| Lonavala | **Lonavala** (au lieu de Lonavla). |
| « hindou », « Esquimau » | Gardés tels quels, au sens de l'auteur. |
| Orthographe | **Rectifications de 1990** (détail au § 2.1). |
| Espaces | **Espace fine insécable** là où la règle la demande (détail au § 2.2). |
| Titres | Pas de point final. Majuscule au premier mot seulement. |
| Imparfait du subjonctif | **À garder** (*pût*, *dégringolât*, *eût profité*). |
| Rubriques techniques (16, 17) | *Effet thérapeutique* et les rubriques analogues vont sur leur propre ligne, sans deux-points (§ 3.4). |
| Préface (00) | « si l'on ne dépasse pas le minimum de secondes prescrit » : laissé tel quel. |
| Avant-propos (01) | « Soyez conscient » reste au singulier. |
| Vocabulaire d'époque (07) | « médium » (personne hypnotisée) est gardé. |
| Consignes techniques (08) | Les formulations des consignes de la respiration complète restent celles de l'auteur (« nous respirons ; en ce faisant », « encore au moins autant qu'on ne l'avait fait »). |
| « la race » (06) | « régénérer toute la race » est gardé (voix de l'auteur). |
| Niveaux de titres | Titres de chapitre en `## ` (« ## IX. … ») ; titres de partie en `# ` (« # PREMIÈRE PARTIE »). Dans les chapitres, les sous-titres descendent d'un niveau : `## ` → `### `, `### ` → `#### ` (appliqué en 15–17 ; à appliquer aux chapitres 18 à 21). |
| Nombres dans les mesures | Les mesures d'expérience ou chiffrées (poids, forces) s'écrivent en chiffres (19 : « 55 kilos », « 3,5 kilos ») ; les poids racontés dans un récit ou un dialogue (09) restent en lettres. Vérifié en passe 3 : volumes pulmonaires du 06 passés en chiffres (0,5 litre, 1,5 litre, 3,5 litres, 5 litres) ; pourcentages en lettres (05, 06, 08) gardés. |
| Ponctuation et italiques | La ponctuation qui suit un terme ou un segment en italique commencé en cours de phrase reste en romain, hors de l'italique (*sarvāngāsana*, ; *une fin en soi*.). Elle reste dans l'italique quand l'italique couvre toute la phrase (poèmes, maximes, phrases soulignées entières). (Passe 3.) |
| Rubriques du 18 | Les intitulés d'exercices du 18 (*Escrime*, *Boxe*, *Lancement du javelot*…) suivent le modèle du § 3.4 : sur leur propre ligne, sans deux-points, suivis d'une ligne vide puis du texte. (Passe 3.) |
| « races primitives » (10) | → « peuples primitifs ». |
| « canaque » (09) | → « surfeur » (« un surfeur de la plage de Waikiki »). |

---

## 2. Orthographe et typographie

### 2.1 Orthographe rectifiée (1990)

**Appliquée :**
- accent grave au futur et au conditionnel des verbes du type *céder* (*révèlera*, *cèderait*), et dans *évènement*, *règlementaire* ;
- soudure des composés en *auto-*, *contre-*, *entre-*, *extra-*, *intra-*, *sur-* (*autoéducation*, *autosuggestion*, *entretemps*), sauf rencontre de deux voyelles qui gênerait la lecture (*intra-abdominal* garde son trait d'union) ;
- pluriels réguliers des noms composés (*des après-midis*) ;
- verbes en *-eler* et *-eter* conjugués comme *peler* et *acheter* (*il ruissèle*), sauf *appeler*, *jeter* et leurs composés ;
- tréma déplacé (*aigüe*, *ambigüe*) ;
- numéraux composés reliés par des traits d'union (*vingt-et-un*, *trente-et-une*, *trois-cents*).

**Non appliquée :** la suppression de l'accent circonflexe sur *i* et *u* (*maîtrise*, *connaître*, *paraître* restent). Ne l'appliquer que sur demande explicite.

### 2.2 Espaces

| Contexte | Caractère |
|---|---|
| Avant ; ! ? | espace fine insécable U+202F |
| Avant : | espace insécable U+00A0 |
| À l'intérieur des guillemets « » | espace insécable U+00A0 |
| Séparateur de milliers (84 000) | espace fine insécable U+202F |
| Entre un nombre et son unité (10 centimètres, 38 degrés, 5 min), après n° | espace insécable U+00A0 |

Le script `tools/normalize.py` applique ces règles automatiquement (voir § 8).

### 2.3 Autres règles typographiques

- **Apostrophe** typographique ’ partout. Le fichier 08 et une occurrence du 14 ont encore des apostrophes droites ; le script les convertit.
- **Guillemets** français « », avec des guillemets anglais “ ” seulement à l'intérieur d'une citation.
- **Tiret d'incise** : tiret long « — », jamais « – » ni « - ».
- **Points de suspension** : caractère « … ». On écrit « etc. » et jamais « etc… ».
- **Titres** (tous niveaux) : pas de point final. Majuscule au premier mot seulement (« L'histoire véridique d'un enfant souffreteux », « Le pouvoir constructeur de la conscience », « Première semaine »). Les titres entièrement en capitales dans l'original (« # PREMIÈRE PARTIE », « ## PRÉFACE ») restent en capitales.
- **Nombres** :
  - en lettres pour les âges, les durées et les petites quantités dans le récit (« à quinze ans », « quatre-vingts ou quatre-vingt-dix ans », « trente-deux secondes ») ;
  - en chiffres pour les mesures, les dates, les grandes quantités et les tableaux (« 10 centimètres », « 38 degrés », « 1879 », « 6 000 ans », « 84 000 postures ») ;
  - dans les consignes techniques, on garde l'écriture de l'auteur si elle est cohérente dans l'exercice.
- **Numéro** : « n° 1 » (et non « N° 1 »).
- **Renvois** :
  - « cf. » devient « voir » ;
  - renvois de figure isolés au format *[Fig. 9, 10, p. 147]* ; dans une phrase, « la figure 16 » en toutes lettres.
- **Majuscules** :
  - Occident, Orient ; les Occidentaux, l'Occidental, les Orientaux (noms) ; occidental, oriental (adjectifs) ;
  - « le dieu Shiva » (dieu en minuscule devant un nom de divinité) ; Dieu (absolu) ;
  - université, laboratoire, institut en minuscule sauf en tête de nom officiel ;
  - Vie, Être, Conscience gardent leur majuscule quand ils désignent le principe, de façon cohérente dans un même passage.
- **Titres d'ouvrages** en italique, sans guillemets (*L'esprit est tout*, *Hatha-yoga-pradīpikā*).
- **Mots et locutions latins** en italique (*Medicus curat, natura sanat*, *unio mystica*, *Mens sana in corpore sano*, *rectus abdominis*, *quadratus lumborum*).

### 2.4 Mots français à harmoniser

| Correct | À corriger (fichiers) |
|---|---|
| côlon | colon (17) |
| goitre | goître (17) |
| au-delà, par-delà | au delà (17), par delà (01, fait) |
| par-dessus | par dessus (17×3) |
| entretemps | entre-temps |
| miroir | psyché, psychée (18) |
| débutants | commençants (16, 17) |
| fakir | faquir (03, fait) |
| en Inde | dans l'Inde, aux Indes (sauf avec un adjectif : « dans l'Inde ensoleillée », « l'Inde ancienne ») |

---

## 3. Règles de correction (style et fond)

### 3.1 Principes

1. **Ne jamais changer le sens**, ni les consignes techniques (durées, nombres de respirations ou de répétitions, côtés droit et gauche, précautions et contre-indications), sans le signaler explicitement dans les questions.
2. **Structure markdown intacte** : niveaux de titres, listes, tableaux, liens, images (y compris le texte alternatif), balises HTML (`<div style=…>`), lignes vides, nombre de lignes du fichier. Seule exception autorisée : la mise en ligne propre des rubriques techniques (§ 3.4).
3. **Citations et textes traditionnels** (Bible, Ramacharaka, Gates, Völgyesi, ayurvéda, Paracelse, Vivekānanda, Bouddha, Rukmini Devi, Ramana Maharshi, proverbes, poèmes de l'auteur) : on ne touche pas au fond. On corrige seulement la typographie, l'orthographe et la graphie des noms selon le lexique.
4. **Aucun ajout ni aucune suppression de substance** (pas de nouveau paragraphe, pas de traduction ajoutée) sans accord.
5. **Nom sanskrit douteux** : ne pas l'inventer, le signaler dans les questions.

### 3.2 Ce qu'on corrige

- **Orthographe, grammaire, conjugaison, accords**, en orthographe de 1990 (§ 2.1).
- **Syntaxe et style** : phrases peu claires, lourdes, ambiguës, redondantes. Le moins d'intervention possible. On garde la voix de l'auteur (vouvoiement du lecteur, tutoiement des poèmes et des dialogues avec le maître, ellipses expressives comme « Nombreux ceux qui… »), sans lisser.
- **Ponctuation** : virgules pour la lisibilité (après un complément circonstanciel en tête de phrase, autour des incises) ; points-virgules entre propositions juxtaposées.
- **Vocabulaire daté** remplacé par un équivalent actuel, sauf choix stylistique manifeste ou citation. Exemples déjà traités : *dérangement* → *trouble* ; *je puis* → *je peux* ; *commencer de* → *commencer à* ; *atteindre à* → *atteindre* ; *il s'en faut de beaucoup que… ne* → *être loin de*.
- **Anglicismes** et **impropriétés**. Exemples déjà traités : *radiation* → *rayonnement* ; *convolutions* → *circonvolutions* ; *vortex* → *tourbillon* ; *positif* (au sens de net) → *net* ; *nous frappe comme* → *nous paraît* ; *pour les fins de* → *à* ; *venir à l'existence* → *naître* ; *suppression* (au sens psychologique) → *refoulement* ; *pathogénique* → *pathogène* ; *réjuvénation* → *rajeunissement* ; *s'irradier* → *rayonner* ; *émaner quelque chose* → *quelque chose émane de nous*.
- **Répétitions proches** : un synonyme naturel, sans recherche.
- **Incohérences factuelles évidentes** (une seule thyroïde, deux courants et non « les autres », renvoi à un chapitre inexistant) : corrigées et signalées dans le journal. Si c'est une question de fond, on signale seulement.

### 3.3 Format de travail par lot

- Lots de **3 fichiers** dans l'ordre de numérotation. Attendre le « ok » de l'auteur entre deux lots.
- Corriger **directement dans les fichiers** de `chapters/`, puis passer `tools/normalize.py`. Livrer le fichier complet, jamais d'extrait.
- Pour chaque fichier :
  1. un **journal** des changements non triviaux : tableau Ancien / Nouveau / Raison, et un résumé chiffré par catégorie pour les virgules et la typographie ;
  2. des **questions à l'auteur** pour tout ce qui n'est pas sûr.
- Pas de commit : l'auteur commite lui-même.

### 3.4 Rubriques techniques (16, 17)

L'original écrit la rubrique en tête de paragraphe, suivie d'un deux-points :

```
*Effet thérapeutique :* Magnifique détente pour le cœur. Réduit…
```

La forme corrigée met la rubrique sur sa propre ligne, sans deux-points, suivie d'une ligne vide puis du texte :

```
*Effet thérapeutique*

Magnifique détente pour le cœur. Réduit…
```

Même traitement pour *Exécution*, *Effet psychique*, *Description* et *Variante*. Les autres paragraphes ne bougent pas. Ici seulement, le nombre de lignes du fichier augmente ; le script affichera donc un avertissement, qui est attendu.

Même modèle, depuis la passe 3, pour les intitulés d'exercices du chapitre XV (fichier 18 : *Lancement du javelot*, *Escrime*, *Poids et haltères*, *Refente des bûches*, *Course*, *Boxe*, *Natation*, *Fauchage*, *Se hisser à la force des bras*, *Marche à quatre pattes*, *Puiser de l'eau*, *Tirer sur une corde*, *Grimper à la corde*, *Lutte*) : 14 rubriques, 28 lignes de plus.

---

## 4. Conventions pour le sanskrit

| Point | Règle |
|---|---|
| Translittération | ś/ṣ → *sh* ; c → *ch* ; ṛ → *ri* ; ñ, ṅ, ṇ, ṃ → *n* ou *m* ; ṭ, ḍ → *t*, *d* ; ā ī ū conservés. Ex. : ākāśa → *ākāsha* ; dṛṣṭi → *drishti* ; ājñā → *ājnā* ; siṃha → *simha*. |
| Italique | Noms de techniques et termes sanskrits rares dans le texte courant (*sarvāngāsana*, *kumbhaka*, *nādī*, *yama*). |
| Romain | Termes génériques ou entrés en français : yoga, yogin, āsana, prānāyāma, prāna, chakra, gourou, ashram, fakir, brahmane, karma, rishi, Hatha-yoga. Romain aussi dans les titres, les tableaux, la table des matières et les légendes. |
| Majuscules | Minuscule dans le texte courant (« le *padmāsana* »). Majuscule initiale en début de titre, de cellule de tableau ou de ligne de table des matières. Second élément d'un composé toujours en minuscule (*Ardha-matsyendrāsana*). Majuscule aux noms propres : divinités, chakras, personnes, lieux. |
| Pluriel | -s à la française : āsanas, chakras, yogins, mudrās, prānāyāmas. |
| Genre | Masculin : āsana, prānāyāma, bandha, chakra, kumbhaka, kapālabhāti, yoga-mudrā, simha-mudrā, uddīyāna. Féminin : nauli, bhastrikā, viparīta-karanī, nādī, kundalinī, *Hatha-yoga-pradīpikā*. |
| Sanskrit + traduction | Titres et table des matières : `Padmāsana (pose du lotus)`, avec la traduction en minuscules. Dans le texte courant, le sanskrit seul, comme l'auteur, sans ajouter de traduction là où il n'y en a pas. |

---

## 5. Lexique

Colonne « Variantes » : formes à rechercher et à remplacer (fichiers concernés).

### 5.1 Voies du yoga

| Canonique | Variantes à corriger | Remarque |
|---|---|---|
| yoga, pl. yogas | Yoga (hors début de phrase) 03, 04, 05, 08, 09, 20 | « le yoga du corps ». Exception gardée (passe 3) : 04, « Le nom générique de tous ces systèmes est : Yoga. » |
| Hatha-yoga | Hatha-Yoga, Hatha yoga, Hatha Yoga, hatha-yoga | Dans un titre entièrement en capitales : HATHA-YOGA. |
| hatha-yogin, pl. hatha-yogins | Hatha-Yogin, Hatha-yogin | |
| hatha-yoguique | Hatha yoguique(s) 11 | |
| Rāja-yoga | Raja-Yoga, Rāja yoga, Rāja-Yoga | |
| Jnāna-yoga | Jnana-Yoga, Jnāna-Yoga | |
| Karma-yoga | Karma-Yoga | |
| yogin, pl. yogins | Yogin (hors début de phrase) | Jamais « yogi ». |
| yoguique | — | Jamais « yogique ». |

### 5.2 Āsanas

| Canonique | Traduction (titres, table des matières) | Variantes à corriger |
|---|---|---|
| āsana (masc.) | — | asana(s) 00, 03 ; « des āsanas accompagnées » 21 |
| padmāsana | pose du lotus | |
| siddhāsana | pose de méditation | |
| supta-vajrāsana | — | |
| ardha-matsyendrāsana | — | Ardha-Matsyendrāsana 21×7 |
| vakrāsana, pl. vakrāsanas | posture tordue | |
| matsyāsana | pose du poisson | |
| pashchimottānāsana | — | Pashchimatāna, pashchimatāna, pashchimatāsana (14, 17, 20, 21, 22) |
| pādahastāsana | pose de la cigogne | padahastāsana, Padahastāsana |
| trikonāsana | pose triangulaire | |
| bhujangāsana ; *bhujanga* | pose du cobra | |
| ardha-bhujangāsana | — | |
| shalabhāsana ; *shalabha* | pose de la sauterelle | |
| ardha-shalabhāsana | — | |
| dhanurāsana ; *dhanus* | pose de l'arc | |
| mayūrāsana ; *mayūra* | pose du paon | |
| sarvāngāsana ; *anga*, *sarva* | pose du corps tout entier | sarvangāsana 14×6, 15 |
| viparīta-karanī (fém.) ; *viparīta*, *karanī* | — | viparītā-karanī, Viparītā-karanī, *Viparītā* ; « pour le viparītā-karanī » 17 (→ la) |
| shīrshāsana ; *shīrsha* | — | shirshāsana 14, 15 ; « *shīrsh* » 17 |
| halāsana ; *hala* | pose de la charrue | |
| simhāsana | pose du lion | |
| shavāsana ; *shava* | pose du cadavre | |
| *prānāyāma-āsana* | — | autre nom du shalabhāsana (14) |

### 5.3 Prānāyāma et respiration

| Canonique | Variantes à corriger | Remarque |
|---|---|---|
| prānāyāma (masc.), pl. prānāyāmas | pranayama 00, 03 | |
| *kumbhaka* | | rétention du souffle |
| *pūraka*, *rechaka* | | inspiration, expiration |
| *ujjāyī* | | « Ujjāyī « SSS » » (21) gardé |
| *kapālabhāti* (masc.) | « La kapālabhāti » 16 | |
| *bhastrikā* (fém.) | | Dans le 08, « le *Bhastrika* » est remplacé par *sukha-pūrvaka* (§ 7.1). |
| *sukha-pūrvaka* | Sukha Purvak 16 ; Sukha Pūrvak 21×5, 22 | sous-titre : « le prānāyāma confortable » |
| souffle « HA » | « Ha » 21×6 | Le son est en capitales. Les lettres *ha* et *tha* (04) sont en italique minuscule. |
| prānique | | |

### 5.4 Mudrās, bandhas, kriyās, drishtis

| Canonique | Variantes à corriger | Remarque |
|---|---|---|
| *mudrā*, pl. *mudrās* | mudra, mudras | |
| *yoga-mudrā* (masc.) | yoga-mudra, Yoga-mudra | |
| *simha-mudrā* | simha-mudra 14 | |
| *bandha* (masc.) | | |
| *uddīyāna-bandha* ; *uddīyāna* (masc.) | uddiyāna, Uddiyāna, uddiyāna-bandha, Uddiyāna-bandha (14, 15, 17, 20, 21, 22) | |
| *jihvā-bandha* | | contraction de la langue |
| *nauli* (fém.) | « le *nauli* » 14 | |
| *dakshina-nauli*, *vāma-nauli* | | |
| *nauli-kriyā* | nauli-kriya 17 | |
| *bhrū-madhya-drishti* | | concentration entre les sourcils |
| *nāsāgra-drishti* | | concentration sur le bout du nez |

### 5.5 Corps subtil

| Canonique | Variantes à corriger | Remarque |
|---|---|---|
| prāna (masc.) | | |
| *ākāsha* | ākāśa 07×2 | |
| Kundalinī (déesse) / la kundalinī (énergie) | | Décision du § 1. |
| chakra, pl. chakras | | |
| *padma*, pl. *padmas* | | lotus |
| *nādī* (fém.) ; *idā-nādī*, *pingalā-nādī*, *sushumnā-nādī* | nādi, idā-nādi, pingalā-nādi (11) | En italique, sans guillemets. |
| Mūlādhāra | MULADHARA ; Muladara (texte alternatif de l'image, 11) | Graphie en gras capitales : voir § 7. |
| Svādhishthāna | SVADHISHTHANA ; Svadischtana (image) | |
| Manipūra | MANIPURA ; Manipura (image) | |
| Anāhata | ANAHATA ; Anahata (image) | |
| Vishuddha | VISHUDDHA ; Vischuda (image) | |
| Ājnā | AJNA ; Adschna (image) | |
| Sahasrāra | SAHASRARA, Sahasrara | |
| *samādhi* | | |

### 5.6 Autres termes

| Canonique | Variantes à corriger | Remarque |
|---|---|---|
| gourou | Gourou 05 | romain, minuscule |
| ashram, pl. ashrams | | romain |
| *chela* | « Chela » 11 | italique, sans guillemets |
| rishi, pl. rishis | | romain |
| *maharshi* (nom commun) ; Maharshi (titre) | | |
| *yama*, *niyama* | | |
| *jīvan-mukta* | « Jivan-mukti » 05 | |
| l'ayurvéda | Ayurvéda 05 | « connue sous le nom d'Ayurvéda » (05) gardé tel quel (passe 3). |
| brahmane, fakir, hindou, hindouisme, sanskrit | faquirs 03 | |
| maharaja | Maharaja 06 | Le 06 garde « Sir Natwarsinhji Sahib Bahadur, Maharaja Rana de Porbandar » (passe 3). |
| Shrī, Bhagavān | | |
| *dhandal*, *bhasky* | | Inchangés : non identifiés avec certitude. |
| *Indian crawling* | « Indian crawling » 18 | italique, sans guillemets |

### 5.7 Divinités et concepts

| Canonique | Variantes à corriger |
|---|---|
| Shiva (« le dieu Shiva ») | |
| Vishnou (« le dieu Vishnou ») | « le Dieu Vishnou » 11 |
| Bouddha, Allah, Dieu, Jésus-Christ, Salomon, Adam, Éden, Paradis, le Seigneur | |
| Homme-Dieu | |
| MOI | Moi (décision de la passe 3, § 1) |
| SUR-MOI | Sur-Moi, Sur-moi (décision de la passe 3, § 1) |

### 5.8 Textes et ouvrages

| Canonique | Variantes à corriger |
|---|---|
| la *Hatha-yoga-pradīpikā* | « le Hatha-yogin Pradipika » 09 ; la graphie actuelle du 09, *Hatha Yoga Pradīpikā*, est gardée (passe 3) |
| la Bible ; l'Évangile selon saint Jean | |
| *L'esprit est tout* (Völgyesi) | |

### 5.9 Personnes

| Canonique | Variantes à corriger / remarque |
|---|---|
| Selvarajan Yesudian, Jean Herbert, Mohan Singh | |
| Elisabeth Haich | Elizabeth (01, fait) |
| Ramacharaka, Gates, Horace Fletcher, Lorand, Sajous, Pel, Völgyesi, Robert Heilig | |
| Hans Hoff | Hans Holff (05, fait) |
| Paracelse, Épicure, Archimède, Pestalozzi, Bircher-Benner | |
| Kahanamoku | « le prince hawaïen » → « le champion hawaïen » (09) |
| John Kennedy | « John E. Kennedy » (09) |
| Madame Potter | en toutes lettres |
| W. G. Anderson ; Eugène Sandow | Voir § 6 (19). |
| Vivekānanda ; A. Rukmini Devi | |
| Shrī Ramana Maharshi | Rāmana 20 |
| Shrīmat Kuvalayānanda | Shrīmāth, Shrīmad (17) |
| Matsyendra (« le yogin Bhagavān Matsyendra ») | |
| Sir Natwarsinhji, maharaja Rana Sahib de Porbandar | Voir § 6 (06). |

### 5.10 Lieux et institutions

| Canonique | Variantes à corriger / remarque |
|---|---|
| en Inde | dans l'Inde, aux Indes (voir § 2.4) |
| Lonavala | Lonavla (05, 06, 08, 17×3) |
| Laboratoire scientifique de recherches yoguiques de Lonavala | Libellé unifié dans tous les fichiers, sans capitales internes (§ 7.4) : 05, 08, 17×2. Le 06 garde sa formulation : « dans la ville de Lonavala (Poona) l'institut Kaivalyadhama, un laboratoire de recherche scientifique sur le yoga » (passe 3). |
| Madras, Calcutta, Poona, Porbandar, Chittoor | inchangés (noms d'époque) |
| l'université de Yale | Université de Yale (19) |
| Australie, Tibet, États-Unis, Newark, Waikiki, Hawaï, Esquimau | inchangés |

---

## 6. Corrections décidées, par fichier

État : ✅ fait · ⏳ à faire.

| Fichier | Correction | État |
|---|---|---|
| 00–22 | Lots 1 à 8 corrigés (passe 2 terminée). | ✅ |
| 06 | Mécène : une seule personne. Texte retenu (passe 3) : « grâce à l'aide financière de Sir Natwarsinhji Sahib Bahadur, Maharaja Rana de Porbandar ». | ✅ |
| 06 | Lonavla → Lonavala ; laboratoire : formulation actuelle gardée (§ 5.10). | ✅ |
| 06 | Guillemet fermant orphelin (fin du paragraphe « *L'homme civilisé ne sait pas respirer !* ») supprimé. | ✅ |
| 06 | « jusqu'à deux fois et demie [… dix, vingt fois] la capacité des poumons » : laissé tel quel. | — |
| 07 | *ākāśa* → *ākāsha*. | ✅ |
| 07 | Titre : ajout de la marque `## ` manquante (« ## V. Qu'est-ce que le « prāna » ? »). | ✅ |
| 08 | Apostrophes droites (328) ; « le *Bhastrika* » → « le *sukha-pūrvaka* » (confirmé, § 7.1). « aflachi » → « affaibli ». | ✅ |
| 09 | « le Hatha-yogin Pradipika » → « la *Hatha-yoga-pradīpikā* » ; « John E. Kennedy » → « John Kennedy » ; « le prince hawaïen Kahanamoku » → « le champion hawaïen Kahanamoku ». | ✅ |
| 09 | « Dans l'après-midi, peu après le coucher du soleil » → « En fin de journée, peu après le coucher du soleil ». Règle de natation clarifiée : « nous ne devrions jamais nager plus d'une demi-heure à la fois et, les jours où nous nageons, nous devrions supprimer les exercices de respiration que nous faisons chez nous ». Titre en `## `. | ✅ |
| 09 | Laissés tels quels : « quelques semaines » / « plusieurs mois » à Madras (John Kennedy). | — |
| 10 | « races primitives » → « peuples primitifs » ; citrons « amers » → « acides » ; titre en `## `. Laissés tels quels : « régime varié » puis « régime mixte » ; « fruits à noyau ». | ✅ |
| 11 | « Dans le premier chapitre » → « Dans le chapitre II » ; noms des chakras et texte alternatif de l'image (§ 5.5) ; Kundalinī / kundalinī selon le sens ; *nādī* ; « le Dieu Vishnou » → « le dieu Vishnou » ; « Rāja yoga » → « Rāja-yoga » ; « Hatha yoguiques » → « hatha-yoguiques » ; *chela*. On garde « Sahasrāra : c'est Vishnou ». | ✅ |
| 11 | Kundalinī en majuscule pour la déesse et sa « montée » personnifiée ; kundalinī en minuscule pour l'énergie (« l'énergie que nous appelons kundalinī », « libère la kundalinī », « le siège de la kundalinī »). Titre en `## `. | ✅ |
| 12 | Titre en capitales gardé : « ## HATHA-YOGA PRATIQUE ». Aucun changement. | ✅ |
| 13 | Titre → « X. Le pouvoir constructeur de la conscience » ; *viparīta-karanī* ; côlon. Titre en `## `. « gel » → « gelures ». | ✅ |
| 14 | Macrons (sarvāngāsana, shīrshāsana, uddīyāna, pādahastāsana, pashchimottānāsana) ; « le nauli » → « la nauli » ; *simha-mudrā* ; une apostrophe droite. | ✅ |
| 14 | Titre en `## `. « la pituite » → « l'hypophyse ». *uddīyāna*, *nauli* et *jihvā-bandha* ne sont pas appelés āsanas : « dans les exercices *uddīyāna* et *nauli* », « parmi les exercices les plus difficiles », « Les exercices suivants conviennent… » (thyroïde). « acide carbonique » → « gaz carbonique ». | ✅ |
| 15 | Macrons (sarvāngāsana, shīrshāsana, uddīyāna-bandha, viparīta-karanī). | ✅ |
| 16 | Rubriques techniques (§ 3.4) ; « Sukha Purvak » → « Sukha-pūrvaka » ; kapālabhāti au masculin ; « commençants » → « débutants » ; « etc… » → « etc. » ; *réjuvénation* et *réjuvénateur* → *rajeunissement*, *rajeunissant*. | ✅ |
| 17 | Rubriques techniques (§ 3.4). | ✅ |
| 17 | Effet thérapeutique de l'ardha-matsyendrāsana : dans la liste des flexions arrière, « le *matsyendrāsana* » → « le *matsyāsana* ». | ✅ |
| 17 | Shīrshāsana : la fin du passage appelle le *sarvāngāsana* « roi des āsanas ». Dans la tradition, le roi est le *shīrshāsana* et le sarvāngāsana la reine. **Correction décidée, forme à confirmer** (§ 7). | ✅ |
| 17 | « Shrīmāth Kuvalayānanda » et « Shrīmad Kuvalayānanda » → « Shrīmat Kuvalayānanda ». | ✅ |
| 17 | « au chapitre I sur la colonne vertébrale » → « au chapitre II ». | ✅ |
| 17 | « (cf. *viparītā-karanī*.) » → « (voir *viparīta-karanī*.) » ; « pour le viparītā-karanī » → « pour la viparīta-karanī » ; colon → côlon ; goître → goitre ; au delà → au-delà ; par dessus → par-dessus ; « aux Indes » → « en Inde » ; occidentaux / orientaux → Occidentaux / Orientaux (noms) ; Lonavla → Lonavala. | ✅ |
| 17 | « muscles rectaux » / « muscle rectal » → « grands droits (de l'abdomen) » ; *rectus abdominis* gardé en latin. « enfants attardés » → « enfants en retard de développement ». Rubriques composées : « *Première variante — Exécution* ». *uddīyāna* et *nauli* appelés « exercices ». | ✅ |
| 17 | Ardha-matsyendrāsana : « avec la main gauche saisir la cheville gauche » → « passer le bras gauche derrière le dos et, avec la main gauche, saisir la cuisse droite ». Trikonāsana : flexion à gauche ajoutée (« fléchir de même le tronc vers la gauche en expirant »). Bhrū-madhya-drishti : description de la *nāsāgra-drishti* ajoutée (2 lignes de plus). | ✅ |
| 16 | « médium » (doigt) → « médius ». | ✅ |
| 17 | Renvois de figures décalés par rapport à la liste (22) : **ne pas corriger**, ils seront traités au placement des images. | — |
| 18 | psyché, psychée → miroir ; *Indian crawling* ; *dhandal* et *bhasky* inchangés. | ✅ |
| 19 | Sandow, « l'athlète allemand, la vedette de 1880 » : **à nuancer** (né en 1867, prussien, célèbre dans les années 1890). Formulation proposée : « l'athlète d'origine prussienne Eugène Sandow, vedette des années 1890 ». | ✅ |
| 19 | « Université de Yale » → « université de Yale » ; « Jnāna-Yoga » → « Jnāna-yoga ». | ✅ |
| 20 | « Shrī Rāmana Maharshi » → « Shrī Ramana Maharshi ». | ✅ |
| 18 | « encore qu'il nous faille voir sous des formes musculaires parfaites » → « encore qu'il nous faille alors imaginer des formes musculaires parfaites » ; « Il n'y a pas de poumons » → « Il n'y a pas de muscles » ; « la pose désaxée du boxeur » → « la garde du boxeur ». Titre en `## `. | ✅ |
| 19 | « qu'un seul mental » → « que le mental » ; mesures de l'expérience Anderson en chiffres (55 kilos, 3 kilos, 3,5 kilos). Titre en `## `. | ✅ |
| 21 | « Ardha-Matsyendrāsana » → « Ardha-matsyendrāsana » ; « āsanas accompagnées » → « accompagnés » ; Sukha-pūrvaka ; Uddīyāna ; Pashchimottānāsana ; Pādahastāsana ; Viparīta-karanī ; « N° » → « n° » ; « Première Semaine » → « Première semaine » (et suivants) ; souffle « HA ». | ✅ |
| 21 | Ne pas corriger : le nombre de répétitions manquant en 17e semaine, le « Kapālabhāti 3 » de la 2e semaine et les pages de renvoi incohérentes. | — |
| 22 | Aligner la table des matières sur les titres corrigés (majuscule au premier mot, pas de point final) ; format `Padmāsana (pose du lotus)` ; graphies du lexique ; légendes « a. ? » des figures 53 et 55 laissées telles quelles. | ✅ |
| 21 | Sous-titres « ### Première semaine » … ; « 10 - 20 secondes » → « 10 à 20 secondes » ; « secondes » ajouté en 21ᵉ semaine ; « min. » → « min » ; « Vakrāsana, premier stade ». | ✅ |
| 00–22 | **Passe 3** : « Moi » → « MOI » (58) et « Sur-Moi » → « SUR-MOI » (4) dans 04, 05, 07, 08, 10, 11, 13, 17, 19, 20, 21 ; ponctuation sortie des italiques (94 cas, § 1) ; 11 : double espace ; 21 : « rétention du souffle, 10 à 20 secondes » → « rétention du souffle — 10 à 20 secondes » (semaine 1, comme les autres semaines). | ✅ |
| 15, 16, 17 | Passe 3 : sous-titres en bas de casse : « ### Le secret de la longévité », « ### Exercices respiratoires », « ### 1. Respiration yoguique complète », « ### Postures du corps » (comme la table des matières). | ✅ |
| 06 | Passe 3 : volumes pulmonaires en chiffres (« que 0,5 litre d'air », « encore 1,5 litre », « Un autre volume de 1,5 litre passe », « 3,5 litres », « encore 1,5 litre d'air résiduel », « environ 5 litres ») ; « notre Mère, la Nature » → « notre mère la Nature » (comme le 14). | ✅ |
| 18 | Passe 3 : 14 intitulés d'exercices sur leur propre ligne, sans deux-points (§ 3.4) ; 28 lignes de plus. | ✅ |
| 04, 05, 09, 16 | Passe 3, laissés tels quels sur décision de l'auteur : « est : Yoga. » (04) ; « Ayurvéda » (05) ; *Hatha Yoga Pradīpikā* (09) ; « effet réjuvénateur », « une réjuvénation de l'organisme » (16, 2 occurrences restantes) ; « irradier » transitif (04, 05). | — |
| 22 | « ## HATHA-YOGA PRATIQUE » en capitales (comme le 12) ; IV : « nous ne savons pas respirer » (aligné sur le chapitre) ; entrée 5 : « Sukha-pūrvaka (le prānāyāma confortable) » ; entrée 23 éclatée en trois lignes (Bhrū-madhya-drishti, Nāsāgra-drishti, Mouvements latéraux…), d'où 2 lignes de plus. | ✅ |

---

## 7. Points ouverts (à poser à l'auteur au moment du lot concerné si la decision n'est pas indiquee plus bas)

1. **08, bhastrikā** : la correction est décidée : remplacer le nom par *sukha-pūrvaka*, qui correspond à la description en respiration alternée. Confirmé par l'auteur (lot 3) et appliqué.
2. **17, « roi des āsanas »** : le passage appelle le *sarvāngāsana* « roi des āsanas » et le *shīrshāsana* « troisième āsana par ordre d'importance ». Corriger par : Voir, à ce sujet, les effets thérapeutiques du sarvāngāsana, similaires au shīrshāsana que les yogins appellent « roi des āsanas ».
3. **11, noms des chakras en gras capitales** : faut-il garder les capitales avec diacritiques (**MŪLĀDHĀRA**) ou passer en gras bas de casse (**Mūlādhāra**) ? Il faut garder l'existant.
4. **Laboratoire de Lonavala** : faut-il unifier le libellé dans tous les fichiers, ou seulement les majuscules ? Le libelle dans tous les fichiers. Appliqué dans 06 et 08 ; § 5.10 mis à jour.
5. **04, phrase obscure** non reformulée : « L'homme porte en soi les caractères de son être qui envoient du positif et en même temps reçoivent le négatif et lui résistent. » Ne rien changer, la phrase est claire dans le contexte.
6. **Points de fond signalés et laissés tels quels**, sauf avis contraire :
   - 04 : l'étoile à six pointes « dans toutes les religions » ;
   - 05 : les « 6 000 ans » de connaissance des microbes ;
   - 05 : le café noir administré au malade ;
   - 06 : les volumes d'air « jusqu'à deux fois et demie [… vingt fois] la capacité des poumons » ;
   - 08 : la tuberculose définie comme un manque de vitalité ; la masturbation « dangereuse » menant à la tuberculose ; l'oxydation de la nourriture « avant » la digestion ; « ni asthmatiques ni sclérotiques » ;
   - 17 : *karanī* traduit par « effet ». Corrige par : signifie « action », « pratique » ou « ce qui est fait ».
   - 09 : la thyroïde qui règle le poids ; la natation qui fait maigrir ou grossir selon les cas ;
   - 10 : le froid et le chaud qui « préparent » au cancer ; l'ail meilleur préventif du cancer ; la grippe réservée à ceux qui mangent trop ; la citation attribuée à Épicure ;
   - 11 : le courant électrique dans la colonne vertébrale ; la « catalepsie ».
   - 13 : le cyanure qui traverse « intact » le tube digestif ; le lièvre et la girafe (vision lamarckienne) ; les bacilles qui « triomphent » des pieds froids ;
   - 14 : la guérison des varices par les āsanas ; les 84 000 postures montrées par le dieu Shiva.
   - 16 : guérison de cardiopathies « incurables », de l'asthme, des maladies chroniques ; thyroïde guérie par la respiration ; pieds plats à l'origine de l'hypertension ;
   - 17 : la terre qui émet des courants négatifs ; le *sarvāngāsana* qui guérit varices et diabète ; la thyroïde « organe du sens du temps » ; les facultés occultes ; les conseils sur le soleil ; les plages d'« Europe centrale » ; « l'apanage de nos futurs enfants ».
   - 18 : la conscience qui transforme la structure osseuse ; le « cœur d'athlète » ;
   - 19 : les expériences d'Anderson ; Sandow et Anderson « premiers » à appliquer le système indien ;
   - 20 : la position cosmique de la terre avant minuit ; les rayonnements terrestres absorbés par les pieds ; le lavage du nez au bicarbonate ; le brossage à la branche de chêne.
7. **Sous-titres des chapitres 13 à 21** : décidé (lot 6) : descendre d'un niveau (`## ` → `### `, `### ` → `#### `). Voir § 1.
8. **Passe 3, décisions de l'auteur** :
   - 06 : mécène et laboratoire (« l'institut Kaivalyadhama ») laissés tels quels ; lexique mis à jour (§ 5.6, § 5.10, § 6) ;
   - 04 : « est : Yoga. » laissé tel quel ;
   - sous-titres des chapitres XII à XIV en bas de casse ;
   - ponctuation sortie des italiques quand l'italique commence en cours de phrase, y compris pour les items 1) 2) 3) du 14 ; gardée quand l'italique couvre une ou plusieurs phrases entières ;
   - 18 : intitulés d'exercices séparés du paragraphe (§ 3.4) ;
   - 06 : volumes pulmonaires en chiffres ;
   - « notre mère la Nature » (06, 14) ;
   - « irradier » transitif (04, 05) gardé ;
   - MOI, SUR-MOI en capitales partout (§ 1, § 5.7) ;
   - exclus des corrections mécaniques et laissés tels quels : *Hatha Yoga Pradīpikā* (09), « Ayurvéda » (05), « réjuvénateur », « réjuvénation » (16).

---

## 8. Outils et état d'avancement

- **Script** : `python tools/normalize.py chapters/FICHIER.txt [--final-newline]`. Il applique les espaces du § 2.2, convertit les apostrophes droites et écrit le fichier en UTF-8 avec des fins de ligne CRLF. Il restitue aussi les lignes blanches d'origine (lues dans la version git HEAD) et signale tout écart du nombre de lignes. Passer `--final-newline` seulement si le fichier original se termine par un saut de ligne (à vérifier avec `tail -c2 FICHIER | od -c`).
- **Contrôle après chaque fichier** :
  - `git diff --word-diff=plain FICHIER`, pour vérifier qu'aucune suppression n'est involontaire ;
  - le nombre de lignes doit être inchangé, sauf pour les rubriques techniques (§ 3.4).
- **Avancement** :
  - lots 1 (00–02), 2 (03–05), 3 (06–08), 4 (09–11), 5 (12–14), 6 (15–17), 7 (18–20) et 8 (21–22) corrigés ;
  - passe 2 terminée ;
  - **passe 3 terminée** (vérification transversale de tout le corpus : variantes résiduelles du lexique, typographie, structure markdown, nombres, table des matières, majuscules et genres ; décisions au § 6 et au § 7.8) ;
  - lots suivants : aucun.
