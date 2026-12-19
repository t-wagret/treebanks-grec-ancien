# Treebanks du grec ancien : l'harmonisation UD reste à écrire

Au 18 décembre 2026, aucune harmonisation publiée ne couvre les treebanks du grec ancien dans Universal Dependencies (UD), alors que le latin dispose de la sienne depuis 2023. Les données annotées à la main dépassent 1,5 million de tokens, mais elles relèvent de trois traditions qui n'ont jamais été négociées entre elles : la lignée AGDT/Perseus (style « Prague », majoritaire en volume), la lignée PROIEL (dépendances enrichies d'inspiration LFG) et les arbres en constituants du Nouveau Testament ; UD n'en représente qu'environ 30 % et ne contient aucun papyrus ([Keersmaekers & Van Hal 2024, §3.1](https://doi.org/10.1017/S1351324923000384)) [S]. Les trois treebanks UD officiels (Perseus, PROIEL, PTNK) sortent de trois procédés indépendants, et deux d'entre eux échouent à la validation UD dans la release 2.19 ([eval.log Perseus](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/blob/master/eval.log) ; [eval.log PROIEL](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/blob/master/eval.log)) [S]. Leurs conventions divergent à tous les niveaux (caractères, lemmes, parties du discours, traits, relations), au point qu'un modèle entraîné sur l'un perd 20 à 35 points sur l'autre ([Kostkan et al. 2023, Tables 1–2](https://aclanthology.org/2023.latechclfl-1.14.pdf)) [S]. Les efforts existants sont tous des transformations à base de règles, avec pertes reconnues, et aucun n'a produit de guidelines communes ; les règles écrites de lemmatisation sont presque inexistantes dans toutes les traditions. La place est donc libre pour un article qui documente les divergences construction par construction et propose des règles communes, sous réserve de vérifier trois travaux en cours : la communication de F. Mambrini (2024) sur le même sujet, la conversion UD annoncée par Leuven et la banque de lemmes LiGre (2026).

## Marques de vérification et conventions de lecture

Chaque fait porte sa référence (auteur, année, section ou page quand les notes la donnent, lien) et l'une des trois marques suivantes, qui ramènent à une échelle unique les niveaux de vérification des notes de recherche.

| Marque | Sens | Usage dans l'article |
|---|---|---|
| **[S]** | Lu à la source : texte intégral, README, code, page ou fichier consulté directement | Citable après contrôle ordinaire de la référence |
| **[A]** | Lu par extraction automatique de la source : le contenu en vient, mais le mot-à-mot et le numéro de section sont à recontrôler | À relire à la source avant toute citation |
| **[N]** | Non vérifié : source inaccessible, extrait de moteur de recherche, citation de seconde main ou référence de mémoire | À ne pas citer sans lecture directe |

Trois précisions complètent ces marques.

- Les mentions « mesure UD 2.19 » et « mesure PROIEL 20230428 » signalent des comptages par script faits pour cette revue, sur les fichiers CoNLL-U `train+dev+test` des trois dépôts UD (état `r2.19`, dernier commit de données du 10 novembre 2026) et sur les fichiers PROIEL XML de la release 20230428. Ce sont des mesures reproductibles, pas des affirmations d'auteurs, et elles ne figurent telles quelles dans aucune publication. Une des notes signale que la version exacte des fichiers n'a pas été contrôlée lors d'un second comptage (les chiffres coïncident) : à recalculer sur la release visée avant publication.
- Les propos des auteurs sont rendus ici en paraphrase française, avec renvoi précis à la section. Une seule citation textuelle est conservée (constat 3 ci-dessous). Pour citer un auteur mot à mot dans l'article, il faut reprendre le passage à la source indiquée ; les notes de recherche conservent les formulations d'origine relevées pendant l'enquête.
- Les noms d'étiquettes, de relations, de traits, d'identifiants de code et les intitulés de commits sont donnés tels quels, en police à chasse fixe.

Abréviations : AGDT/AGLDT = Ancient Greek (and Latin) Dependency Treebank de Perseus ; K&VH = Keersmaekers & Van Hal ; UAS/LAS = score d'attachement non étiqueté / étiqueté ; MWT = token multi-mots ; AcI = accusatif avec infinitif.

## En bref

1. **Trois traditions, une conversion commune inachevée.** Les données manuelles dépassent 1,5 million de tokens ; les treebanks UD n'en comptent qu'environ 415 000, soit 30 %, et aucun texte papyrologique n'est en UD ([K&VH 2024, §3.1](https://doi.org/10.1017/S1351324923000384)) [S]. Le format majoritaire reste AGDT, pour des raisons que ses propres utilisateurs disent historiques ([Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)) [S].
2. **UD 2.19 ne contient que trois treebanks du grec ancien**, et aucun n'a été ajouté depuis novembre 2023 : Perseus (13 919 phrases, 202 989 mots), PROIEL (17 082 phrases, 214 005 mots) et PTNK (1 576 phrases, 39 509 mots) (mesure UD 2.19 ; [universaldependencies.org](https://universaldependencies.org/)) [S]. Perseus et PROIEL obtiennent 0 étoile à l'évaluation officielle (validité 0,01), PTNK 3,5 étoiles ([eval.log PTNK](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK/blob/master/eval.log)) [S].
3. **Les trois treebanks UD n'appliquent pas UD de la même façon.** Celano l'écrit ainsi : « The UD treebanks implement the UD annotation scheme differently » ([Celano 2025, §2](https://aclanthology.org/2025.lm4dh-1.5.pdf)) [S]. Perseus est une conversion d'environ deux cinquièmes de l'AGDT 2.1 par G. Celano, retouchée par D. Zeman ; PROIEL sort du convertisseur `proiel-cli` de D. Haug ; PTNK est annoté nativement en UD après projection depuis l'hébreu ([Celano 2024, §4.4](https://arxiv.org/abs/2404.00739) ; [README PROIEL](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/blob/master/README.md) ; [Swanson et al. 2024, §2–3](https://aclanthology.org/2024.lrec-main.1145.pdf)) [S].
4. **La lemmatisation n'a presque pas de règles écrites.** Les guidelines AGDT 1.1 sont purement syntaxiques ([Bamman & Crane 2008](https://static.perseids.org/guidelines-syntactic-annotation-greek-1-1.pdf)) [S] ; les guidelines 2.0 renvoient au LSJ et à Morpheus et ne règlent que quelques points ([Celano 2014, §2](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md)) [A] ; les guidelines PROIEL de 2010 sont syntaxiques et aucun manuel de lemmatisation du grec n'est publié (constat des notes sur [l'Annotation guide](https://dev.syntacticus.org/annotation-guide)) [S]. Le standard de fait est « LSJ via Morpheus » dans la lignée AGDT, une liste propre (lemme, partie du discours, numéro de variante) chez PROIEL, les lemmes de GreekDoc chez PTNK.
5. **Deux familles d'étiquettes morphologiques coexistent** : la chaîne AGDT à neuf positions et le système PROIEL (27 parties du discours à deux caractères, dont 23 employées en grec, plus dix champs morphologiques). Elles s'opposent sur quatre points que toute harmonisation doit trancher : particules, noms propres, pronoms et déterminants, sous-spécification (synthèse des notes à partir de [Celano 2014, §2](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md) [A] et d'[Eckhoff et al. 2018, §6](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) [S]).
6. **« AGDT » recouvre au moins trois dialectes syntaxiques** : 1.1 strict, 1.1 complété par Pinkster et les consignes personnelles de V. Gorman, et 2.0, qui autorise en outre des styles alternatifs « à déclarer » (apposition, prédicatifs, relatives substantivées) sans que les notes aient trouvé où cette déclaration s'enregistre (inférence des notes à partir de [Celano 2014, §3.6, §3.10](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md) [A] et de [Gorman 2020, §2](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13) [A]).
7. **AGDT et PROIEL divergent sur quatre points structurels reconnus par la littérature** : nœuds vides explicites ou étiquettes composites, rattachement des prédicats seconds (avec arêtes secondaires côté PROIEL), porteur de l'étiquette dans les syntagmes prépositionnels et les subordonnées, granularité des relations ([Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) ; [Lee & Haug 2010, §4](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf)) [S]. Les sources se contredisent sur la préposition dans PROIEL (tête ou dépendante) : voir « Ce qui reste à vérifier ».
8. **Les écarts les plus massifs entre treebanks UD ne sont pas ceux que la littérature décrit.** Mesure UD 2.19 : `PART` 13 627 / 0 / 70 (Perseus / PROIEL / PTNK) ; relation `discourse` 374 / 11 849 / 121 ; `DET` 11 831 / 32 158 / 5 157 ; `PROPN` 0 / 8 857 / 2 702 ; `PUNCT` 24 963 / 0 / 4 873 ; `iobj` 1 450 / 0 / 918 contre `obl:arg` 0 / 6 016 / 2. S'y ajoutent trois caractères d'apostrophe, trois traitements de la crase, une coordination encore au style UD v1 dans Perseus et un aoriste indiscernable du parfait dans PROIEL.
9. **L'effet est mesuré.** Un modèle entraîné sur UD Perseus passe de 91,98 à 57,44 en morphologie et de 70,31 à 48,72 en LAS quand on l'évalue sur UD PROIEL ; dans l'autre sens, de 92,84 à 60,59 et de 77,07 à 50,26 ([Kostkan et al. 2023, Tables 1–2](https://aclanthology.org/2023.latechclfl-1.14.pdf)) [S]. Aucune étude ne sépare, pour le grec, la part due aux conventions de celle due au genre et à l'époque.
10. **Tous les efforts d'harmonisation sont à base de règles et avec pertes.** Lee & Haug 2010 (AGDT vers PROIEL) atteignent 81,0 % d'arcs concordants en grec ; Leuven convertit PROIEL et Harrington vers AGDT et ne retrouve que 94 % des têtes après un aller-retour de format ; Celano 2025 normalise 1,26 million de tokens au schéma AGDT ; Mambrini convertit des collections AGDT vers UD (`tb2ud`, Katholou, Daphne) ; AthDGC (2026) va dans le sens UD vers PROIEL. Les normalisations de Leuven et de Leipzig traitent l'ellipse de façon opposée, donc incompatible ([Celano 2025, §3.1](https://aclanthology.org/2025.lm4dh-1.5.pdf)) [S].
11. **Le précédent latin fournit la méthode et ses limites.** Gamba & Zeman (2023) alignent cinq treebanks sur un treebank de référence par scripts Udapi et gagnent jusqu'à 17 points de LAS en évaluation croisée, sans supprimer la chute entre treebanks ([Gamba & Zeman 2023a, §3–5](https://aclanthology.org/2023.udw-1.2.pdf)) [S]. Aucun équivalent publié n'a été trouvé pour le grec jusqu'en décembre 2026 (recherche des notes ; absence de résultat, pas preuve d'inexistence).
12. **La documentation UD du grec ancien est embryonnaire et en partie obsolète** : elle ne cite que deux treebanks, affirme qu'il n'y a pas de token multi-mots et que la crase est résolue, ce que les données contredisent, et ne dit rien des lemmes, du temps et de l'aspect, des participes ni des particules ([doc UD grc](https://universaldependencies.org/grc/index.html)) [S]. Les seules décisions communes récentes (traits et sous-types de 2024) ont été prises par non-objection, sans mise à niveau des autres treebanks ([docs #958](https://github.com/UniversalDependencies/docs/issues/958)) [S].
13. **Ce qui semble inédit**, d'après les recherches des notes : une table de correspondance parties du discours et traits AGDT ↔ PROIEL ↔ UD ; des règles de lemme UD pour le grec ; une comparaison construction par construction des trois treebanks UD ; une table des styles AGDT 1.1, Gorman, 2.0 et Pedalion ; une évaluation directe sur échantillon réannoté ; une documentation `grc` à jour. Hérodote, seul auteur présent à la fois dans UD Perseus et UD PROIEL, est le meilleur terrain de mesure à langue constante (inférence des notes ; le recouvrement de passages identiques n'a pas été vérifié).
14. **À vérifier avant de revendiquer la nouveauté** : la communication de F. Mambrini sur l'harmonisation des treebanks grecs en UD (novembre 2024) [N], la version UD annoncée par Leuven avec Perseus/Perseids ([K&VH 2024, §7](https://doi.org/10.1017/S1351324923000384)) [S], l'activité réelle du groupe UD4HL, le catalogue de divergences de Celano 2019 (p. 292–293) [N] et l'avancement de la banque de lemmes LiGre.
15. **Les licences sont hétérogènes** (CC BY-SA 3.0, CC BY-NC-SA 2.5, 3.0 et 4.0, CC0, CC BY-SA 4.0, CC BY 4.0) ; toute fusion redistribuée devra régler la compatibilité des clauses non commerciales (inférence des notes à partir des dépôts cités dans les fiches).

## Fiches par projet

Les fiches suivent les mêmes rubriques. « Non documenté » signifie que les notes de recherche n'ont trouvé aucune source sur le point, et non que l'information n'existe pas. Les règles syntaxiques détaillées sont dans les tableaux de divergences ; les fiches n'en donnent que le principe.

### Lignée AGDT (style Prague, format XML Perseus, éditeur Arethusa)

#### AGDT / AGLDT (Perseus, Tufts puis Tufts–Leipzig)

- **Équipe et dates.** Projet lancé à Tufts en 2006 ; première release grecque décrite en 2009 par D. Bamman, F. Mambrini et G. Crane ; versions 2.x développées par Leipzig et Tufts (G. Celano, G. Crane, B. Almas ; D. Bamman « editor emeritus ») ; plus de 200 annotateurs ([page AGLDT](https://perseusdl.github.io/treebank_data/)) [A] ; ([Bamman, Mambrini & Crane 2009, §1](https://static.perseus.tufts.edu/publications/tlt8.pdf)) [S].
- **Textes et taille.** AGDT 1.0 : 13 298 phrases, 190 903 mots (Hésiode *Travaux* 446 / 6 214 ; *Iliade* 2 470 / 37 223 ; *Odyssée* 6 417 / 99 268 ; Eschyle, 7 pièces, 48 198 mots) ([Bamman, Mambrini & Crane 2009, Table 2](https://static.perseus.tufts.edu/publications/tlt8.pdf)) [S]. AGDT 1.2 : 21 170 phrases, 309 096 mots ([Bamman & Crane 2011, Table 1](https://static.perseus.tufts.edu/docs/latech.pdf)) [S]. AGDT 2.1 : Ésope, Eschyle, Athénée (12–13), Diodore (11), Hérodote (1), Hésiode, Homère complet, Lysias (4 discours), Platon (*Euthyphron*), Plutarque, Polybe (1), Ps.-Apollodore, Hymne à Déméter, Sophocle (5 pièces), Thucydide (1.1–1.146) ([page AGLDT](https://perseusdl.github.io/treebank_data/)) [A]. **Chiffres contradictoires** : environ 550 000 tokens ([Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)) [S] ou 560 000 ([Keersmaekers 2021, §2.2](https://aclanthology.org/2021.lchange-1.6.pdf)) [S] ; pour la version 1.2, 308 882 tokens et 21 160 phrases selon le wiki HamleDT ([wiki ÚFAL](https://wiki.ufal.ms.mff.cuni.cz/user:zeman:treebanks:grc)) [A] contre 309 096 et 21 170 chez Bamman & Crane ; 346 813 tokens pour la version 1.6 d'après Mambrini & Passarotti 2012 [N]. Aucune source lue ne donne le décompte par texte de la version 2.1. La prose de l'AGDT a été en grande partie annotée par V. Gorman, d'où un recouvrement avec les Gorman Trees ([K&VH 2024, §2](https://doi.org/10.1017/S1351324923000384)) [A].
- **Schéma et guidelines de référence.** Couche analytique du Prague Dependency Treebank, adaptée via le Latin Dependency Treebank et la grammaire de Pinkster ; guidelines 1.1 (Bamman & Crane, 1er septembre 2008), que leurs auteurs qualifient de préliminaires ([Bamman & Crane 2008, §1](https://static.perseids.org/guidelines-syntactic-annotation-greek-1-1.pdf)) [S] ; guidelines 2.0 (Celano 2014) à trois couches : morphologie, syntaxe « Prague » révisée, couche avancée ou sémantique fondée sur Smyth ([Celano 2014, §1](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md)) [A]. Une version 1.7, citée par Daphne et par le README UD Perseus, n'a pas été retrouvée en ligne.
- **Production et accord.** Deux modes : « standard » (deux annotateurs indépendants, réconciliation par un troisième ; Homère, Hésiode) et « scholarly » (un seul savant responsable de son interprétation ; Eschyle) ([Bamman, Mambrini & Crane 2009, §2.1, §3.3](https://static.perseus.tufts.edu/publications/tlt8.pdf)) [S]. Exactitude moyenne des annotateurs par rapport aux données finales : attachement 87,4 %, étiquette 85,3 %, les deux 80,6 % ([ibid., Table 1](https://static.perseus.tufts.edu/publications/tlt8.pdf)) [S]. C'est le seul chiffre d'accord syntaxique de toute la lignée.
- **Lemmes.** En 1.x, lemmes fournis par l'analyseur morphologique de Perseus (Morpheus), sans règle écrite ([Bamman & Crane 2011, §6.1.2](https://static.perseus.tufts.edu/docs/latech.pdf)) [S]. En 2.0 : LSJ comme référence lexicale, Morpheus à corriger au besoin, suppression des numéros d'homographes accolés par Morpheus (§2.5), lemme de l'adverbe dérivé = lemme de l'adjectif (§2.6) ([Celano 2014, §2](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md)) [A]. Lemme = une seule forme, sans le génitif des dictionnaires ([Celano 2024, §4.4](https://arxiv.org/abs/2404.00739)) [S]. Crase, élision, enclitiques, noms propres, comparatifs irréguliers : non documenté.
- **POS et morphologie.** Tag positionnel à neuf caractères (partie du discours, personne, nombre, temps, mode, voix, genre, cas, degré) ([Bamman, Mambrini & Crane 2009, §2.2](https://static.perseus.tufts.edu/publications/tlt8.pdf)) [S] ; définition normative seulement en 2.0 ([Celano 2014, §2](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md)) [A].
- **Syntaxe.** Prépositions, subordonnants et coordonnants têtes (« ponts ») ; `OBJ` large (objets indirects, agents du passif, compléments directionnels) ; ellipse par étiquettes composites en 1.1, par nœuds elliptiques en 2.0 ; voir le tableau C.
- **Licence et dépôt.** CC BY-SA 3.0 (US) ; [PerseusDL/treebank_data](https://github.com/PerseusDL/treebank_data) (dossiers `v1`, `v1.6`, `v2.0`, `v2.1`, `AGDT2`). Le README du dépôt annonce encore la version 2.0 comme courante, la page web la 2.1 [A].
- **État de maintenance.** Une release `v2.1_IGDS` est utilisée par Celano en 2025 ([Celano 2025, §3](https://aclanthology.org/2025.lm4dh-1.5.pdf)) [S] ; date du dernier commit non relevée dans les notes.
- **Publications de référence.** Bamman, Mambrini & Crane 2009 ; Bamman & Crane 2011 ; Celano 2019 [N] ; Mambrini 2016 [N] ; Celano & Crane 2015 pour la couche sémantique [N].

#### Gorman Trees (V. B. Gorman, University of Nebraska–Lincoln)

- **Équipe et dates.** Une seule annotatrice ; création du 1er mars 2014 au 31 décembre 2019, dépôt édité depuis en continu ; les arbres déposés après janvier 2020 sont pré-analysés par le projet Pedalion puis corrigés à la main ([Gorman 2020](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13) ; [dépôt](https://github.com/vgorman1/Greek-Dependency-Trees)) [A].
- **Textes et taille.** Prose : Eschine, Antiphon, Appien, Athénée, Démosthène, Denys d'Halicarnasse, Hérodote, Josèphe, Lysias, Plutarque, Polybe, Thucydide, Xénophon, avec au moins 20 000 tokens par auteur ([Gorman 2020](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13)) [A]. **Chiffres contradictoires** : plus de 550 000 tokens selon l'autrice (2020) [A] ; environ 240 000 en 2019 ([Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)) [S] ; 324 000 en 2021 ([Keersmaekers 2021, §2.2](https://aclanthology.org/2021.lchange-1.6.pdf)) [S]. L'écart tient vraisemblablement au recouvrement avec l'AGDT et aux dates des décomptes (inférence des notes) : à recompter sur les fichiers en dédoublonnant.
- **Schéma et guidelines de référence.** Jeu d'étiquettes AGDT 1.1, affiné d'après Pinkster ; refus explicite du jeu 2.0 fondé sur Smyth, jugé trop subjectif et propre au grec ([Gorman 2020, §2](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13)) [A]. Consignes personnelles : *Treebanking Tips for Dependency Syntax*, 4 pages, mise à jour de mai 2021 ([Gorman 2021](https://github.com/vgorman1/Greek-Dependency-Trees/blob/master/Treebanking%20Tips%20for%20Dependency%20Syntax.pdf)) [S].
- **Lemmes.** Arethusa propose lemmes et analyses, l'annotatrice choisit ou corrige ([Gorman 2020, §3](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13)) [A] ; adverbe en -ως : lemme de l'adjectif, étiquette adverbe ([Gorman 2021, « Adverbs »](https://github.com/vgorman1/Greek-Dependency-Trees/blob/master/Treebanking%20Tips%20for%20Dependency%20Syntax.pdf)) [S].
- **POS et morphologie.** Tag AGDT à neuf positions ; numéraux étiquetés adjectifs sauf chiffre ; οὐδέν adverbial étiqueté adjectif neutre accusatif avec relation `AuxZ` ([Gorman 2021](https://github.com/vgorman1/Greek-Dependency-Trees/blob/master/Treebanking%20Tips%20for%20Dependency%20Syntax.pdf)) [S].
- **Syntaxe.** Choix propres : au plus deux `OBJ` par verbe ; `ATV`/`AtvV` maintenus et étendus ; discours direct traité à l'inverse des guidelines 1.1 ; prolepse passée du double `OBJ` à `APOS` au fil du temps ; nombreux `AuxZ` ([Gorman 2021](https://github.com/vgorman1/Greek-Dependency-Trees/blob/master/Treebanking%20Tips%20for%20Dependency%20Syntax.pdf)) [S]. Aucune mesure d'accord, aucun second annotateur.
- **Licence et dépôt.** **Trois indications coexistent** : CC0 1.0 dans l'article et sur le miroir Perseids ; CC BY-NC-SA 4.0 dans le README du dépôt principal ([dépôt](https://github.com/vgorman1/Greek-Dependency-Trees) ; [miroir](https://github.com/perseids-publications/gorman-trees)) [A]. Zenodo : version 1.0.1 du 31 décembre 2019, DOI 10.5281/zenodo.3596076.
- **État de maintenance.** Dépôt vivant, édité en continu [A].
- **Publications de référence.** Gorman 2020 (*Journal of Open Humanities Data* 6). L'autrice y reconnaît que sa pratique a évolué dans le temps, que les instructions détaillées manquent et que ses consignes sont une version très préliminaire ([Gorman 2020, §4](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13)) [A].

#### Pedalion Trees (KU Leuven)

- **Équipe et dates.** A. Keersmaekers, W. Mercelis, C. Swaelens, T. Van Hal, avec des étudiants annotateurs nommés par texte ; première release en 2018 ([Keersmaekers et al. 2019](https://aclanthology.org/W19-7812.pdf)) [S] ; ([dépôt](https://github.com/perseids-publications/pedalion-trees)) [A].
- **Textes et taille.** En 2019, environ 119 000 tokens : Ésope, Batrachomyomachie, Aristophane (*Thesmophories*), papyrus (12 000), phrases-exemples de la grammaire Pedalion (20 000), Euripide (*Médée*), Lucien, lyriques, Lysias 24, Ménandre (*Dyskolos*), Paeanius, (Ps.-)Platon, Septante (Genèse, 14 000) ([Keersmaekers et al. 2019, Table 1](https://aclanthology.org/W19-7812.pdf)) [S]. **Chiffres ultérieurs** : 320 000 tokens ([Keersmaekers 2021, §2.2](https://aclanthology.org/2021.lchange-1.6.pdf)) [S] ; environ 300 000 fin 2020 ([K&VH 2024, §6](https://doi.org/10.1017/S1351324923000384)) [A].
- **Schéma et guidelines de référence.** Guidelines Perseus (AGDT), arbres construits à partir d'une version pré-étiquetée et pré-analysée, présentés comme des versions bêta ([Keersmaekers et al. 2019, §4.1](https://aclanthology.org/W19-7812.pdf)) [S]. Pas de guidelines propres publiées ; un fichier de modifications d'homogénéisation existe sans typologie des règles ([pedalion/treebanks](https://github.com/pedalion/treebanks)) [S].
- **Lemmes.** Non documenté par écrit ; un exemple de données montre εἶπε lemmatisé λέγω et ταῦτα lemmatisé οὗτος ([Swaelens, De Vos & Lefever 2025, Table 1](https://aclanthology.org/2025.findings-acl.399.pdf)) [S].
- **POS et morphologie.** Tag AGDT ; certains arbres emploient une partie du discours expérimentale `b`, équivalente le plus souvent à `d` ou `c` ([README](https://github.com/perseids-publications/pedalion-trees)) [A] ; δέ étiqueté adverbe dans l'exemple cité ([Swaelens, De Vos & Lefever 2025, Table 1](https://aclanthology.org/2025.findings-acl.399.pdf)) [S] ; pour la Septante, étiquettes reprises du CATSS de Kraft ([Keersmaekers et al. 2019, Table 1](https://aclanthology.org/W19-7812.pdf)) [S].
- **Syntaxe.** AGDT, avec homogénéisations propres ; métadonnées des arbres jugées pauvres par les auteurs ([Keersmaekers et al. 2019, §4.1](https://aclanthology.org/W19-7812.pdf)) [S].
- **Licence et dépôt.** CC BY-SA 4.0 annoncée comme probable ; [perseids-publications/pedalion-trees](https://github.com/perseids-publications/pedalion-trees) [A]. L'ancien dépôt `pedalion/treebanks` (dernier push le 25 août 2019, pas de licence déclarée) renvoie vers le nouveau ([API GitHub](https://api.github.com/repos/pedalion/treebanks)) [S].
- **État de maintenance.** Non documenté pour le dépôt actuel ; un Sextus Empiricus est annoncé en préparation [A].
- **Publications de référence.** Keersmaekers et al. 2019 ; K&VH 2024.

#### Daphne, Katholou et tb2ud (F. Mambrini)

- **Équipe et dates.** F. Mambrini ; Daphne cité comme ressource en ligne de 2020 ; version 0.6.0 ; dernier push le 20 août 2026 ([dépôt Daphne](https://github.com/francescomambrini/Daphne)) [S].
- **Textes et taille.** Poésie : Eschyle, Sophocle, Homère, Hésiode (source AGLDT) et *Médée* d'Euripide (source Pedalion) ; taille non documentée dans les notes ([dépôt Daphne](https://github.com/francescomambrini/Daphne)) [S].
- **Schéma et guidelines de référence.** À l'origine guidelines AGDT 1.7 ; depuis la version 0.5, schéma UD, par conversion à règles avec `tb2ud` puis révision manuelle continue ; dernière version XML conforme AGLDT sous le tag `v0.4.1-agldt`. Objectif déclaré : des guidelines plus serrées pour la morphologie et la syntaxe ([dépôt Daphne](https://github.com/francescomambrini/Daphne)) [S]. Le catalogue `data/catalog.yaml` indique par texte le statut d'annotation et le niveau de prise en charge des dépendances enrichies et de l'ellipse (pour *Médée* : ellipse systématique) [S].
- **Lemmes ; POS et morphologie ; syntaxe.** Règles de conversion non documentées dans les README ; il faudrait lire le code des blocs Udapi (constat des notes) [S].
- **Outils associés.** `tb2ud` : module `udapi-python` qui convertit vers UD les formats Arethusa/Perseids (AGLDT, Daphne, Pedalion) ; dernier push le 29 décembre 2022 ([tb2ud](https://github.com/francescomambrini/tb2ud)) [S]. *Katholou* : conversions UD de Daphne, des Gorman Trees et d'une partie de l'AGDT (Pedalion annoncé), sans aucune post-édition manuelle ; CC BY-SA 4.0 ; dernier push le 3 avril 2021 ([katholou](https://github.com/francescomambrini/katholou)) [S].
- **Licence et dépôt.** Licence de Daphne non indiquée dans le README ; [francescomambrini/Daphne](https://github.com/francescomambrini/Daphne) [A].
- **État de maintenance.** Daphne actif en 2026 ; `tb2ud` et Katholou sans activité depuis 2021–2022.
- **Publications de référence.** Aucune publication décrivant `tb2ud` ou les choix de conversion n'a été trouvée ; Mambrini & Passarotti 2012 pour les premières expériences d'analyse automatique sur l'AGDT [N] ; communication de 2024 sur l'harmonisation [N].

#### Harrington Trees (J. M. Harrington, Tufts)

- **Équipe et dates.** *Tufts University Treebanked Commentaries*, J. M. Harrington et étudiants ; ressource datée de 2018 dans une des bibliographies ([dépôt](https://github.com/perseids-publications/harrington-trees)) [A].
- **Textes et taille.** Prose, environ 18 000 tokens ([Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)) [S]. Liste des textes non documentée ; la provenance exacte d'un Sextus Empiricus de 16 218 tokens présent dans le jeu de Celano 2025 n'a pas été établie.
- **Schéma et guidelines de référence.** Version modifiée du schéma AGDT, avec information sémantique ([Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)) [S] ; document de guidelines non trouvé.
- **Lemmes ; POS et morphologie.** Non documenté.
- **Syntaxe.** Les dépendants portent le rôle sémantique qu'ils expriment, sans distinction systématique `OBJ`/`ADV` ; Leuven a réintroduit cette distinction de façon semi-automatique d'après le lemme de la tête ([K&VH 2024, §4.1](https://doi.org/10.1017/S1351324923000384)) [S].
- **Licence et dépôt.** Arbres CC BY-SA 4.0, code MIT ; [perseids-publications/harrington-trees](https://github.com/perseids-publications/harrington-trees) [A].
- **État de maintenance.** Non documenté.
- **Publications de référence.** Aucune relevée.

#### Aphthonius (P. Yordanova)

- **Équipe et dates.** P. Yordanova ; daté de 2018 dans les bibliographies ; date et licence non indiquées dans le dépôt ([dépôt](https://github.com/polinayordanova/Treebank-of-Aphtonius-Progymnasmata)) [A].
- **Textes et taille.** *Progymnasmata* d'Aphthonius, 14 fichiers XML, texte de Rabe 1926 (Petzholdt 1839 pour le chapitre 10) [A] ; environ 7 000 tokens ([Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)) [S].
- **Schéma et guidelines de référence.** Guidelines AGDT 2.0 suivies autant que possible ; pour les cas non décrits, interprétation personnelle par analogie [A].
- **Lemmes ; POS et morphologie ; syntaxe.** AGDT 2.0, avec information sémantique selon Leuven [S] ; détail non documenté.
- **Licence, maintenance, publications.** Non documenté.

#### PapyGreek Treebanks et Sematia (M. Vierros, E. Henriksson, Helsinki)

- **Équipe et dates.** Sematia (plateforme d'origine, 2017), remplacée par le portail PapyGreek ; relecture par M. Vierros et P. Yordanova ; financement ERC n° 758481 ; version 3.0 du 10 octobre 2023 ([README](https://github.com/papygreek/papygreek-treebanks/blob/master/README.md)) [S].
- **Textes et taille.** Papyrus documentaires en grec postclassique (environ 300 av. – 700 apr. J.-C.), source papyri.info en TEI EpiDoc. **Chiffres successifs, à ne pas confondre** : Sematia environ 6 000 tokens en 2019 ([Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)) [S] ; version 1.01 environ 44 000 tokens, dont lettres 25 000 et pétitions 11 000 ([Vierros & Henriksson 2021](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.55)) [A] ; 4 012 phrases et 55 134 tokens en octobre 2022 ([K&VH 2024, note f](https://doi.org/10.1017/S1351324923000384)) [A] ; version 3.0 : 558 textes, 4 557 phrases, 65 702 tokens ([README](https://github.com/papygreek/papygreek-treebanks/blob/master/README.md)) [S]. Une des notes de recherche retient encore 44 000 comme taille du projet : le chiffre à jour est celui de la version 3.0.
- **Schéma et guidelines de référence.** AGDT 2.0, chapitres 1 à 3 seulement (pas la couche avancée du chapitre 4), guidelines 1.1 en appoint ; choix délibéré d'AGDT plutôt que d'UD pour rester comparable aux corpus littéraires ([Vierros & Henriksson 2021](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.55)) [A]. Règles propres dans un document vivant, *Sematia/PapyGreek and Papyrus Annotation (AGDT) Guidelines v.1 (2018–2026)* ([guidelines PapyGreek](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)) [S].
- **Spécificité.** Deux couches par token, la forme transmise et la forme régularisée par l'éditeur, portées par des attributs suffixés `_orig` et `_reg` ; chez Sematia, deux treebanks alignés et des éléments factices pour abréviations, suppléments, omissions et lacunes ([Vierros & Henriksson 2017, §2](https://jdmdh.episciences.org/1385/pdf)) [S].
- **Lemmes.** Morpheus dans Arethusa, puis analyse automatique de Keersmaekers corrigée ; adverbe lemmatisé sous l'adjectif ou le pronom au masculin singulier ; pronoms personnels pluriels sous ἐγώ et σύ ; comparatifs irréguliers sous le positif de préférence, l'entrée de dictionnaire étant admise ; noms non grecs d'après Trismegistos People, sans accent ; numéral écrit en chiffre lemmatisé par la lettre ([guidelines PapyGreek](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)) [S].
- **POS et morphologie.** Tag à neuf positions ; la clé du projet liste aussi « participle (t) » et « exclamation (e) » ; cardinaux et ordinaux étiquetés numéraux, à l'inverse de ce que le projet lit dans AGDT 2.0 ; δέ et καί conjonctions quand ils coordonnent, adverbes sinon ; notations `.R` et `.I` des relatifs et interrogatifs non appliquées ([guidelines PapyGreek](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)) [S].
- **Syntaxe.** Conventions absentes d'AGDT 2.0 : apposition restrictive en `ATR`, non restrictive en `APOS` ; formules épistolaires, adresses et dates en `ExD` avec ellipse ; patronymes sans token artificiel ; tokens artificiels pour certaines coordinations [S].
- **Licence et dépôt.** CC BY-SA 4.0 ; [papygreek/papygreek-treebanks](https://github.com/papygreek/papygreek-treebanks) ; Zenodo 10.5281/zenodo.5074307.
- **État de maintenance.** Dernier push du dépôt de données le 23 octobre 2023 ; guidelines encore mises à jour en 2026 ; dépôt `papygreek-grammar` poussé le 7 janvier 2026 [S]. Depuis octobre 2026, chaque token est relié à un lemme LiGre ([ligre-lod/papygreek](https://github.com/ligre-lod/papygreek)) [S].
- **Publications de référence.** Vierros & Henriksson 2017 et 2021 ; Vierros 2018 [N].

#### GLAUx et Trismegistos Words (A. Keersmaekers, KU Leuven)

- **Équipe et dates.** A. Keersmaekers ; article de 2021, infrastructure en ligne décrite en 2024, mise à jour d'octobre 2025 (animéité, sens WordNet 3.0) ([dépôt](https://github.com/alekkeersmaekers/glaux)) [A].
- **Textes et taille.** Annotation entièrement automatique. **Chiffres contradictoires** : plus de 27 millions de tokens en 2021, dont 23,2 millions littéraires, 4,5 millions papyrologiques et 3,2 millions épigraphiques « à ajouter » ([Keersmaekers 2021, Table 1](https://aclanthology.org/2021.lchange-1.6.pdf)) [S] ; 20 millions en 2025, du VIIIe s. av. au IVe s. apr. J.-C. ([dépôt](https://github.com/alekkeersmaekers/glaux)) [A]. Entraînement sur les treebanks manuels, environ 1,5 million de tokens ; jeu homogénéisé de 1,46 million (1,24 million en entraînement, 219 000 en test, 29 genres) ([Keersmaekers & Mercelis 2024, §3.1](https://aclanthology.org/2024.ml4al-1.17.pdf)) [S].
- **Schéma et guidelines de référence.** Tag morphologique et syntaxe conformes à AGDT 2.0 ; passage à UD annoncé en 2021 et de nouveau en 2024, toujours au futur ([Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf) ; [Keersmaekers et al. 2024, §3.4](https://cit.iict.bas.bg/CIT-2024/v-24-4/10341-Volume24_Issue_4-09_paper.pdf)) [S]. Un dossier `guidelines` existe dans le dépôt et n'a pas été lu.
- **Lemmes.** Lemmatiseur Lemming, liste de lemmes du LSJ, sortie contrainte par Morpheus : exactitude 0,969 puis 0,980, mais 0,812 pour les mots inconnus de Morpheus ([Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)) [S]. Le dépôt annonce 98,8 % [A]. Nettoyage des incohérences de lemmes en cours en 2024 ([Keersmaekers et al. 2024, §3.3](https://cit.iict.bas.bg/CIT-2024/v-24-4/10341-Volume24_Issue_4-09_paper.pdf)) [S].
- **POS et morphologie.** Étiquette complète : 0,945 en moyenne (0,908 à 0,961 selon le genre), partie du discours seule 0,985 ([Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)) [S] ; sur le jeu homogénéisé, meilleur résultat 0,970 ([Keersmaekers & Mercelis 2024](https://aclanthology.org/2024.ml4al-1.17.pdf)) [S].
- **Syntaxe.** Environ 80 % selon le dépôt [A] ; LAS de 0,751 (prose philosophique et scientifique) à 0,881 (textes bibliques), 0,845 sur les papyrus ([Keersmaekers 2021](https://aclanthology.org/2021.lchange-1.6.pdf)) [S].
- **Licence et dépôt.** Généralement CC BY-SA 4.0, certaines sources plus restrictives (CC BY-NC) ; [alekkeersmaekers/glaux](https://github.com/alekkeersmaekers/glaux) ; Zenodo 10.5281/zenodo.10948374 ; interface glaux.be [A].
- **État de maintenance.** Actif (mise à jour d'octobre 2025).
- **Trismegistos Words.** Première annotation automatique complète des papyrus documentaires, environ 4,5 millions de mots du IIIe s. av. au VIIIe s. apr. J.-C. ([Keersmaekers 2020, §1](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)) [S] ; 18 783 lemmes reconstruits selon la page du projet, non consultable (403) [N].
- **Publications de référence.** Keersmaekers 2021 ; Keersmaekers, Pietowski, Van Hal & Depauw 2024 ; Keersmaekers & Mercelis 2024 ; Keersmaekers 2020 pour les papyrus.

#### Opera Graeca Adnotata (G. Celano, Leipzig)

- **Équipe et dates.** G. G. A. Celano ; version 0.1.0 décrite en mars 2024, version 0.2.0 ensuite.
- **Textes et taille.** Annotation automatique. Version 0.1.0 : 1 687 œuvres, 34 172 140 tokens, d'environ 800 av. à 250 apr. J.-C. ([Celano 2024](https://arxiv.org/abs/2404.00739)) [A]. Version 0.2.0 : 1 999 textes, 40 105 221 tokens ([dépôt](https://github.com/OperaGraecaAdnotata/OGA)) [A].
- **Schéma et guidelines de référence.** Schéma AGDT ; sept couches (tokenisation, phrases, lemmes, morphologie, dépendance, fonction, citation CTS) ; analyseur COMBO entraîné sur l'AGDT 2.1, puis analyseur et lemmatiseur entraînés sur plus de 1,2 million de tokens AGDT [A].
- **Lemmes.** Hérités de l'AGDT, sous forme d'un seul mot ([Celano 2024, §4.4](https://arxiv.org/abs/2404.00739)) [S].
- **Tokenisation et caractères.** Normalisation NFC ; toutes les apostrophes unifiées en U+02BC à l'aide d'une liste de mots élidés ; crase repérée par la coronis, cas difficiles laissés tels quels ([Celano 2024, §4.1–4.2](https://arxiv.org/abs/2404.00739)) [S].
- **POS et morphologie ; syntaxe.** Tag AGDT à neuf positions ; relations AGDT.
- **Licence et dépôt.** CC BY-SA 4.0 ; formats stand-off PAULA XML et LAULA XML ; interrogation par ANNIS 4 ; Zenodo 10.5281/zenodo.8158675 (v0.1.0) et 10.5281/zenodo.14206061 (v0.2.0) [A].
- **État de maintenance.** Non documenté au-delà de la version 0.2.0.
- **Publications de référence.** Celano 2024 ; Celano 2025 pour l'analyseur.

### Lignée PROIEL (dépendances enrichies, PROIEL XML)

#### PROIEL / Syntacticus (Oslo)

- **Équipe et dates.** Projet PROIEL de l'Université d'Oslo (D. Haug), clos en 2013 mais poursuivi par ses membres ; 19 releases de 2014 à 2018 sur `proiel/proiel-treebank`, puis release unique 20230428 sur Syntacticus ([Eckhoff et al. 2018, §2](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) ; [releases](https://github.com/syntacticus/syntacticus-treebank-data/releases)) [S].
- **Textes et taille.** Nouveau Testament (Tischendorf, texte électronique MorphGNT de Sandborg-Petersen), Hérodote partiel (Godley 1920, texte Perseus), *Chronique* de Sphrantzès (Grecu 1966). Release 20230428 : 140 773, 85 166 et 24 612 « tokens » ([README](https://github.com/syntacticus/syntacticus-treebank-data/blob/master/proiel/README.md)) [S]. **Attention au sens du chiffre** : ces totaux incluent les nœuds vides et excluent la ponctuation. Mesure PROIEL 20230428 : NT 11 506 phrases, 132 366 tokens réels, nœuds vides V 1 794, C 282, P 6 331 ; Hérodote 5 665 phrases, 83 819 tokens réels, V 900, C 447 ; Sphrantzès 1 008 phrases, 24 289 tokens réels, V 232, C 91. **Chiffres divergents dans les publications** : 137 713 tokens grecs dont 16,8 % relus en 2009 ([Haug et al. 2009, Table 4](https://aclanthology.org/2009.tal-2.2.pdf)) [S] ; 146 172 (NT), 110 263 (« ancien ») et 24 612 (byzantin) chez [Eckhoff et al. 2018, Table 1](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) [S] ; « 100K » mots pour le NT chez Lee & Haug 2010 [S]. Lacunes déclarées : plusieurs épîtres du NT ; livres 2, 3 et 9 d'Hérodote et de nombreux passages [S].
- **Schéma et guidelines de référence.** Grammaire de dépendance enrichie d'arêtes secondaires, d'inspiration LFG, adaptée des guidelines latines 1.3 et du Prague Dependency Treebank ; *PROIEL Guidelines for Annotation* de D. Haug, 29 juin 2010, 114 pages, en PDF et en version HTML partiellement transférée ([Annotation guide, §1](https://dev.syntacticus.org/annotation-guide) ; [PDF](https://dev.syntacticus.org/proiel-annotators-handbook-v1.pdf)) [S]. L'ancienne URL citée par le README UD renvoyait une erreur 404 le 18 décembre 2026.
- **Production et contrôle.** Annotation puis relecture indépendante ; validation bloquante de certaines erreurs ; aucun chiffre d'accord inter-annotateurs publié pour la morphosyntaxe. Taux de correction par les relecteurs : NT 0,1 à 3,5 % des tokens (morphologie ou lemme) et 1,5 à 11,8 % des phrases (syntaxe) ; Hérodote 9 % des tokens et 65,5 % des phrases ([Eckhoff et al. 2018, note 16](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c)) [S].
- **Lemmes.** Unicité définie par le quadruplet langue, forme de dictionnaire, partie du discours, numéro de variante, noté `lemme#n` ([Haug et al. 2009, §2.2.1](https://aclanthology.org/2009.tal-2.2.pdf) ; [Development guide](https://dev.syntacticus.org/development-guide)) [S]. Pour le NT, base de lemmatisation : concordance de Strong et lexique analytique de Friberg ([Haug & Jøhndal 2008, §2](http://www.lrec-conf.org/proceedings/lrec2008/workshops/W22_Proceedings.pdf)) [S]. Dictionnaire de référence pour Hérodote et Sphrantzès : non documenté. Pas de règles de lemmatisation publiées pour le grec ; les régularités connues sont induites des données (voir tableau A).
- **POS et morphologie.** 27 parties du discours à deux caractères, définies syntaxiquement, dont 23 employées en grec (mesure PROIEL 20230428) ; particules fondues dans les adverbes ; étiquette morphologique à dix champs avec super-valeurs de sous-spécification ([Haug & Jøhndal 2008, §2](http://www.lrec-conf.org/proceedings/lrec2008/workshops/W22_Proceedings.pdf) ; [Eckhoff et al. 2018, §6](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c)) [S].
- **Syntaxe.** 22 relations dont cinq « supertags » d'incertitude, presque jamais employés en grec publié ; arêtes secondaires (`xsub`, arguments partagés, `pid`) ; nœuds vides réservés aux verbes et conjonctions absents ; ponctuation hors de l'arbre par choix théorique ([Development guide](https://dev.syntacticus.org/development-guide)) [S].
- **Couches additionnelles.** Structure informationnelle et liens anaphoriques sur les Évangiles (mesure PROIEL 20230428 : 31 798 tokens avec statut informationnel, 18 345 liens d'antécédent) ; alignement des traductions vers le grec ; animéité des lemmes nominaux annoncée en 2009, non retrouvée comme attribut dans les fichiers lus [S].
- **Licence et dépôt.** CC BY-NC-SA 4.0 depuis la release 20180408 ; [syntacticus/syntacticus-treebank-data](https://github.com/syntacticus/syntacticus-treebank-data) ; format de référence PROIEL XML 2.1 ; exports CoNLL-X et CoNLL-U, ce dernier qualifié d'expérimental ([Development guide](https://dev.syntacticus.org/development-guide)) [S].
- **État de maintenance.** Dernière release de données le 28 avril 2023 ; dépôt de préparation actif en avril 2026 ; bibliothèque et outils mis à jour en décembre 2025 (métadonnées GitHub du 18 décembre 2026) [S].
- **Publications de référence.** Haug & Jøhndal 2008 ; Haug et al. 2009 ; Lee & Haug 2010 ; Eckhoff et al. 2018, où le schéma est revendiqué comme standard pour les attestations anciennes des langues indo-européennes ([§1, §10](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c)) [S].

#### AthDGC, dit « Athens-PROIEL » (Lavidas, Nikiforidou, Haug, Kulikov et al.)

- **Équipe et dates.** Prépublication arXiv 2606.15510 (juin 2026, v2 le 1er juillet 2026), non évaluée par les pairs ; version 0.4.0 du 29 mai 2026 ([arXiv](https://arxiv.org/abs/2606.15510)) [S] ; ([data paper](https://athdgc.github.io/data_paper.html)) [A].
- **Textes et taille.** Huit périodes, de l'archaïque au moderne ; version 0.4 limitée à des échantillons ; aucun décompte de tokens publié [A].
- **Schéma et guidelines de référence.** Schéma PROIEL, publié en PROIEL XML sans CoNLL-U ; pré-annotation Stanza puis révision ; pour le grec moderne, correspondance prudente UD vers PROIEL (`nsubj`→`sub`, `obj`→`obj`, `obl`→`obl`, `nmod`/`amod`→`atr`, `advmod`→`adv`, `aux`→`aux`, `mark`→`comp`), les distinctions fines étant ajoutées en relecture (§2.4) [S].
- **Lemmes.** Réutilisation déclarée du travail de lemmatisation de GLAUx et de Diorisis quand les licences le permettent [S].
- **POS et morphologie.** Étiquettes PROIEL, tag morphologique à dix caractères [S].
- **Syntaxe.** Inventaire PROIEL ; UD y est présenté comme un cadre dont l'inventaire d'étiquettes est incompatible ; l'AGDT et Pedalion ne sont pas réintégrés au niveau syntaxique (§4) [S].
- **Licence et dépôt.** Zenodo 10.5281/zenodo.20439182 ; licence non relevée dans les notes.
- **État de maintenance.** En cours ; corpus complet en audit [A].
- **Réserves des notes.** La prépublication contient des imprécisions vérifiables (date de publication de Sphrantzès, périmètre de PROIEL réduit au NT, attributs XML non conformes au schéma 2.1, affirmation sur la sortie du modèle Stanza) : à contrôler avant de la citer comme source fiable.

### Treebanks UD officiels (release 2.19, 15 novembre 2026)

#### UD_Ancient_Greek-Perseus

- **Équipe et dates.** Conversion par G. Celano ; contributeurs déclarés Celano et D. Zeman ; disponible depuis UD 1.2 (2015) ; conversion UD v2 téléversée en février 2017 ([README](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/blob/master/README.md) ; [commits](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/commits/dev)) [S].
- **Textes et taille.** Sélection de passages de l'AGDT 2.1, environ deux cinquièmes des phrases et tokens ([Celano 2024, §4.4](https://arxiv.org/abs/2404.00739)) [S] : Ésope, Eschyle, Hymne à Déméter, Apollodore, Athénée, Diodore, Hérodote, Hésiode, *Iliade*, Lysias, Plutarque, Polybe, Sophocle, Thucydide ; l'*Odyssée* ne figure pas dans la liste du README [S]. Mesure UD 2.19 : 13 919 phrases, 202 989 mots (train 11 476 / 159 895 ; dev 1 137 / 22 135 ; test 1 306 / 20 959), 13 600 lemmes distincts. Le bloc de statistiques du README est périmé (25 relations et 14 UPOS annoncés, 28 et 15 mesurés).
- **Schéma et guidelines de référence.** Source annotée selon AGDT 1.7 et 2.0 ; conversion dont le code n'est pas référencé ; aucun article ne la décrit [S].
- **Historique.** Premier dépôt de données le 6 octobre 2015 par D. Zeman, intitulé `Data from AGDT / HamleDT 3.0.`, remplacé avant la release 1.2 par la conversion de Celano ; correctifs Udapi de Zeman en 2021 (ponctuation non projective), 2022 (nominaux et verbes adverbiaux, interjections, copule en `AUX`) et 2026 ; corrections de Celano en 2023 ([commits](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/commits/dev)) [S].
- **Lemmes.** Convertis du manuel ; pas d'indice d'homographe ; lemmes à tiret et à accent grave signalés comme défauts ([issue #2](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/issues/2)) [S].
- **POS et morphologie.** `UPOS` calqué sur la première lettre du tag AGDT ; `XPOS` = tag AGDT à neuf positions, 869 valeurs distinctes (mesure UD 2.19 ; 847 selon [Riemenschneider & Frank 2023, Table 9](https://arxiv.org/abs/2305.13698) [S], sur une version antérieure) ; 33 paires trait-valeur ; pas de `PROPN`, pas de `PronType`.
- **Syntaxe.** 28 relations, un seul sous-type (`nsubj:outer`) ; pas de nœud vide ni de dépendances enrichies (mesure UD 2.19).
- **Licence et dépôt.** CC BY-NC-SA 2.5, différente de la licence du dépôt source ; [UD_Ancient_Greek-Perseus](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus).
- **État de maintenance.** Validité 0,01, 0 étoile en 2.19 ; données inchangées entre plusieurs releases, modifiées en 2.11, 2.13, 2.17 et 2.19 ; selon D. Zeman, une reconversion depuis la source n'est sans doute pas envisageable pour Perseus ([docs #958](https://github.com/UniversalDependencies/docs/issues/958)) [S].
- **Publications de référence.** Le README ne cite que Bamman & Crane 2011 et Celano, Crane & Almas 2014.

#### UD_Ancient_Greek-PROIEL

- **Équipe et dates.** Conversion automatique par D. Haug avec `proiel-cli` ; depuis UD 1.2 ; reconversion d'avril 2023 (`Hanne's new conversion rules`, `More work on coordination`, `Remove problem sentences`) ; corrections directes de D. Zeman de 2023 à novembre 2026 ([README](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/blob/master/README.md) ; [commits](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/commits/dev)) [S].
- **Textes et taille.** Nouveau Testament et sélection d'Hérodote, sans Sphrantzès. Mesure UD 2.19 : 17 082 phrases, 214 005 mots (train 15 016 / 187 039 ; dev 1 019 / 13 652 ; test 1 047 / 13 314), 9 398 lemmes distincts. Chiffres voisins publiés sur des versions antérieures : 17 081 phrases ([Kostkan et al. 2023, p. 129](https://aclanthology.org/2023.latechclfl-1.14.pdf)) [S] ; 213 999 tokens et 9 348 lemmes ([Riemenschneider & Frank 2023, Table 9](https://arxiv.org/abs/2305.13698)) [S].
- **Schéma et guidelines de référence.** Source PROIEL, release 20180408 selon le README (la documentation UD dit encore 20170214) ; la conversion n'est documentée que par le code et par l'issue [docs #192](https://github.com/UniversalDependencies/docs/issues/192) [S].
- **Lemmes.** Convertis ; numéro de variante déplacé dans `MISC` (`LId=`, 6 501 tokens) ; lemmes à lettres optionnelles entre parenthèses (mesure UD 2.19).
- **POS et morphologie.** 13 `UPOS` sur 17 (ni `PART`, ni `PUNCT`, ni `SYM`, ni `X`) ; `XPOS` = étiquette PROIEL à deux caractères, 23 valeurs (27 selon Riemenschneider & Frank) ; 45 paires trait-valeur ; la morphologie PROIEL à dix champs n'est pas reportée en `XPOS`.
- **Syntaxe.** 36 relations dont 8 sous-types ; aucune ponctuation ; aucun nœud vide ni dépendance enrichie en 2.19, alors que la source en contient.
- **Licence et dépôt.** CC BY-NC-SA 3.0 selon le README UD, alors que la source est en 4.0 depuis 2018 ; [UD_Ancient_Greek-PROIEL](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL).
- **État de maintenance.** Validité 0,01, 0 étoile en 2.19 ; reconvertible depuis la source selon D. Zeman ([docs #958](https://github.com/UniversalDependencies/docs/issues/958)) [S] ; depuis 2023 le treebank UD s'écarte de ce que produit le convertisseur (inférence des notes).
- **Publications de référence.** Aucun article sur la conversion ; Haug & Jøhndal 2008 et Eckhoff et al. 2018 pour la source.

#### UD_Ancient_Greek-PTNK

- **Équipe et dates.** D. G. Swanson, B. D. Bussert, F. M. Tyers ; dépôt créé le 19 décembre 2021 ; dans UD depuis la version 2.13 (15 novembre 2023) ; mises à jour 2.16 et 2.17 (2025) et commits de 2026 ([README](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK/blob/master/README.md)) [S].
- **Textes et taille.** Septante selon le Codex Alexandrinus : Genèse (1 491 phrases, 37 099 tokens) et Ruth (85 phrases, 2 400 tokens), soit 1 576 phrases, 39 499 tokens et 39 509 mots syntaxiques, environ 7 % de la Septante ([Swanson et al. 2024, Table 1](https://aclanthology.org/2024.lrec-main.1145.pdf)) [S]. L'écart de 10 entre tokens et mots correspond aux 10 tokens multi-mots (crases).
- **Schéma et guidelines de référence.** UD natif. Arbres initiaux projetés depuis le treebank hébreu parallèle par alignement de lemmes (Eflomal), réécritures systématiques dans Arborator-Grew, puis correction manuelle de toutes les phrases par l'un de deux éditeurs ([Swanson et al. 2024, §2–3](https://aclanthology.org/2024.lrec-main.1145.pdf)) [S].
- **Qualité.** Kappa entre projection et version finale : 0,580 (têtes), 0,503 (étiquettes) ; accord inter-annotateurs sur Ruth 2–4 : 0,868 (têtes), 0,813 (relations), ce qui conduit les auteurs à recommander de préciser les guidelines propres au grec ancien ([Swanson et al. 2024, §3–4](https://aclanthology.org/2024.lrec-main.1145.pdf)) [S].
- **Lemmes.** Repris du texte annoté de J. Barach (GreekDoc) ; aucun dictionnaire nommé [S].
- **POS et morphologie.** 15 `UPOS` ; pas de `XPOS` ; 57 paires trait-valeur, dont `PronType=Art`, `NumType`, `ExtPos` (mesure UD 2.19).
- **Syntaxe.** 40 relations dont 10 sous-types (`acl:relcl`, `advcl:relcl`, `cc:preconj`, `nmod:poss`, `obl:tmod`…) ; phrases = versets parfois fusionnés (25,07 mots par phrase).
- **Licence et dépôt.** CC BY-SA 4.0 ; [UD_Ancient_Greek-PTNK](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK).
- **État de maintenance.** Seul treebank valide (3,5 étoiles en 2.19) ; actif en 2026.
- **Publications de référence.** Swanson, Bussert & Tyers 2024 ; Swanson & Tyers 2022 pour l'hébreu.

### Ressources hors des trois ensembles précédents

#### Nouveau Testament en constituants (GBI, Lowfat, MACULA Greek)

- **Équipe et dates.** Arbres du Global Bible Initiative (balisage de 2014–2015) ; arbres Lowfat de J. Robie et M. Palmer (2014–2017) ; MACULA Greek de Clear Bible / Biblica (2022–2024) ([README Lowfat](https://github.com/biblicalhumanities/greek-new-testament/blob/master/syntax-trees/nestle1904-lowfat/README.md)) [A] ; ([licence MACULA](https://github.com/Clear-Bible/macula-greek/blob/main/LICENSE.md)) [S].
- **Textes et taille.** Nestle 1904 et SBLGNT ; tailles en tokens non relevées.
- **Schéma et guidelines de référence.** Constituants : éléments phrase, groupe de mots, mot ; classes de groupes (np, cl, pp, vp…) et rôles (s, v, vc, o, p, io, o2, adv) ; les mots portent un attribut `head` [A]. Arbres générés automatiquement puis corrigés à la main [A].
- **Lemmes ; POS et morphologie.** Analyse et lemmatisation d'U. Sandborg-Petersen pour Nestle 1904 ; conventions non décrites dans les sources lues. MACULA ajoute sens des mots, cadres sémantiques, référents et domaines Louw-Nida [S/A].
- **Syntaxe.** Aucune conversion publiée vers les dépendances ou vers UD n'a été trouvée ; la seule conversion documentée va dans l'autre sens, du NT PROIEL vers Lowfat (`proiel2lowfat.xquery`, couverture incomplète) ([README proiel-lowfat](https://github.com/biblicalhumanities/greek-new-testament/blob/master/syntax-trees/proiel-lowfat/README.md)) [S]. Pour l'hébreu, la même équipe que PTNK a dérivé des dépendances UD du treebank en constituants MACULA Hebrew ([README UD_Ancient_Hebrew-PTNK](https://github.com/UniversalDependencies/UD_Ancient_Hebrew-PTNK/blob/master/README.md)) [S].
- **Licence et dépôt.** Lowfat : CC BY-SA ; MACULA Greek : CC BY 4.0 ; [Clear-Bible/macula-greek](https://github.com/Clear-Bible/macula-greek). Le dépôt [biblicalhumanities/greek-new-testament](https://github.com/biblicalhumanities/greek-new-testament) se déclare obsolète [S].
- **État de maintenance.** MACULA Greek maintenu (dernier push le 24 septembre 2026) [S].
- **Publications de référence.** Robie 2017 [N] ; article d'A. Wu sur les treebanks GBI [N]. OpenText.org et Cascadia Syntax Graphs : aucune source primaire consultée.

#### DBBE, épigrammes byzantines (Gand)

- **Équipe et dates.** C. Swaelens, I. De Vos, E. Lefever ; publications de 2023 à 2025.
- **Textes et taille.** Database of Byzantine Book Epigrams : 12 192 « Occurrences » (transcriptions non normalisées) et 4 924 « Types » ; étalon-or de 10 000 tokens tirés des Occurrences ([Swaelens et al. 2024, §3](https://aclanthology.org/2024.lrec-main.899.pdf)) [S].
- **Schéma et guidelines de référence.** Guidelines AGDT, citées « Celano 2018 », pour rester complémentaire des ressources existantes ([Swaelens, De Vos & Lefever 2023, §3](https://aclanthology.org/2023.law-1.1.pdf)) [S].
- **Lemmes.** LSJ comme dictionnaire de référence ; étalon-or en forme attique (νοῦς, συντάσσω, mais βύβλος) et au degré positif ([Swaelens et al. 2024, §5](https://aclanthology.org/2024.lrec-main.899.pdf)) [S].
- **POS et morphologie.** Tag à neuf cases, plus de 1 200 étiquettes ; une étiquette ajoutée, `missing`, pour les lacunes ; adjectifs substantivés étiquetés noms, à l'inverse de la règle AGDT 2.0 ; accord inter-annotateurs (trois annotateurs, environ 1 000 tokens) : 92,72 % pour la partie du discours, 89,83 % pour l'analyse complète ([Swaelens, De Vos & Lefever 2023, §3](https://aclanthology.org/2023.law-1.1.pdf)) [S].
- **Syntaxe.** Aucune annotation syntaxique publiée.
- **Licence et dépôt ; maintenance.** Non documenté.
- **Publications de référence.** Swaelens, De Vos & Lefever 2023 (LAW et ALP), 2025 ; Swaelens et al. 2024 ; article de *Language Resources and Evaluation* non lu [N].

#### Diorisis (A. Vatri, B. McGillivray)

- **Équipe et dates.** Vatri & McGillivray 2018 [N].
- **Textes et taille.** 820 textes, 10 206 421 mots, d'Homère au Ve s. apr. J.-C. [N].
- **Schéma.** Corpus lemmatisé et étiqueté, sans syntaxe.
- **Lemmes ; POS.** Lemmatisation et étiquetage par TreeTagger, exactitude rapportée de 91 % ([Keersmaekers 2021, §2.2](https://aclanthology.org/2021.lchange-1.6.pdf)) [S, de seconde main] ; format des identifiants de lemmes et lexique source non documentés dans les notes.
- **Licence et dépôt.** CC BY 4.0 selon le [dépôt de Cambridge](https://www.repository.cam.ac.uk/handle/1810/286766), « non spécifiée » selon LINDAT [N].
- **Publications de référence.** Vatri & McGillivray 2018 et 2020 [N].

#### GREgORI (UCLouvain)

- **Équipe et dates.** B. Kindt ; présentation de 2018.
- **Textes et taille.** Lexique de 441 464 formes rattachées à 67 347 lemmes ([Kindt 2018, §1.1](https://jdmdh.episciences.org/4184)) [S].
- **Schéma.** Dictionnaires propres au format DELAF (Unitex) ; pas de treebank.
- **Lemmes.** Dictionnaire Automatique Grec ; la crase reçoit deux lemmes ; principes de formulation des lemmes exposés dans Kindt 2004, non consulté [N].
- **POS et morphologie.** Étiquettes du lemme avec sous-catégories et flexion ; mots invariables regroupés dans une super-classe sous-typée (particule, conjonction, négation), découpage différent d'AGDT et de PROIEL [S].
- **Syntaxe ; licence ; maintenance.** Non documenté.

#### LiGre Lemma Bank / Linking Greek (C. Swaelens, F. Mambrini, M. Passarotti)

- **Nature.** Ressource lexicale pivot, pas un treebank : banque de lemmes en RDF (OntoLex-Lemon, classe `Lemma` de LiLa), inspirée de l'architecture LiLa pour le latin ([Swaelens, Mambrini & Passarotti 2026](https://aclanthology.org/2026.lt4hala-1.10/)) [S].
- **Contenu.** 100 280 lemmes (41 173 noms, 28 827 adjectifs, 27 573 verbes, 2 509 adverbes…), peuplés à partir de l'Ancient Greek WordNet et du LSJ, parties du discours alignées sur UD après correction par règles des classes fermées ([ibid., Table 2, §3.2](https://aclanthology.org/2026.lt4hala-1.10/)) [S]. Ressources comparées : liste Morpheus 45 868 lemmes, LSJ 116 924, AGWN 112 513 (Table 1) [S].
- **Principe.** Approche descriptive qui conserve les formes canoniques concurrentes et la variation dialectale par des relations entre lemmes, plutôt que par normalisation [S].
- **Limites déclarées.** Liste issue de l'AGWN, en partie générée automatiquement et contenant des erreurs ; la plupart des noms propres ne sont pas distingués des noms communs ([README](https://github.com/ligre-lod/ligre_lemmabank)) [S].
- **Licence et dépôt.** Données CC BY-SA 4.0, code MIT ; DOI 10.5281/zenodo.24085996 ; dépôt créé le 17 août 2026, poussé le 17 décembre 2026 ; un premier corpus relié, PapyGreek [S].

#### Autres ressources signalées dans les notes

| Ressource | Ce que les notes en savent | Marque |
|---|---|---|
| DiGreC (Macleod, Anagnostopoulou, Mertyris & Sevdali 2021) | 3 385 phrases et 56 440 tokens d'après des notices secondaires ; rapport au schéma PROIEL non établi ; article inaccessible (403) | [N] |
| HamleDT, partie grecque | Source AGDT 1.2 harmonisée au style Prague puis Stanford ; HamleDT 3.0 publié le 18 août 2015 ; seul lien attesté avec UD : le commit transitoire d'octobre 2015 ([HamleDT](https://ufal.mff.cuni.cz/hamledt)) | [S] pour la date, [N] pour les articles |
| Inscriptions de Sicile (Dell'Oro & Celano 2019) | Proposition d'adapter AGDT 2.0 aux inscriptions dialectales, avec Arethusa ; travail en cours | [N] |
| I.Sicily / Crossreads (Oxford) | Projet de treebank d'inscriptions avec outil de conversion entre trois formalismes ; page hors ligne | [N] |
| Papyrus OpenText (Porter & O'Donnell 2010) | 45 lettres annotées, corpus non diffusé ([Keersmaekers 2020, §2.1](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)) | [S, de seconde main] |
| Collection parallèle TEITOK (Janssen, Jouravel & Lendvai 2026) | Texte grec du IVe s. apr. J.-C. reconstruit, analyses UD corrigées à la main ([LREC 2026](https://aclanthology.org/2026.lrec-1.120/)) | [A] |
| CEIPoM (Pitts 2022) | Ne contient pas de grec ; suit AGDT 2.0 avec écarts | [N] |

Aucun treebank syntaxique publié d'inscriptions grecques, de grec byzantin ou de dialectes n'a pu être confirmé.

## Tableaux de divergences

### Clés de sources utilisées dans les cellules

Pour garder les tableaux lisibles, chaque cellule renvoie à une clé courte. La marque de vérification est attachée à la clé, sauf mention contraire dans la cellule. « n. d. » = non documenté dans les notes de recherche.

| Clé | Source | Marque |
|---|---|---|
| BC08 | [Bamman & Crane 2008, guidelines AGDT 1.1](https://static.perseids.org/guidelines-syntactic-annotation-greek-1-1.pdf) | [S] |
| BMC09 | [Bamman, Mambrini & Crane 2009](https://static.perseus.tufts.edu/publications/tlt8.pdf) | [S] |
| C14 | [Celano 2014, guidelines AGDT 2.0](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md) (extraction partielle : 100 000 premiers caractères sur 228 763) | [A] |
| G21 | [Gorman 2021, Treebanking Tips](https://github.com/vgorman1/Greek-Dependency-Trees/blob/master/Treebanking%20Tips%20for%20Dependency%20Syntax.pdf) | [S] |
| PED | [README pedalion-trees](https://github.com/perseids-publications/pedalion-trees) | [A] |
| S25 | [Swaelens, De Vos & Lefever 2025, Table 1](https://aclanthology.org/2025.findings-acl.399.pdf) (exemple de données Pedalion) | [S] |
| PG | [Guidelines PapyGreek, 2018–2026](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit) | [S] |
| VH17 | [Vierros & Henriksson 2017](https://jdmdh.episciences.org/1385/pdf) | [S] |
| K20 | [Keersmaekers 2020, prépublication](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf) | [S] |
| K21 | [Keersmaekers 2021](https://aclanthology.org/2021.lchange-1.6.pdf) | [S] |
| KVH | [Keersmaekers & Van Hal 2024](https://doi.org/10.1017/S1351324923000384) | [S] |
| C24 | [Celano 2024, OGA](https://arxiv.org/abs/2404.00739) | [S] |
| C25 | [Celano 2025](https://aclanthology.org/2025.lm4dh-1.5.pdf) | [S] |
| SW23 | [Swaelens, De Vos & Lefever 2023, LAW](https://aclanthology.org/2023.law-1.1.pdf) | [S] |
| SW24 | [Swaelens et al. 2024](https://aclanthology.org/2024.lrec-main.899.pdf) | [S] |
| H10 | [Haug 2010, PROIEL Guidelines, version HTML](https://dev.syntacticus.org/annotation-guide) | [S] |
| HJ08 | [Haug & Jøhndal 2008](http://www.lrec-conf.org/proceedings/lrec2008/workshops/W22_Proceedings.pdf) | [S] |
| H09 | [Haug et al. 2009](https://aclanthology.org/2009.tal-2.2.pdf) | [S] |
| E18 | [Eckhoff et al. 2018, manuscrit accepté](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) | [S] |
| DG | [Syntacticus, Development guide](https://dev.syntacticus.org/development-guide) | [S] |
| LH10 | [Lee & Haug 2010](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf) | [S] |
| XML | Mesure PROIEL 20230428 sur [greek-nt.xml, hdt.xml, chron.xml](https://github.com/syntacticus/syntacticus-treebank-data/tree/master/proiel) | mesure |
| CLI | Code du convertisseur [proiel-cli](https://github.com/syntacticus/proiel-cli) (`conll-u.rb`, `conll-u/morphology.rb`, `conll-u/syntax.rb`) | [S] |
| M19 | Mesure UD 2.19 sur les dépôts [Perseus](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus), [PROIEL](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL), [PTNK](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK) | mesure |
| DOC | [Documentation UD du grec ancien](https://universaldependencies.org/grc/index.html) et pages liées | [S] |
| K23 | [Kostkan et al. 2023](https://aclanthology.org/2023.latechclfl-1.14.pdf) | [S] |
| SBT24 | [Swanson, Bussert & Tyers 2024](https://aclanthology.org/2024.lrec-main.1145.pdf) | [S] |
| I957, I958, I959, I960, I969 | Issues [#957](https://github.com/UniversalDependencies/docs/issues/957), [#958](https://github.com/UniversalDependencies/docs/issues/958), [#959](https://github.com/UniversalDependencies/docs/issues/959), [#960](https://github.com/UniversalDependencies/docs/issues/960), [#969](https://github.com/UniversalDependencies/docs/issues/969) du dépôt UD `docs` | [S] |
| VAL | Fichiers du validateur UD : [deprels.json](https://github.com/UniversalDependencies/tools/blob/master/data/deprels.json), [feats.json](https://github.com/UniversalDependencies/tools/blob/master/data/feats.json), [data.json](https://github.com/UniversalDependencies/tools/blob/master/data/data.json) | [S] |

Les colonnes « AGDT 1.x » et « AGDT 2.0 » décrivent ce que prescrivent les guidelines, non ce que contiennent les fichiers. La colonne « PROIEL natif » mêle les guidelines de 2010 et, quand elles se taisent, la pratique mesurée dans les fichiers XML. Les colonnes UD décrivent les données de la release 2.19.

### Tableau A. Lemmatisation, tokenisation et caractères

| Phénomène | AGDT 1.x | AGDT 2.0 | Variantes documentées (Gorman, Pedalion/GLAUx, PapyGreek, autres) | PROIEL natif | UD Perseus | UD PROIEL | UD PTNK |
|---|---|---|---|---|---|---|---|
| Référentiel de lemmes | Analyseur de Perseus (Morpheus) ; aucune règle écrite (BMC09 §2.2 ; [Bamman & Crane 2011, §6.1.2](https://static.perseus.tufts.edu/docs/latech.pdf) [S]) | LSJ comme référence, Morpheus comme outil à corriger (C14 §2) | Gorman : propositions d'Arethusa validées ou corrigées ([Gorman 2020, §3](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13) [A]). GLAUx : liste LSJ + contrainte Morpheus (K21 §2.4). PapyGreek : Morpheus, dictionnaire, Trismegistos People pour les noms (PG) | Paire (lemme, partie du discours) + `#n` (H09 §2.2.1 ; DG). NT : Strong et Friberg via MorphGNT (HJ08 §2). Hérodote, Sphrantzès : n. d. | Converti de la source AGDT ([README](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/blob/master/README.md) [S]) | Converti de la source PROIEL ([README](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/blob/master/README.md) [S]) | Lemmes du texte GreekDoc de J. Barach ; dictionnaire non nommé (SBT24 §2) |
| Crase | n. d. (aucune section sur la tokenisation, BC08) | n. d. (absence constatée sur la partie extraite de C14) | Sematia/PapyGreek : tokenisation d'Arethusa (VH17 §2.3.4). Keersmaekers : non scindée, étiquetée comme le mot au contenu sémantique le plus fort (K20 n. 13). OGA : repérée par la coronis, cas difficiles non traités (C24 §4.2). Jeu de Celano 2025 : laissée intacte (C25 §3.1). GREgORI : deux lemmes ([Kindt 2018, §1.1](https://jdmdh.episciences.org/4184) [S]) | Scindée en tokens syntaxiques (H10 §4) ; formes pleines restaurées (καὶ + ἐγώ ; τῷ + αὐτῷ), graphie de crase non conservée (XML) | Un seul token, lemmatisé sur le second élément (κἀγὼ → ἐγώ, 13 occ. ; environ 385 formes) ; καί ou l'article disparaît de l'analyse (M19) | Aucune forme de crase : résolue en amont (M19) | 10 tokens multi-mots (κἀγὼ → καί `cc` + ἐγώ) (M19) |
| Élision et caractère d'apostrophe | n. d. | n. d. | OGA et jeu de Celano 2025 : tous les caractères d'apostrophe unifiés en U+02BC, environ 50 000 dans le jeu de 2025 (C24 §4.1 ; C25 §3.1) | Forme élidée conservée avec U+2019, lemme en forme pleine ; 1 150 formes (NT), 711 (Hérodote), 263 (Sphrantzès) (XML) | U+0313 collé à la consonne, 12 074 formes (M19) ; défaut attribué à la conversion du Beta Code (K23 §2.1), signalé depuis 2021 ([issue #2](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/issues/2) [S]) ; la documentation le présente comme la convention (DOC, page PUNCT) | U+2019, 1 841 formes (M19) | U+1FBF, 258 formes (M19) |
| Mots soudés et clitiques (οὐδέ, εἴτε, μέντοι, enclitiques) | n. d. | n. d. | Jeu de Celano 2025 : οὐδέ et εἴτε scindés en deux tokens (C25 §3.1). Keersmaekers : μέντοι un seul mot (K20 n. 13) | Clitiques = tokens séparés ordinaires (E18 §4.2) ; aucun token fusionné ; tokens sans espace suivante : 9 (NT), 70 (Hérodote), 41 (Sphrantzès) (XML) | Règle générale de la documentation : ἄν, τοι et les négations ne sont jamais scindés des mots auxquels ils sont soudés (DOC) ; pratique par treebank non mesurée | idem | idem |
| Segmentation en phrases | n. d. | n. d. | n. d. | Automatique d'après la ponctuation de l'éditeur, préférence pour des phrases courtes, discours direct séparé (H10 §3) ; les auteurs jugent le choix souvent arbitraire (HJ08 §2) | Ponctuation éditoriale (DOC) | Segmentation PROIEL (DOC) | Versets, parfois fusionnés ([commits PTNK](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK/commits/dev) [S]) |
| Homographes | n. d. (lemmes Morpheus, numéros compris selon l'inférence des notes) | Supprimer les numéros accolés par Morpheus (C14 §2.5) | n. d. | `lemme#n` à partie du discours identique ; homonymes posés libéralement (E18 §5) ; εἰμί#1 / εἶμι#2, δέω#1/#2, καί (conjonction) / καί#1 (adverbe) (XML) | Aucun indice (`MISC` ne contient que `SpaceAfter`) (M19) | Indice déplacé dans `MISC` : `LId=` sur 6 501 tokens (M19) | n. d. |
| Verbes supplétifs | n. d. | n. d. | Pedalion : εἶπε → λέγω (S25) | n. d. (non relevé sur les XML) | εἶπεν → εἶπον ; εἶδεν → εἶδον ; οἶδα → οἶδα (25) ou εἴδω (8) (M19) | εἶπεν → λέγω (593) ; εἶδεν → ὁράω ; οἶδα (M19) | εἶπεν → εἶπον (459) ; εἶδεν → ὁράω mais ἰδών → εἴδω ; οἶδα → εἴδω (M19) |
| Comparatifs et superlatifs | n. d. | Adjectifs lemmatisés comme dans le LSJ ; cas de πρότερος sans positif (C14) | PapyGreek : positif de préférence, entrée de dictionnaire admise (κρείσσων, πλείων) (PG). DBBE : toujours le positif (SW24 §5.4) | Lemme du positif + champ degré (ἰσχυρότερος → ἰσχυρός ; πλεῖον → πολύς ; προτέρους → πρῶτος) ; exception μᾶλλον (XML) | Irréguliers sous leur propre forme (ἀμείνων, πλείων, ἥσσων, κερδίων), mais θᾶσσον → ταχύς, μεῖζον → μέγας ; μᾶλλον (65) et μάλα (13) (M19) | Positif (ἀγαθός, πολύς, μέγας, νέος), sauf ἥσσων et κερδίων (M19) | Forme de degré comme lemme (νεώτερος, μείζων, βέλτιστος) (M19) |
| Adverbes dérivés d'adjectifs | n. d. | Lemme = adjectif correspondant (C14 §2.6 ; contexte à relire) | Gorman : lemme de l'adjectif, étiquette adverbe (G21). PapyGreek : adjectif ou pronom au masculin singulier, y compris pour les neutres adverbiaux (PG) | n. d. | καλῶς → καλός (M19) | καλῶς → καλῶς (M19) | καλῶς → καλῶς (M19) |
| Pronoms personnels pluriels | n. d. | n. d. | PapyGreek : ἐγώ et σύ pour le singulier et le pluriel (PG) | n. d. | ἡμεῖς → ἐγώ ; ὑμῖν → σύ (M19) | ἡμεῖς, ὑμεῖς (M19) | ἡμεῖς, ὑμεῖς ; ἐμοῦ → ἐμός (57) (M19) |
| Noms propres (forme du lemme) | n. d. | n. d. (aucune règle trouvée) | PapyGreek : noms non grecs d'après Trismegistos People, sans accent ; mois égyptiens sans accent, règle appliquée de façon non systématique (PG) | Lemme à majuscule ; lettres optionnelles entre parenthèses, type Ἰωάν(ν)ης (XML ; K23 §2.1) | 12 414 tokens à lemme capitalisé ; Ἀθηναῖος et Ἀθήναιος coexistent (M19) | 12 695 tokens à lemme capitalisé (M19) | 2 702 (M19) |
| Variantes dialectales et phonologiques | n. d. | n. d. | DBBE : forme attique (νοῦς, συντάσσω), mais βύβλος (SW24 §5). GLAUx : forme LSJ/Morpheus (K21 §2.4). LiGre : variantes reliées, non normalisées ([Swaelens, Mambrini & Passarotti 2026, §3.2](https://aclanthology.org/2026.lt4hala-1.10/) [S]) | Formes ioniennes d'Hérodote ramenées à un lemme de type attique (ἀπικομένους → ἀφικνέομαι ; σμικρά → μικρός) (XML) | ἐγένετο → γίγνομαι ; οὕτως → οὕτως (M19) | γίγνομαι ; οὕτω(ς) (427) (M19) | γίνομαι ; οὕτω (M19) |
| Graphie des lemmes | n. d. | n. d. | n. d. | n. d. | Tiret entre préverbe et radical (125 tokens) ; accent grave (119) ; lemmes fautifs de mots-outils (ὀ, δε, είμί, `??`) (M19 ; K23 §2.1) | Parenthèses (588 tokens) ; accent grave (980, dont τὶς 743 et ἰδοὺ 198) (M19) | Accent grave (7) ; lemmes δέκ᾿ (27) et σέ (112) restants (M19 ; [issue #1](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK/issues/1) [S]) |
| Normalisation Unicode | n. d. | n. d. | GLAUx : NFD ([dépôt](https://github.com/alekkeersmaekers/glaux) [A]). OGA : NFC (C24 §4.1). Écart tonos/oxia entre sorties d'outils ([Swaelens, De Vos & Lefever 2023, ALP, §4](https://aclanthology.org/2023.alp-1.13.pdf) [S]) | n. d. | NFC (M19) | NFC (M19) | NFC (M19) |
| Ponctuation comme token | Annotée (`AuxX`, `AuxG`, `AuxK`) (BC08 §3.10) | Annotée (C14 §3) | Leuven fusionne les trois étiquettes en une pour l'analyse automatique (KVH §4) [A] | Hors de l'arbre, par choix théorique (DG) | 24 963 `PUNCT` (M19) | Aucun `PUNCT` (M19) | 4 873 `PUNCT` (M19) |
| Formes transmises et régularisées, lacunes | sans objet | sans objet | PapyGreek : attributs `_orig` et `_reg` ; éléments factices de Sematia pour abréviation, supplément, omission, lacune (VH17 §2). Leuven : forme choisie selon la tâche, token factice pour les lacunes (K20 §4.1 ; KVH). DBBE : étiquette `missing` (SW23 §3) | sans objet | sans objet | sans objet | sans objet |

Deux remarques. La documentation UD affirme qu'il n'y a ni token multi-mots ni mots à espaces et que la crase est résolue dans trois cas (article, pronom ou καί + mot) : cela ne décrit ni Perseus (non résolue) ni PTNK (tokens multi-mots) (DOC ; M19). Eckhoff et al. écrivent qu'il n'y a pas de différence de tokenisation entre PROIEL et l'AGDT (E18 §9) ; les crases restaurées côté PROIEL invitent à tester cette affirmation sur les données (inférence des notes).

### Tableau B. Parties du discours et traits morphologiques

| Phénomène | AGDT 1.x | AGDT 2.0 | Variantes documentées | PROIEL natif | UD Perseus | UD PROIEL | UD PTNK |
|---|---|---|---|---|---|---|---|
| Format de l'étiquette | Code à 9 positions issu de Morpheus (BMC09 §2.2) | Chaîne de 9 caractères ; 11 catégories annoncées, 13 valeurs relevées en position 1 : n, v, a, d, l, g, c, r, p, m, i, u, x (C14 §2 ; présence de `g` à contrôler) | PapyGreek : la clé liste aussi `t` (participe) et `e` (exclamation) ([clé POSTAG](https://docs.google.com/document/d/1hzrAkSwhTcHVBnJSOJ28j6PP1vPP9MiQo5Zj989dttc/edit?usp=sharing) [S]). DBBE : plus de 1 200 étiquettes (SW23 §3) | Partie du discours à 2 caractères (27 étiquettes, 23 employées en grec) + étiquette à 10 champs (E18 §6 ; XML) | `XPOS` = tag AGDT, 869 valeurs (M19) | `XPOS` = étiquette PROIEL à 2 caractères, 23 valeurs ; morphologie à 10 champs non reportée (M19) | Pas de `XPOS` (M19) |
| Particules (δέ, μέν, γάρ, ἄν, γε…) | Catégorie morphologique à part pour les mots-outils invariables (BC08 §4.3) | Adverbes de phrase étiquetés adverbes ; δέ et ἀλλά toujours conjonctions (C14 §2.6, §4.1.12.1) | Pedalion : δέ étiqueté adverbe dans l'exemple (S25) ; étiquette expérimentale `b` (PED). PapyGreek : δέ et καί conjonctions s'ils coordonnent, adverbes sinon (PG). GLAUx : pas de classe « particule » dans la liste des classes (K21 §2.4) ; Keersmaekers 2020 en garde une (K20 n. 21) | Pas de catégorie : fusion délibérée avec l'adverbe (HJ08 §2) ; δέ, μέν, γάρ, οὐ, ἄν, γε, οὖν tous `Df` (XML) | `PART` 13 627, calque de la lettre `g` ; 96 types ; δέ reçoit quatre analyses (M19 ; DOC) | Aucun `PART` ; `ADV` avec relation `discourse` par la liste `PARTICLE_LEMMATA` (45 lemmes) (CLI ; M19) | `PART` 70 (9 types) ; δέ `CCONJ`, γάρ `SCONJ` (M19) |
| Conjonctions de coordination et de subordination | n. d. | Une classe `c` ; conjonctions inférentielles, causales et certaines adversatives (μέντοι) traitées comme adverbes (C14 §2.8) | n. d. | `C-` : liste fermée de dix (ἀλλά, εἴτε, ἤ, ἤτοι, καί, μηδέ, μήτε, οὐδέ, οὔτε, τέ) (H10 §11) ; `G-` pour les subordonnants, que les guidelines disent souvent mal étiquetés (H10 §17.7) | `c` → `CCONJ` (6 695) ou `SCONJ` (2 299), répartition non documentée ; ἐπεί `CCONJ` avec `mark` (302) (M19) | `C-` → `CCONJ`, `G-` → `SCONJ` (CLI) | `CCONJ` 4 312, `SCONJ` 515 (M19) |
| Article | Déterminant, étiquette `l` (BC08 §3.4) | Un seul article ; les mêmes formes employées comme pronoms sont à réétiqueter à la main ; τις indéfini = pronom (C14 §2.1) | PapyGreek : article sans nom (ὁ μέν… ὁ δέ, οἱ ἀμφί τινα) étiqueté pronom, lemme ὁ (PG) | `S-` ; article employé seul = pronom (H10 §13.2) ; lemme ὁ : NT `S-` 18 744, `Pp` 294 ; Hérodote `S-` 9 986, `Pp` 481, `Pr` 606 (XML) | ὁ `DET` 11 811, sans `PronType` ni `Definite` ; ὁ `PRON` 2 252 (M19) | ὁ `DET` 28 443 avec `Definite=Def` et `PronType=Dem` ; ὁ `PRON` 1 390 (M19 ; CLI) | ὁ `DET` 5 157 avec `Definite=Def` et `PronType=Art` (M19) |
| Autres déterminants (démonstratifs, possessifs, quantifieurs) | n. d. | n. d. | n. d. | `Pd`, `Ps`, `Px` ; πᾶς = `Px` ; ἄλλος = `A-` ou `Px` (XML) | `DET` presque réservé à l'article (6 lemmes) ; démonstratifs et quantifieurs adnominaux `ADJ` ou `PRON` rattachés en `nmod` (οὗτος 317, πᾶς 547) (M19) | 24 lemmes `DET` (πᾶς 1 089, οὗτος 1 053, αὐτός 371…) ; `Pd` et `Px` répartis entre `PRON` et `DET` selon la fonction (M19) | `DET` = article seul ; démonstratifs adnominaux `PRON` avec relation `det` ; πᾶς `ADJ` `amod` (276) (M19) |
| Pronoms | Une classe `p` | Une classe `p` ; Morpheus propose à tort « adjectif » pour certains pronoms ; notations `.R` et `.I` pour relatifs et interrogatifs (C14 §2.3 ; portée à contrôler) | PapyGreek : `.R` et `.I` non appliquées (PG). Keersmaekers 2020 : pronoms subdivisés en cinq classes (K20 n. 18) | Dix sous-types (`Pp`, `Pk`, `Ps`, `Pt`, `Pd`, `Px`, `Pi`, `Pr`, `Pc`, `Py`) ; αὐτός `Pp` ou `Pd` selon le sens, choix que les guidelines disent subjectif (H10 §15.1) ; NT `Pp` 5 219 / `Pd` 160 (XML) | Pas de `PronType` ; `Person` le plus souvent absent des pronoms personnels (2 693 sur 3 063) (M19) | `PronType` Dem, Prs, Rel, Int, Rcp ; `Poss`, `Reflex` (M19) | `PronType` Art, Prs, Dem, Rel, Int, Ind, Rcp (M19) |
| Participes et infinitifs | Verbe, mode `p` ou `n` (BMC09) | Verbe, mode `p` ou `n` ; le participe reçoit genre et cas (C14 §2.5) | Keersmaekers 2020 : classes à part (K20 n. 18). PapyGreek : `t` dans la clé | `V-`, mode `p` ; lemme du verbe (XML) | `VERB`/`AUX` avec `VerbForm=Part` (10 151 + 372) (M19) | idem (11 548 + 569) (M19) | idem (615 + 18) (M19) |
| Noms propres | n. d. (pas de distinction dans le tag) | n. d. | LiGre : distinction non systématique (limite déclarée) | `Ne` ; ethniques flottants (Μῆδοι `Nb`) (XML) | Aucun `PROPN` : Ζεύς `NOUN` 448, Ἕκτωρ `NOUN` 309 (M19 ; K23 §2.1) | `PROPN` 8 857 ; ethniques `NOUN` (Πέρσης) ou `ADJ` (Ἀθηναῖος) (M19) | `PROPN` 2 702 (M19) |
| Numéraux | n. d. | Deux lectures des notes, à départager à la source : étiquette « numéral » pour adjectifs, noms et adverbes numéraux, ou cardinaux et ordinaux étiquetés comme l'adjectif (C14 §2.9) ; selon Celano, `m` sans distinction cardinal/ordinal, avec incohérences (I957) | Gorman : adjectif, sauf chiffre (G21). PapyGreek : numéral pour cardinaux et ordinaux ; chiffre lemmatisé par la lettre (PG) | `Ma` cardinal, `Mo` ordinal ; πρῶτος = `Mo` (XML) | `NUM` 230 ; εἷς jamais `NUM` (M19) | `NUM` 1 639 ; ordinaux `ADJ` (575) (M19 ; CLI) | `NUM` 492, ordinaux compris (`NumType=Ord` 62), contre la documentation (M19 ; DOC, page NUM) |
| Adjectif substantivé | n. d. | Reste adjectif sauf entrée de dictionnaire propre (C14 §2.2) | DBBE : étiqueté nom (SW23 §3) | n. d. pour l'étiquette ; reçoit directement la relation nominale (H10 §8) | LSJ en cas de doute, selon la page NOUN (DOC) | idem | idem |
| Voix | Valeurs de Morpheus | a, p, m, e (médio-passif) ; annotation strictement morphologique (C14 §2.5) | Keersmaekers 2020 : « médio-passif » renommé « moyen » (K20 n. 18) | a, m, p, e (moyen ou passif) (E18 §6) | `m` (3 428) et `e` (6 479) → `Voice=Mid` ; `p` → `Pass` (1 425) ; γέγραπται = `Mid` (M19) | `Act` 30 470, `Mid` 7 957, `Pass` 5 140, `Mid,Pass` 31 ; γέγραπται = `Pass` (M19) | `Act` 4 511, `Mid` 641, `Pass` 430, `Mid,Pass` 273 (M19) |
| Temps et aspect | p, i, r, l, t, f, a | idem (C14 §2) | n. d. | p, i, r, s (résultatif), a, u, l, f, t, x (E18 §6) | Aoriste = `Tense=Past` seul (14 560) ; imparfait = `Aspect=Imp` + `Tense=Past` (5 308) ; parfait = `Aspect=Perf` + `Tense=Past` (2 143) ; plus-que-parfait = `Tense=Pqp` (400) (M19) | Aoriste et parfait reçoivent tous deux `Tense=Past` + `Aspect=Perf` (19 056) : indistincts, et l'information n'est pas non plus en `XPOS` (CLI ; M19) | Aoriste indicatif = `Aspect=Perf` + `Tense=Past` (3 452) ; parfait = `Aspect=Perf` + `Tense=Pres` (121) ; présent = `Aspect=Imp` + `Tense=Pres` (604) ou `Tense=Pres` (328) ; futur = `Aspect=Imp` + `Tense=Fut` (454) (M19 ; I969) |
| Mode et finitude | Mode : i, s, o, n, m, p | idem | n. d. | Champ unique « mode et finitude » : i, s, m, o, n, p, d, g… (E18 §6) | `VerbForm` Fin, Inf, Part (M19) | Fin, Inf, Part, `Gdv` (10) (M19) | Fin, Inf, Part (M19) |
| Genre, cas et sous-spécification | Valeurs simples | Valeurs simples (m, f, n) | PapyGreek : genre des pronoms de 2e personne à marquer s'il est déterminable (PG). Jeu GLAUx : pronoms de 1re et 2e personnes jamais genrés ([Keersmaekers & Mercelis 2024, n. 5](https://aclanthology.org/2024.ml4al-1.17.pdf) [S]) | Super-valeurs : genre o, p, q, r ; cas combinés (HJ08 §2 ; DG) | Aucune valeur multiple ; `Gender` annoté sur ἐγώ et σύ (M19) | `Gender=Fem,Masc` 2 373, `Masc,Neut` 2 837 (M19) | `Case=Acc,Nom` 723, `Gender=Masc,Neut` 1 596 ; pas de genre sur les pronoms personnels (M19) |
| Degré | c, s | c, s (C14 §2) | n. d. | p, c, s (E18 §6) | `Cmp` 449, `Sup` 390, pas de `Pos` (M19) | `Pos` 10 793, `Cmp` 715, `Sup` 515 (M19) | `Cmp` 73, `Sup` 11 (M19) |
| Duel et locatif | Nombre d ; cas l | idem | DBBE : duel prévu (SW23) | n. d. | `Number=Dual` 759 ; `Case=Loc` 1 (M19) | absents (M19) | absents (M19) |
| Négation | n. d. | Opérateurs logiques adverbes (C14 §3.18) | n. d. | οὐ = `Df` (XML) | οὐ `ADV`, sans `Polarity` ; μή réparti entre `ADV` 250, `PART` 201 et `CCONJ` 234 (M19) | `Polarity=Neg` 3 638, par la liste `NEGATION_LEMMATA` (22 lemmes) (CLI ; M19) | `Polarity=Neg` 369 (M19) |
| εἰμί et auxiliaires | n. d. | n. d. | Gorman : εἰμί omis avec adjectif verbal étiqueté `AuxV` (G21) | Verbe `V-` ; statut d'auxiliaire réglé en syntaxe (H10 §15.2) | `AUX` seulement comme copule (1 863) ; 13 εἰμί `VERB` ; ἔχω `AUX` 11 (M19) | Tout εἰμί est `AUX`, même tête de proposition (`root` 252) (M19 ; CLI) | Tout εἰμί est `AUX` (535, dont `root` 8) (M19) |
| Interjections, mots étrangers, nœuds elliptiques | `i` | `i` ; `x` réservé aux nœuds elliptiques (C14 §2) | DBBE : « exclamation » en plus d'« interjection » (SW23, Table 1) | `I-` ; `F-` pour les mots étrangers translittérés (XML) | `INTJ` 424 ; `X` 32 (M19) | `INTJ` 552 (M19) | `INTJ` 100 (M19) |

Une table de correspondance publiée entre les étiquettes AGDT et PROIEL n'a pas été trouvée ; les correspondances effectives vers UD sont dans le code de `proiel-cli` (table `POS_MAP`) et, pour Perseus, se déduisent du croisement `XPOS` × `UPOS` (constat des notes).

### Tableau C. Syntaxe

| Phénomène | AGDT 1.x | AGDT 2.0 | Variantes documentées | PROIEL natif | UD Perseus | UD PROIEL | UD PTNK |
|---|---|---|---|---|---|---|---|
| Cadre | Couche analytique du PDT via le Latin Dependency Treebank et Pinkster (BC08 §1) | PDT 2.0 révisé + couche sémantique d'après Smyth (C14 §1) | Gorman : 1.1 + Pinkster ([Gorman 2020, §2](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.13) [A]). PapyGreek : 2.0, chapitres 1 à 3 (PG) | Dépendances enrichies d'arêtes secondaires, inspiration LFG (H10 §1) | UD, par conversion | UD, par conversion | UD natif |
| Coordination | Coordonnant tête ; conjoints suffixés `_CO` ; plusieurs coordonnants : le dernier est tête, les autres en `AuxY` ou `AuxX` (BC08 §3.9.1) | Idem ; dernier corrélatif `COORD`, précédents `AuxY` (C14 §3.9) | Gorman : tout rattaché au dernier coordonnant (G21). PapyGreek : μέν dépend de δέ en `AuxY` (PG). Format d'analyse de Leuven : premier conjoint tête, `_CO` supprimé (KVH §4.2). Jeu de Celano 2025 : `_CO` supprimé (C25 §3.1) | Conjonction tête, qui hérite la relation des conjoints ; première conjonction tête, les autres en `aux` ; toute coordination de verbes est une coordination de phrases ; μέν… δέ = asyndète à conjonction vide (H10 §11, §15.6) | `cc` rattaché à un élément précédent (καί : 3 666 sur 3 770) : style UD v1 (M19) | `cc` rattaché à un élément suivant (καί : 10 817 sur 10 880) (M19) | idem (3 245 sur 3 245) ; `cc:preconj` 25 (M19) |
| Modificateurs et arguments partagés | n. d. | n. d. (rien trouvé dans la partie extraite) | AGDT : rattachés au coordonnant, selon KVH §4.2. PapyGreek : au coordonnant, sans `_CO`, les annotations anciennes pouvant en porter (PG). Leuven : au premier conjoint, d'où une perte de portée (KVH §4.4) | Arguments partagés marqués par arête secondaire (H10 §11.2) | n. d. par mesure ; style UD : premier conjoint (KVH, Table 4) | idem | idem |
| Ellipse et nœuds vides | Étiquette composite conservant le chemin jusqu'à la tête du mot élidé (type `OBJ_ExD0_PRED_CO`) ; pas de nœud vide (BC08 §4.1) | Nœuds elliptiques, étiquette `x` ; par défaut pas de nœud pour l'antécédent omis d'une relative (C14 §2, §4.1.8.4) | Données : 12 970 tokens elliptiques sur 907 104 (KVH §3.2) ; styles variés, forme du nœud parfois précisée, parfois non (C25 §3.1). Leuven : nœuds supprimés, étiquettes composites. Celano 2025 : nœuds déplacés en fin de phrase et codés `[0]`, `[1]` | Nœuds vides réservés aux verbes et conjonctions absents ; copule vide ; gapping (H10 §12, §16.6) ; NT : V 1 794, C 282, P 6 331 (XML) | Aucun nœud vide ; `orphan` 2 (M19) | Aucun nœud vide en 2.19 ; `orphan` 1 107 ; le code qualifie lui-même de provisoire son traitement des nœuds restants (CLI ; M19) | Aucun nœud vide ; `orphan` 45 (M19) |
| Prépositions | Tête « pont » avec `AuxP` ; le complément porte la relation (BC08 §3.9) | `AuxP` toujours (C14 §2.7, §3.12) | n. d. | Tête du syntagme, porteuse de la relation ; complément en `obl` sous elle (H10 §9.1 ; LH10, Table 3 ; E18 §9). **KVH §4.1 affirme le contraire** (préposition dépendante) | Dépendante, `case` 10 683 (M19) | `case` 15 529 ; inversion faite par le convertisseur (CLI ; M19) | `case` 2 705 (M19) |
| Subordonnants | Tête « pont » avec `AuxC` (BC08 §3.9) | `AuxC`, pour les seules conjonctions de subordination (C14 §3.13) | PapyGreek : ἐπεί écrit ἐπί annoté comme conjonction, `AuxC` (PG) | Le subordonnant porte la relation de la proposition ; le verbe en dépend par `pred` (H10 §5) | `mark` 2 810 (M19) | `mark` 4 299 ; subordonnant rétrogradé par le convertisseur (CLI ; M19) | `mark` 546 (M19) |
| Apposition | La virgule est tête avec `APOS` ; les deux termes portent leur fonction + `_AP` (BC08 §3.9.2) | Par défaut l'apposé dépend du nom avec `APOS` ; le style 1.0 reste possible s'il est déclaré (C14 §3.10) | PapyGreek : restrictive = `ATR`, non restrictive = `APOS` (PG). Gorman : prolepse passée du double `OBJ` à `APOS` (G21). Celano 2025 : `_AP` supprimé. Tête des appositions : 15 des 130 incohérences relevées (KVH §5.2) | `apos` non restrictif, `atr` restrictif (H10 §9.1) ; confusion `ATR`/`APOS` fréquente en conversion (LH10 §5.1) | `appos` 375 (M19) | `appos` 2 076 ; `apos` → `appos`, `flat:name`, `acl`, `parataxis` (CLI ; M19) | `appos` 545 (M19) |
| Participe prédicatif et prédicat second | `ATV` sur le nom, `AtvV` sur le verbe si le nom est implicite ; participe circonstanciel `ADV` sur le verbe (BC08 §3.5.4, §3.6) | Par défaut `ADV` rattaché au verbe ; style 1.0 possible s'il est déclaré (C14 §3.6) | Gorman : `ATV`/`AtvV` maintenus et étendus d'après Pinkster (G21) | `xadv` sur le verbe, avec arête secondaire vers le sujet (H10 §10.9.2) ; adjectif en position prédicative : `xadv` aussi (H10 §13.1). Selon E18 §9, c'est la différence d'attachement résiduelle avec l'AGDT | Participes : `advcl` 6 569, `xcomp` 1 060 ; `ADJ` en `xcomp` 1 967 (M19) | `xadv` → `advcl`, `xcomp` ou `advmod` (CLI) ; participes `advcl` 6 710 (M19) | Participes `advcl` 339 (M19) |
| Arêtes secondaires | Aucune (tête unique) | Aucune | n. d. | `xsub`, arguments partagés, `pid` ; NT : `xsub` 7 992, `sub` 1 401, `pid` 340 (XML) | Colonne `DEPS` vide (M19) | `DEPS` vide ; le convertisseur n'exporte aucune arête secondaire (CLI ; M19) | `DEPS` vide (M19) |
| Relatives | Verbe de la relative en `ATR` sur l'antécédent ; sans antécédent, fonction de la relative entière (BC08 §4.2) | Relative substantivée sans nœud elliptique par défaut ; alternative à déclarer (C14 §3.2, §4.1.8.4) | n. d. | Verbe dépendant de l'antécédent par `atr` (restrictive) ou `apos` (non restrictive) ; le relatif n'est jamais tête (H10 §10.4) | Verbe : `acl` 816, `root` 151, `ccomp` 107, `advcl` 93 ; pas d'`acl:relcl` (M19) | `acl` 805, `root` 123, `obj` 115, `advcl` 79, `nsubj` 75, `dislocated` 58 ; pas d'`acl:relcl` (M19) | `acl:relcl` 142, `advcl:relcl` 35 (M19) |
| Infinitif articulaire | Aucune section (BC08) | Étiquettes du nom ; article en `ATR` (C14 §2.5, §4.1.11.3) | Gorman : article `ATR`, infinitif traité comme nom (G21) | Article dépendant de l'infinitif par `aux` ; l'infinitif articulaire peut être sujet, objet, oblique (H10 §13.4) | 147 cas : `obl` 46, `csubj` 28, `xcomp` 25, `acl` 14 (M19, heuristique) | 301 cas : `advcl` 91, `obl` 73, `xcomp` 34, `nsubj` 20 (M19, heuristique) | 132 cas : `obl` 107 ; `Outer=Yes` en `MISC` (245) (M19 ; I960) |
| AcI et infinitifs compléments | Infinitif tête, `OBJ` du verbe introducteur ; sujet à l'accusatif en `SBJ` (BC08 §4.5) | Infinitifs de but, de résultat, temporels en `ADV` (C14 §4.1.11.4) ; reste n. d. | Gorman : dans un long discours indirect, infinitifs rattachés comme `PRED` (G21) | `comp` pour l'AcI, `xobj` avec arête secondaire pour l'infinitif contrôlé (H10 §10.6, §10.9.1) | 844 cas : `ccomp` 565, `csubj` 128 (M19, heuristique) | 1 117 cas : `ccomp` 619, `root` 151, `advcl` 148 (M19, heuristique) | 67 cas, dont 59 `obl` (M19, heuristique) |
| Génitif absolu | Nom `SBJ` du participe, participe `ADV` du verbe principal (BC08 §4.4) | Idem (C14 §4.1.9) | n. d. | Participe tête, relié par `adv` ; verbe vide si le prédicat n'est pas verbal (H10 §10.7) | 590 cas, `advcl` 542 (M19, heuristique) | 643 cas, `advcl` 595 (M19, heuristique) | 22 cas, dont 13 `acl:relcl` (M19, heuristique) |
| Possesseurs et génitifs adnominaux | `ATR` (génitifs possessifs, objectifs, partitifs) (BC08 §3.4) | n. d. | PapyGreek : patronyme au génitif sans token artificiel (PG) | `atr`, `part` (partitif), `narg` (argument du nom) (H10 §9.1) | Génitif pronominal en `nmod` (αὐτός 246) (M19) | Génitif pronominal en `det` (αὐτός 1 582, ἐγώ 518) (CLI ; M19) | `nmod:poss` 2 856 (M19) |
| Adjectif épithète | `ATR` (BC08 §3.4) | `ATR` | n. d. | `atr` | `ADJ` en `nmod` 11 583, en `amod` 1 212 (M19) | `amod` 3 587, `nmod` 835 (M19) | `amod` 512, `nmod` 13 (M19) |
| Objet, objet indirect, obliques | `OBJ` large : compléments obligatoires, objets indirects, agents du passif, mouvement vers (BC08 §3.3.6–3.3.8) | `OBJ` = argument sélectionné par le verbe, l'adjectif ou l'adverbe ; `ADV` = modification optionnelle (C14 §3.3, §3.5) | Gorman : deux `OBJ` au plus (G21). PapyGreek : agent en `OBJ` ; περί + génitif en `OBJ` avec les verbes d'écriture (PG). Harrington : rôles sémantiques (KVH §4.1) | `obj` réservé aux arguments passivables ; `obl` pour les autres ; `ag` pour l'agent (H09 §4.2.1 ; HJ08 n. 4) | `iobj` 1 450 (tous datifs) ; pas d'`obl:arg` (M19) | Jamais `iobj` ; `obl:arg` 6 016 ; `obl:agent` 478 (M19) | `iobj` 918 ; `obl:arg` 2 (M19) |
| Passif | Agent en `OBJ` (BC08 §3.3.8) | n. d. | PapyGreek : sujet grammatical `SBJ`, agent `OBJ` (PG) | `sub` ; `ag` | Ni `nsubj:pass` ni `obl:agent` (M19) | `nsubj:pass` 1 944 (M19) | `nsubj:pass` 201 ; pas d'`obl:agent` (M19) |
| Article (rattachement) | `ATR` (BC08 §3.4) | `ATR` toujours (C14 §2.1) | Articles postposés : 9 des 130 incohérences relevées (KVH §5.2) | `aux`, toujours rattaché à un élément à droite (H10 §13.1) | `det` 11 812 (M19) | `det` 35 596 (M19) | `det` 5 052 (M19) |
| Copule et attribut | `PNOM` (BC08, Table 1) | `PNOM` pour noms et adjectifs dépendant d'un verbe copule ; participe périphrastique `PNOM` (C14 §3.7, §4.1.9.4) | n. d. | Attribut en `xobj` avec arête secondaire vers le sujet ; copule vide insérée si elle est élidée (H10 §12.1, §14.2) | `cop` 1 863 (M19) | `cop` 3 329 (M19) | `cop` 472 (M19) |
| Particules (relation et rattachement) | `AuxY` pour la phrase, `AuxZ` pour un mot, par listes ; négation sur le mot nié (BC08 §3.11–3.12) | `AuxY` : nœuds techniques et adverbes de phrase ; `AuxZ` : opérateurs logiques ; pour le reste, choix laissé à l'annotateur (C14 §3.17–3.18, §4.1.12.1) | Gorman : ἄν en `AuxY`, τε épique en `AuxZ`, nombreux `AuxZ` (G21). Rattachement des particules : première catégorie d'incohérence, 16 sur 130 (KVH §5.2) | `aux` unique pour auxiliaires, particules modales et de focus, négation (H10 §7.9) | δέ : `PART` `cc` 4 221, `ADV` `advmod` 2 320, `PART` `advmod` 1 813, `CCONJ` `cc` 552 (M19) | δέ : `ADV` `discourse` 6 322 (M19) | δέ : `CCONJ` `cc` 875 (M19) |
| Vocatif et éléments hors phrase | Vocatif en `ExD` sous le verbe ; exclamations en `AuxY` (BC08 §4.8, §3.11) | `ExD` pour vocatifs, parenthétiques, interjections, rattachés au `PRED` (C14 §3.19) | PapyGreek : adresse, formules et dates en `ExD` (PG) | `voc` sous la racine, y compris ἰδού (H10 §6) | `vocative` 1 045 ; ὦ `INTJ` `discourse` 287 (M19) | `vocative` 776 ; ἰδού `INTJ` `discourse` 195 (M19) | `vocative` 64 (M19) |
| Discours direct | Tête du discours rapporté rattachée au verbe introducteur (BC08 §4.7) | n. d. | Gorman : le discours cité est la phrase principale, le verbe introducteur y est rattaché en `AuxY` (G21). PapyGreek : `ExD` (PG) | Phrases indépendantes (H10 §3) | n. d. | n. d. | n. d. |
| Comparatives | n. d. | n. d. | Gorman : ἤ en `AuxC`, souvent avec verbe élidé (G21) | Section non lue en entier (H10 §15.3) | ἤ : `CCONJ` `cc` 219, `advmod` 96, `mark` 32 (M19) | `advcl:cmp` 348 (M19 ; DOC) | Pas d'`advcl:cmp` (M19) |
| Ponctuation | `AuxX`, `AuxG`, `AuxK` (BC08 §3.10) | idem (C14 §3) | CEIPoM, hors grec : pas de rôle syntaxique pour la ponctuation [N] | Hors arbre (DG) | `punct` 24 963, repositionnée par Udapi en 2021 ([README](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/blob/master/README.md) [S]) | Aucun `punct` (M19) | `punct` 4 873 (M19) |
| Tmèse | Préverbe séparé rattaché au verbe en `AuxZ` (BC08 §4.6) | n. d. | n. d. | n. d. | n. d. | n. d. | n. d. |

Les comptages marqués « heuristique » reposent sur des motifs simples (par exemple participe au génitif ayant un sujet au génitif) ; ils sous-estiment les constructions à sujet non exprimé et n'ont pas été validés à la main.

### Tableau D. Comptages mesurés sur les fichiers UD 2.19

Tous les chiffres de cette sous-section sont des mesures faites pour cette revue sur `train+dev+test` des trois dépôts (état `r2.19`). Ils ne figurent dans aucune publication et ne doivent pas être attribués aux auteurs des treebanks. La page de comparaison automatique d'UD ([grc-comparison](https://universaldependencies.org/treebanks/grc-comparison.html)) [A] recoupe plusieurs d'entre eux.

#### D1. Taille et inventaires

| Mesure | Perseus | PROIEL | PTNK |
|---|---|---|---|
| Phrases | 13 919 | 17 082 | 1 576 |
| Mots syntaxiques | 202 989 | 214 005 | 39 509 |
| Tokens multi-mots | 0 | 0 | 10 |
| Nœuds vides ; colonne `DEPS` renseignée | 0 ; 0 | 0 ; 0 | 0 ; 0 |
| Mots par phrase | 14,58 | 12,53 | 25,07 |
| `UPOS` utilisés | 15 | 13 | 15 |
| `XPOS` distincts | 869 | 23 | aucun |
| Relations distinctes (dont sous-types) | 28 (1) | 36 (8) | 40 (10) |
| Paires trait-valeur | 33 | 45 | 57 |
| Lemmes distincts | 13 600 | 9 398 | non mesuré |
| Formes à apostrophe d'élision (caractère) | 12 074 (U+0313) | 1 841 (U+2019) | 258 (U+1FBF) |
| Score officiel `eval.log` (validité ; étoiles) | 0,01 ; 0 | 0,01 ; 0 | 1 ; 3,5 |

La dernière ligne n'est pas une mesure de cette revue mais le résultat de l'évaluation officielle UD [S].

#### D2. Parties du discours universelles

| `UPOS` | Perseus | PROIEL | PTNK |
|---|---|---|---|
| NOUN | 41 252 | 35 818 | 6 082 |
| PROPN | 0 | 8 857 | 2 702 |
| VERB | 35 836 | 39 682 | 5 326 |
| AUX | 1 875 | 3 935 | 535 |
| ADJ | 21 626 | 11 842 | 1 347 |
| ADV | 19 017 | 23 082 | 1 055 |
| PART | 13 627 | 0 | 70 |
| PRON | 12 633 | 22 629 | 4 298 |
| DET | 11 831 | 32 158 | 5 157 |
| ADP | 10 649 | 15 619 | 2 645 |
| CCONJ | 6 695 | 14 106 | 4 312 |
| SCONJ | 2 299 | 4 086 | 515 |
| NUM | 230 | 1 639 | 492 |
| INTJ | 424 | 552 | 100 |
| PUNCT | 24 963 | 0 | 4 873 |
| X | 32 | 0 | 0 |

#### D3. Relations de dépendance

| Relation | Perseus | PROIEL | PTNK |
|---|---|---|---|
| nsubj | 13 208 | 13 990 | 2 558 |
| nsubj:pass | 0 | 1 944 | 201 |
| csubj / csubj:pass | 453 / 0 | 145 / 118 | 18 / 3 |
| nsubj:outer | 8 | 36 | 13 |
| obj | 17 534 | 13 759 | 2 065 |
| iobj | 1 450 | 0 | 918 |
| obl | 12 330 | 14 011 | 2 347 |
| obl:arg | 0 | 6 016 | 2 |
| obl:agent | 0 | 478 | 0 |
| obl:tmod | 0 | 0 | 204 |
| xcomp | 5 591 | 3 739 | 355 |
| ccomp | 1 384 | 2 601 | 755 |
| advcl | 9 678 | 11 363 | 773 |
| advcl:cmp | 0 | 348 | 0 |
| advcl:relcl | 0 | 0 | 48 |
| acl | 1 493 | 3 088 | 2 |
| acl:relcl | 0 | 0 | 511 |
| nmod | 21 784 | 8 498 | 266 |
| nmod:poss | 0 | 0 | 2 856 |
| amod | 1 212 | 3 700 | 549 |
| det | 11 812 | 35 596 | 5 052 |
| nummod | 201 | 982 | 323 |
| appos | 375 | 2 076 | 545 |
| advmod | 29 468 | 11 010 | 945 |
| discourse | 374 | 11 849 | 121 |
| cc / cc:preconj | 10 242 / 0 | 14 084 / 0 | 4 196 / 25 |
| conj | 8 994 | 11 164 | 3 015 |
| mark | 2 810 | 4 299 | 546 |
| case | 10 683 | 15 529 | 2 705 |
| cop | 1 863 | 3 329 | 472 |
| aux / aux:pass | 11 / 0 | 27 / 45 | 21 / 0 |
| vocative | 1 045 | 776 | 64 |
| dislocated | 0 | 399 | 100 |
| orphan | 2 | 1 107 | 45 |
| parataxis | 102 | 340 | 429 |
| fixed | 0 | 189 | 7 |
| flat:name | 0 | 284 | 3 |
| compound | 0 | 0 | 2 |
| dep | 0 | 4 | 0 |
| punct | 24 963 | 0 | 4 873 |

#### D4. Traits morphologiques

| Trait | Perseus | PROIEL | PTNK |
|---|---|---|---|
| `Number=Dual` | 759 | absent | absent |
| `Case=Loc` | 1 (Ἀθήνησιν) | absent | absent |
| `Definite=Def` | absent | 28 468 | 5 157 |
| `PronType` | absent | Dem 28 468, Prs 14 364, Rel 3 424, Int 1 006, Rcp 124 | Art 5 157, Prs 3 529, Dem 391, Rel 273, Int 111, Ind 2, Rcp 2 |
| `Polarity=Neg` | absent | 3 638 | 369 |
| `Poss=Yes` / `Reflex=Yes` | absents | 268 / 653 | 159 / 63 |
| `Degree` | Cmp 449, Sup 390 | Pos 10 793, Cmp 715, Sup 515 | Cmp 73, Sup 11 |
| `NumType` | absent | absent | Card 430, Ord 62 |
| `VerbForm` | Fin, Inf, Part | Fin, Inf, Part, Gdv (10) | Fin, Inf, Part |
| `Voice` | Act 26 287, Mid 9 908, Pass 1 425 | Act 30 470, Mid 7 957, Pass 5 140, Mid,Pass 31 | Act 4 511, Mid 641, Pass 430, Mid,Pass 273 |
| Valeurs multiples | aucune | `Gender=Fem,Masc` 2 373 ; `Masc,Neut` 2 837 | `Case=Acc,Nom` 723 ; `Gender=Masc,Neut` 1 596 ; `Mood=Ind,Sub` 61 |
| `ExtPos` | absent | absent | ADV 1, CCONJ 3, SCONJ 2 |

#### D5. Particules et mots-outils (lemme : catégorie, relation, effectif)

| Lemme | Perseus | PROIEL | PTNK |
|---|---|---|---|
| δέ | PART `cc` 4 221 ; ADV `advmod` 2 320 ; PART `advmod` 1 813 ; CCONJ `cc` 552 | ADV `discourse` 6 322 | CCONJ `cc` 875 |
| μέν | PART `advmod` 869 ; ADV `advmod` 785 | ADV `discourse` 1 333 | PART 7 |
| γάρ | PART `advmod` 951 ; ADV `advmod` 609 | ADV `discourse` 1 648 | SCONJ `mark` 107 |
| ἄν | PART `advmod` 802 ; ADV `advmod` 187 | ADV `advmod` 440 | PART `mark` 30 |
| γε | PART `advmod` 520 ; ADV `advmod` 88 | ADV `discourse` 113 | PART 9 (lemme γέ) |
| οὖν | ADV `advmod` 233 ; PART `advmod` 89 | ADV `discourse` 669 | ADV `advmod` 41 |
| δή | PART `advmod` 424 ; ADV `advmod` 200 | ADV `discourse` 645 | PART `discourse` 8 |
| τε | PART `advmod` 1 162 ; PART `cc` 568 ; ADV `advmod` 484 ; CCONJ `cc` 95 | CCONJ `cc` 1 388 | CCONJ `cc:preconj` 12, `cc` 4 |
| καί | CCONJ `cc` 3 756 ; ADV `advmod` 1 812 ; CCONJ `advmod` 400 | CCONJ `cc` 10 880 ; ADV `advmod` 1 190 | CCONJ `cc` 3 245 ; CCONJ `advmod` 37 |
| οὐ | ADV `advmod` 1 868, sans `Polarity` | ADV `advmod` 2 136, `Polarity=Neg` | ADV `advmod` 222, `Polarity=Neg` |
| μή | ADV 250 ; PART 201 ; CCONJ 234 | ADV `advmod` 1 121 ; SCONJ `mark` 39 | ADV `advmod` 129 |
| ἐπεί | CCONJ `mark` 302 | SCONJ `mark` 159 | SCONJ |
| ὦ | INTJ `discourse` 287 | INTJ `discourse` 120 | absent |

Dans les données PROIEL 2.19, ἄν est `ADV` `advmod` alors que le code actuel de `proiel-cli` le convertirait en `AUX` : la version du convertisseur qui a produit la release n'a pas été identifiée.

#### D6. Lemmes de quelques formes test

| Forme | Perseus | PROIEL | PTNK |
|---|---|---|---|
| εἶπεν | εἶπον | λέγω (593) | εἶπον (459) |
| εἶδεν / ἰδών | εἶδον | ὁράω | ὁράω / εἴδω |
| οἶδα | οἶδα (25) et εἴδω (8) | οἶδα | εἴδω |
| ἐγένετο | γίγνομαι | γίγνομαι | γίνομαι |
| ἡμεῖς / ὑμῖν | ἐγώ / σύ | ἡμεῖς / ὑμεῖς | ἡμεῖς / ὑμεῖς |
| indéfini τι(ς) | τις | τὶς (743) | τις (2) ; τι → τίς |
| ἀμείνων | ἀμείνων | ἀγαθός | (μείζων → μείζων) |
| πλείονα | πλείων | πολύς | non attesté |
| μᾶλλον | μᾶλλον (65) et μάλα (13) | μᾶλλον | μᾶλλον |
| καλῶς | καλός | καλῶς | καλῶς |
| οὕτως | οὕτως | οὕτω(ς) (427) | οὕτω |
| ἰδού | ἰδού | ἰδοὺ (198) | ἰδού |
| ἐμοῦ | ἐγώ | ἐγώ | ἐμός (57) |

#### D7. Constructions (comptages par heuristique)

| Construction | Perseus | PROIEL | PTNK |
|---|---|---|---|
| Sens de `cc` : tête avant / tête après | 7 887 / 2 355 | 181 / 13 903 | 0 / 3 245 pour καί |
| Adjectif épithète : `nmod` / `amod` | 11 583 / 1 212 | 835 / 3 587 | 13 / 512 |
| Génitif pronominal d'αὐτός | `nmod` 246 | `det` 1 582 | `nmod:poss` 783 |
| Participes : relations principales | `advcl` 6 569 ; `nmod` 1 375 ; `xcomp` 1 060 ; `conj` 703 | `advcl` 6 710 ; `conj` 1 194 ; `acl` 873 ; `nsubj` 507 | `advcl` 339 ; `acl:relcl` 124 |
| Génitif absolu | 590 | 643 | 22 |
| Infinitif articulaire | 147 | 301 | 132 |
| Préposition de l'infinitif articulaire en `case` | 55 | 165 | 72 |
| AcI (infinitif à sujet accusatif) | 844 | 1 117 | 67 |
| Sujets de verbes finis passifs | `nsubj` 455 | `nsubj:pass` 1 520, `nsubj` 81 | `nsubj:pass` 163, `nsubj` 11 |
| ὑπό + génitif | `obl` 314 | `obl:agent` 294, `obl` 56 | non mesuré |
| εἰμί `AUX` tête de proposition (`root`) | 0 (13 εἰμί `VERB`) | 252 | 8 |
| Lemmes capitalisés / dont `PROPN` | 12 414 / 0 | 12 695 / 8 826 | 2 702 / 2 702 |

Le participe épithète est donc `nmod` dans Perseus, `acl` dans PROIEL et `acl:relcl` dans PTNK. Le fait que la préposition de l'infinitif articulaire soit partout `case` résulte d'une contrainte du validateur, d'après le témoignage de D. Swanson, plus que d'un choix partagé (I960).

## Synthèse des efforts d'harmonisation

### Chronologie des conversions, fusions et comparaisons

Le tableau donne la vue d'ensemble ; les pertes, les évaluations et les limites sont détaillées dans les sous-sections suivantes.

| Date | Travail | Sens | Méthode | Résultat principal | Source et marque |
|---|---|---|---|---|---|
| 2009 | Bamman, Mambrini & Crane | (mesure de cohérence, pas une conversion) | Double annotation et réconciliation | Exactitude moyenne des annotateurs : attachement 87,4 %, étiquette 85,3 %, les deux 80,6 % | [Table 1](https://static.perseus.tufts.edu/publications/tlt8.pdf) [S] |
| 2010 | Lee & Haug | AGDT (Perseus) → PROIEL, grec et latin | Une douzaine de transformations de sous-arbres, puis désambiguïsation statistique des infinitifs et des syntagmes prépositionnels | Grec : 81,0 % d'arcs non étiquetés concordants, 90,4 % d'étiquettes ; latin : 85,2 % et 83,5 % | [§5–6](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf) [S] |
| 2012 | Mambrini & Passarotti | (analyse automatique de l'AGDT 1.6) | MaltParser ; effet du genre et de l'auteur | LAS 71,72 % sur Homère ; 346 813 tokens | [notice](https://publicatt.unicatt.it/handle/10807/37956) [N], chiffres de seconde main via [Keersmaekers 2020](https://doi.org/10.1093/llc/fqz004) |
| 2012–2015 | HamleDT (Zeman et al.) | AGDT 1.2 → style Prague, puis Stanford | Harmonisation multilingue (29 treebanks en 2012, 42 dans la version 3.0 du 18 août 2015) | Source grecque : 308 882 tokens, 21 160 phrases, 19,58 % de tokens attachés de façon non projective | [HamleDT](https://ufal.mff.cuni.cz/hamledt) [S] ; [wiki ÚFAL](https://wiki.ufal.ms.mff.cuni.cz/user:zeman:treebanks:grc) [A] ; articles [N] |
| 2015 → | UD_Ancient_Greek-Perseus (Celano, puis Zeman) | AGDT 2.1 → UD | Conversion automatique non documentée ; correctifs Udapi | 13 919 phrases, 202 989 mots, environ 2/5 de l'AGDT 2.1 | [README](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/blob/master/README.md) [S] ; [Celano 2024, §4.4](https://arxiv.org/abs/2404.00739) [S] |
| 2015 → | UD_Ancient_Greek-PROIEL (Haug) | PROIEL → UD | Chaîne de transformations d'arbres dans `proiel-cli` | 17 082 phrases, 214 005 mots ; reconversion en avril 2023 | [README](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/blob/master/README.md) [S] ; [code](https://github.com/syntacticus/proiel-cli) [S] |
| 2018 | Eckhoff et al. | (programme) | Convertir les deux traditions vers UD plutôt que l'une vers l'autre | Objectif déclaré : garder compatibles les conversions AGDT → UD et PROIEL → UD pour offrir une ressource unique | [§9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) [S] |
| 2019 | Keersmaekers (DSH, en ligne 2019) | AGDT + PROIEL + Sematia mélangés | MaltParser sur données fusionnées | LAS maximal 0,674 sur 1 521 tokens de papyrus ; coordination : 0,385 | [article](https://doi.org/10.1093/llc/fqz004) [S] |
| 2019 | Keersmaekers, Mercelis, Swaelens & Van Hal (Pedalion) | PROIEL et Harrington → AGDT | Règles, dans une base de données ; liste de modifications publiée | Environ 120 000 tokens modifiés ; LAS jusqu'à 90 % avec morphologie manuelle | [§2–4](https://aclanthology.org/W19-7812.pdf) [S] |
| 2020–2022 | Mambrini : `tb2ud`, Katholou, Daphne | AGLDT, Gorman, Daphne, Pedalion → UD | Blocs Udapi à base de règles ; révision manuelle pour Daphne seulement | Aucun chiffre publié | [tb2ud](https://github.com/francescomambrini/tb2ud), [katholou](https://github.com/francescomambrini/katholou), [Daphne](https://github.com/francescomambrini/Daphne) [S] |
| 2021 | Keersmaekers (GLAUx) | Tout au format AGDT ; UD annoncé | Annotation automatique | LAS de 0,751 à 0,881 selon le genre | [§2.4](https://aclanthology.org/2021.lchange-1.6.pdf) [S] |
| 2023 | UD4HL (Pavie) | Révision de treebanks UD de langues anciennes | Groupe de discussion ; une construction à la fois | Diagnostic et programme, pas de livrable grec identifié | [résumé ICHL26](https://www.uni-heidelberg.de/md/slav/forschung/tagungen/ichl26/ichl26_w14.2.pdf) [S] ; [annonce](https://listserv.linguistlist.org/pipermail/lingtyp/2023-January/010258.html) [A] |
| 2023 | Kostkan et al. (odyCy) | UD Perseus + UD PROIEL, entraînement conjoint | Modèles séparés, croisés et conjoints | Modèle conjoint : LAS 73,09 (Perseus) et 79,03 (PROIEL) | [Tables 1–2](https://aclanthology.org/2023.latechclfl-1.14.pdf) [S] |
| 2023 | Gamba & Zeman (latin) | Cinq treebanks UD latins → UDante | Scripts Udapi par treebank ; analyse croisée avant et après | Jusqu'à +17 points de LAS | [§3–5](https://aclanthology.org/2023.udw-1.2.pdf) [S] |
| 2023–2024 | Keersmaekers & Van Hal | PROIEL et Harrington → AGDT, puis format d'analyse | Règles ; transformations de la coordination et de l'ellipse | LAS 0,793 → 0,851 ; aller-retour : 94 % des têtes retrouvées | [§4–5, Table 6](https://doi.org/10.1017/S1351324923000384) [S] |
| 2023–2024 | Swanson, Bussert & Tyers (PTNK) ; issues `docs` #957 à #960 | Hébreu → grec (projection), pas une conversion de schéma | Alignement de mots, réécriture, correction manuelle | Accord inter-annotateurs 0,868 (têtes) et 0,813 (relations) | [§3–4](https://aclanthology.org/2024.lrec-main.1145.pdf) [S] |
| 29 nov. 2024 | Mambrini, communication sur l'harmonisation des treebanks grecs en UD (Groningue, hybride) | Collections AGDT → UD | Exposé des difficultés d'alignement sur les guidelines UD | Aucun article retrouvé ; le résumé juge le problème loin d'être résolu | [page des résumés, en erreur 404 le 18 déc. 2026](https://dcagreeklatin.web.rug.nl/abstracts-2024-edition/) [N] |
| 2024–2025 | Celano | AGDT + Gorman + Pedalion, normalisés au schéma AGDT | Normalisation des étiquettes, de la tokenisation, des apostrophes et de l'ellipse | 1 277 310 → 1 260 863 tokens ; Trankit : UAS 82,28, LAS 76,67 | [§3–4](https://aclanthology.org/2025.lm4dh-1.5.pdf) [S] |
| 2026 | Swaelens, Mambrini & Passarotti (LiGre) | Lemmes : pivot en données liées | Banque de lemmes, variantes reliées plutôt que normalisées | 100 280 lemmes ; premier corpus relié : PapyGreek | [article](https://aclanthology.org/2026.lt4hala-1.10/) [S] |
| 2026 | Lavidas et al. (AthDGC) | UD → PROIEL (grec moderne) ; tout en PROIEL XML | Correspondance prudente d'étiquettes, puis révision | Échantillons (version 0.4), pas de CoNLL-U | [§2.4, §4](https://arxiv.org/abs/2606.15510) [S], prépublication |

Trois constats d'ensemble, qui sont des inférences des notes : toutes ces conversions sont des transformations d'arbres à base de règles, complétées par de l'apprentissage dans le seul cas de Lee & Haug ; aucune n'a produit un corpus unifié et validé couvrant les quelque 1,5 million de tokens annotés ; deux pôles d'unification coexistent en 2026, UD (Mambrini, Pavie, intentions de Leuven) et PROIEL (AthDGC), tandis que le pôle AGDT reste dominant en volume.

### Méthodes et résultats des conversions entre schémas natifs

**AGDT vers PROIEL (Lee & Haug 2010).** Le travail part de textes annotés dans les deux schémas : Apocalypse latine (7 061 mots, développement), Apocalypse grecque (4 156 mots, test), *Guerre des Gaules* (1 116 mots, test). Avant toute règle, l'accord est d'environ 70 % pour les arcs non étiquetés et de 55 % pour les étiquettes de ces arcs (§2). Les règles insèrent nœuds vides et arêtes secondaires, restructurent appositions, coordinations et conjonctions, et réétiquettent des étiquettes sous-spécifiées : `SBJ` → `SUB` ; `OBJ` → `OBL` quand le mot dépend d'un verbe sans être au nominatif ni à l'accusatif ; participe rattaché au verbe principal avec arête secondaire vers son sujet (§5.1, Table 1). La distinction entre AcI (`COMP`) et infinitif contrôlé (`XOBJ`) atteint 86,7 % en grec par la règle « accusatif présent », sur une trentaine de cas seulement ; la distinction entre syntagme prépositionnel argument et adjoint part de 55,2 % en grec et gagne 16,1 points avec un classifieur aux plus proches voisins (§5.2). Les auteurs concluent qu'une relecture humaine reste nécessaire (§6) ([Lee & Haug 2010](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf)) [S]. Relisant ce résultat en 2018, l'équipe PROIEL attribue les 19,0 % d'arcs encore discordants en grec à des conventions différentes qui ne découlent pas directement des schémas, sans les détailler ([Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c)) [S].

**PROIEL et Harrington vers AGDT (Leuven, 2019–2024).** Le choix de la cible est justifié par le volume : UD ne représente que 30 % des données (§3.1). Les règles portent surtout sur la coordination, les prépositions et les conjonctions ; pour Harrington, la distinction `OBJ`/`ADV` est réintroduite d'après le lemme de la tête (§4.1). Les auteurs disent eux-mêmes qu'une telle homogénéisation est vouée à rester inachevée dans un corpus qui grandit, et qu'ils ne peuvent pas prétendre à un corpus pleinement homogène (§4.1). Retirer les 243 951 tokens PROIEL convertis fait tomber le LAS de 0,793 à 0,749 : la quantité de données compte plus que les erreurs de conversion restantes (§5.1.4, Table 6). Sur le test papyrologique (17 609 tokens), la coordination à premier conjoint tête fait passer le LAS à 0,825, la réduction de l'ellipse à 0,808, et l'ensemble des mesures à 0,851 pour un UAS de 0,898 (Table 6) ([K&VH 2024](https://doi.org/10.1017/S1351324923000384)) [S]. La liste de modifications publiée en 2019 est présentée par ses auteurs comme pouvant contenir des changements dans le mauvais sens (§4.2) ([Keersmaekers et al. 2019](https://aclanthology.org/W19-7812.pdf)) [S].

**Normalisation au sein du schéma AGDT (Celano 2025).** Le jeu réunit l'AGDT (release `v2.1_IGDS`), les Gorman Trees et les Pedalion Trees, soit 1 277 310 tokens avant normalisation et 1 260 863 après (§3). Les valeurs nulles ou manifestement erronées et les cycles sont corrigés, les suffixes `_CO` et `_AP` supprimés, οὐδέ et εἴτε scindés, les apostrophes unifiées, les nœuds elliptiques déplacés en fin de phrase et codés par un rang ; la crase, plus difficile à normaliser, est laissée telle quelle (§3.1). Sur l'ellipse, l'auteur prend le contre-pied explicite de Leuven, qui supprime les nœuds elliptiques. Dans ses limites, il écrit que la cohérence du jeu ne peut pas être garantie, parce que les annotations ont été produites sur de nombreuses années par des annotateurs différents et que les premières guidelines n'étaient pas assez précises sur plusieurs phénomènes ; il recommande les guidelines 2.0 pour les textes nouveaux (§8, n. 24) ([Celano 2025](https://aclanthology.org/2025.lm4dh-1.5.pdf)) [S]. Le recouvrement entre l'AGDT et les Gorman Trees n'est pas chiffré (constat des notes).

**UD vers PROIEL (AthDGC 2026).** La correspondance ne produit pas les distinctions absentes d'UD de base (`xobj`, `nonsub`, `parpred`, arêtes secondaires), ajoutées lors d'une passe de révision humaine assistée (§2.4) ([Lavidas et al. 2026](https://arxiv.org/abs/2606.15510)) [S].

### Conversions vers UD et pertes constatées

**PROIEL vers UD.** Le convertisseur supprime d'abord les nœuds vides de type P, traite la copule, élague les racines vides, traite l'ellipse de gauche à droite, rétrograde les subordonnants sous leur verbe (`mark`), inverse les prépositions (`case`) et redistribue les coordinations ([code](https://github.com/syntacticus/proiel-cli)) [S]. Ce qui disparaît ou se dégrade, d'après le code et les mesures de cette revue :

| Information dans PROIEL natif | Sort dans UD PROIEL 2.19 | Source |
|---|---|---|
| Arêtes secondaires (`xsub`, arguments partagés, `pid`) | Non exportées : la colonne `DEPS` est vide | code [S] ; mesure UD 2.19 |
| Nœuds vides V et C | Supprimés ; un dépendant est promu, les autres deviennent `orphan` (1 107) | code [S] ; mesure UD 2.19 |
| Distinction aoriste / parfait | Fusionnée en `Tense=Past` + `Aspect=Perf` ; absente aussi de `XPOS` | code [S] ; mesure UD 2.19 |
| Morphologie à dix champs | Non reportée en `XPOS` | mesure UD 2.19 |
| Numéro de variante du lemme | Déplacé en `MISC` (`LId=`) | mesure UD 2.19 |
| `narg` (argument du nom) et `part` (partitif) | Convertis en `nmod` ou `acl`, comme une partie des `atr` : la distinction disparaît | code [S] |
| Ponctuation | Absente (elle n'est pas dans l'arbre source) | [issue PROIEL #1](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/issues/1) [A] |
| Animéité | Non reprise | [Brigada Villa et al. 2023](https://www.uni-heidelberg.de/md/slav/forschung/tagungen/ichl26/ichl26_w14.2.pdf) [S] |
| Sphrantzès | Non converti | [README](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/blob/master/README.md) [S] |

Les auteurs de PROIEL écrivaient en 2018 que la plupart des étiquettes se convertissent facilement, mais avec perte d'information ([Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c)) [S]. Les commentaires du code reconnaissent que le traitement des nœuds vides restants est provisoire, que certaines dislocations sont perdues et que plusieurs racines peuvent subsister [S]. Depuis 2023, les corrections de D. Zeman sont faites dans le dépôt UD et non dans le convertisseur, si bien que les deux divergent (inférence des notes).

**AGDT vers UD (Perseus).** Aucune description des règles n'existe : ni le README ni un article ne les donnent, et le code n'est pas référencé. Les défauts constatés sont donc connus par les données seules (tableaux B à D) : apostrophes en U+0313, coordination au style UD v1, adjectifs en `nmod`, absence de `PROPN`, de `nsubj:pass` et de `PronType`, particules à quatre analyses, lemmes à tiret. Les nœuds elliptiques de l'AGDT 2.x n'apparaissent pas dans la version UD, qui ne compte que 2 `orphan` (mesure UD 2.19 ; [Celano 2025, §4](https://aclanthology.org/2025.lm4dh-1.5.pdf) [S]).

**AGLDT, Gorman et Pedalion vers UD (Mambrini).** `tb2ud` et Katholou n'ont ni documentation des règles ni évaluation publiée ; Katholou précise qu'aucune post-édition manuelle n'a été faite ; seul Daphne est révisé à la main ([katholou](https://github.com/francescomambrini/katholou) ; [Daphne](https://github.com/francescomambrini/Daphne)) [S]. C'est la seule passerelle existante entre l'écosystème AGDT et UD, et elle n'est plus maintenue depuis 2021–2022, sauf pour Daphne (inférence des notes).

**Conversions annoncées et non livrées.** Le passage de GLAUx à UD est annoncé en 2021 et en 2024 ; Leuven dit en 2024 collaborer avec Perseus et Perseids à une version UD de ses données ([K&VH 2024, §7](https://doi.org/10.1017/S1351324923000384)) [S]. Aucune release UD de GLAUx ou de Pedalion n'a été trouvée pour 2025–2026 (recherche des notes).

### Ce que mesurent les évaluations croisées entre treebanks UD

| Test | Modèle | UPOS | Morphologie | UAS | LAS | Lemme |
|---|---|---|---|---|---|---|
| UD Perseus | odyCy entraîné sur Perseus | 95,00 | 91,98 | 76,71 | 70,31 | 82,56 |
| UD Perseus | odyCy entraîné sur PROIEL | 73,14 | 60,59 | 66,35 | 50,26 | 81,00 |
| UD Perseus | Stanza entraîné sur PROIEL | 68,73 | 50,14 | 46,75 | 35,73 | 70,55 |
| UD Perseus | odyCy conjoint | 95,39 | 92,56 | 78,80 | 73,09 | 83,20 |
| UD PROIEL | odyCy entraîné sur PROIEL | 97,61 | 92,84 | 81,42 | 77,07 | 94,42 |
| UD PROIEL | odyCy entraîné sur Perseus | 84,88 | 57,44 | 64,55 | 48,72 | 91,36 |
| UD PROIEL | Stanza entraîné sur Perseus | 80,93 | 56,00 | 59,00 | 43,79 | 87,14 |
| UD PROIEL | odyCy conjoint | 97,81 | 93,46 | 83,17 | 79,03 | 94,41 |

Source : [Kostkan et al. 2023, Tables 1–2](https://aclanthology.org/2023.latechclfl-1.14.pdf) [S]. Les auteurs en concluent qu'une part notable de l'information se transfère entre les deux treebanks, mais que leur interopérabilité demande encore du travail (§4). Ces écarts cumulent différences de convention, de genre et absence de ponctuation ; aucune étude ne sépare ces facteurs pour le grec (inférence des notes).

Autres mesures utiles au cadrage :

- **Campagnes CoNLL.** En 2018, meilleur LAS 79,39 sur Perseus et 79,25 sur PROIEL ([résultats CoNLL 2018](https://universaldependencies.org/conll18/results-las.html)) [S] ; Leuven note que ces scores placent les deux treebanks aux 54e et 55e rangs sur 82 alors qu'ils ont les 24e et 18e plus gros jeux d'entraînement ([K&VH 2024, §2](https://doi.org/10.1017/S1351324923000384)) [S]. En 2017 : 73,19 et 75,28 ([résultats CoNLL 2017](https://universaldependencies.org/conll17/results-las.html)) [S].
- **Format natif contre format UD.** Le même analyseur (COMBO) obtient sur l'AGDT 2.1 natif UAS 71,47 et LAS 63,55, soit environ 10,8 points de moins en moyenne (XPOS, UAS, LAS) que les scores obtenus sur la version UD à la campagne de 2018 ([Celano 2024, Table 1](https://arxiv.org/abs/2404.00739)) [S]. Avec Trankit, les données AGDT normalisées donnent UPOS 96,18, XPOS 91,55, UAS 82,28, LAS 76,67, contre 93,97, 87,25, 83,48 et 78,56 sur UD Perseus, comparaison que l'auteur qualifie lui-même de lâche ([Celano 2025, §4](https://aclanthology.org/2025.lm4dh-1.5.pdf)) [S].
- **SIGTYP 2024.** Le jeu grec ancien compte 334 043 tokens d'entraînement, 41 905 de validation et 41 046 de test ([Dereza et al. 2024](https://aclanthology.org/2024.sigtyp-1.19.pdf)) [S]. Le total (416 994) correspond à la somme de UD Perseus et UD PROIEL : les notes en infèrent que les deux treebanks ont été fusionnés sans harmonisation, ce qu'aucune phrase lue ne dit explicitement.

### Le précédent latin et ce qui en est transposable

Gamba & Zeman alignent les cinq treebanks latins d'UD sur UDante, seul treebank annoté nativement en UD, donc sans erreur de conversion. Chaque treebank reçoit son script Python fondé sur Udapi ; scripts et treebanks alignés sont publiés ([Gamba & Zeman 2023a, §3](https://aclanthology.org/2023.udw-1.2.pdf)) [S]. Un tableau compte les interventions par treebank (Table 2) ; les plus massives pour les deux treebanks latins issus des mêmes schémas que les treebanks grecs sont les suivantes.

| Intervention | Perseus latin | PROIEL latin |
|---|---|---|
| Réétiquetage en `DET` | 2 557 | 14 225 |
| `iobj` remplacé par `obj` ou `obl:arg` | 491 | 5 870 |
| `PART` à la place d'étiquettes fautives | 179 | 2 254 |
| `advmod` fautifs | 2 086 | 1 030 |
| `advcl:abs` ajouté | 163 | 1 088 |
| `advcl:cmp` ajouté | 59 | 821 |
| `nsubj:pass` | 428 | 338 |

Source : [Gamba & Zeman 2023a, Table 2](https://aclanthology.org/2023.udw-1.2.pdf) [S]. Ces postes correspondent un à un aux divergences mesurées pour le grec, ce qui s'explique par des schémas sources et des convertisseurs communs (inférence des notes).

Résultats avec UDPipe 1.2, LAS avant et après harmonisation : modèle Perseus sur le test LLCT 28,92 → 47,31 ; modèle Perseus sur PROIEL 41,52 → 53,11 ; modèle PROIEL sur Perseus 38,93 → 49,98 ; en évaluation interne, Perseus 61,80 → 63,80 et PROIEL 73,51 → 75,78. Avec Stanza les gains sont plus faibles et parfois négatifs en interne (Perseus 61,65 → 58,41) (Tables 3–6) [S]. Les auteurs reconnaissent que l'alignement ne résout pas la chute entre treebanks et que l'harmonisation de la copule n'a pas saisi toutes les occurrences (§5) ; ils recommandent que les équipes travaillant sur une même langue définissent ensemble des guidelines et adoptent la même approche (§6) [S]. Un second article étend la démarche aux traits morphologiques ([Gamba & Zeman 2023b](https://aclanthology.org/2023.alp-1.7/)) [A].

Deux différences de contexte pèsent sur la transposition (inférences des notes). Le grec n'a pas d'équivalent d'UDante : PTNK est natif et valide, mais petit, limité à la Septante, projeté depuis l'hébreu et porteur de choix discutés (`nmod:poss`, γάρ `SCONJ`, δέ `CCONJ`, ordinaux `NUM`) ; la référence pourrait donc être un jeu de guidelines explicites plutôt qu'un treebank. Ensuite, UD PROIEL peut être régénéré depuis la source, donc corrigé en amont dans `proiel-cli`, alors que UD Perseus devra être traité par post-édition.

### Décisions communes déjà prises dans UD pour le grec ancien

Le débat public tient en sept fils du dépôt `docs` (#957, #958, #959, #960, #969, #190, #192) et une question restée sans réponse de fond.

| Fil | Objet | Issue | Source |
|---|---|---|---|
| #957 (2023–2024) | Traits : ajout de `PronType=Art`, `NumType`, `PronType=Ind` | Activés pour PTNK ; D. Haug se dit prêt à ajouter `PronType=Ind` dans PROIEL, G. Celano signale que l'étiquette `l` de l'AGDT permettrait `PronType=Art` ; rien n'a été reporté dans Perseus ni PROIEL en 2.19 | [#957](https://github.com/UniversalDependencies/docs/issues/957) [S] ; mesure UD 2.19 |
| #958 (2023–2024) | Sous-types de relations | `nmod:poss`, `acl:relcl`, `obl:tmod`, `cc:preconj`, `advcl:relcl` activés par non-objection des autres mainteneurs ; `obl:npmod` abandonné | [#958](https://github.com/UniversalDependencies/docs/issues/958) [S] |
| #959 (2023) | Relatives sans antécédent ou à tête interne | Pas de consensus : `acl:relcl` sur le corrélatif, `dislocated`, `csubj`, ou `advcl:relcl`/`csubj:relcl` à la latine | [#959](https://github.com/UniversalDependencies/docs/issues/959) [S] |
| #960 (2023) | Article sur une proposition (infinitif articulaire) | `det` et `case` conservés ; PTNK ajoute `Outer=Yes` en `MISC` | [#960](https://github.com/UniversalDependencies/docs/issues/960) [S] |
| #969 (2023–2026) | Parfait et aoriste | Table de correspondance proposée par D. Swanson ; fil clos le 16 novembre 2026, motif non établi | [#969](https://github.com/UniversalDependencies/docs/issues/969) [S] |
| #192 (2015) | Ellipse dans les comparatives | D. Haug juge arbitraire la promotion d'un des deux restes | [#192](https://github.com/UniversalDependencies/docs/issues/192) [S] |
| PROIEL #1 (2023, ouvert) | Les annotations de PROIEL et de Perseus concordent-elles ? | Question d'un mainteneur de Stanza ; seule réponse : renvoi à Gamba & Zeman | [issue](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL/issues/1) [S] |

Les mainteneurs de Perseus et de PROIEL n'ont presque pas pris part à ces fils. Aucune issue ne porte un projet d'harmonisation ; le besoin est formulé de l'extérieur, par les développeurs de Stanza, de greCy et d'odyCy (constat des notes). Les discussions du groupe UD4HL ne sont pas publiques sur GitHub, à la connaissance des notes.

### Catalogues de divergences déjà publiés et leurs angles morts

| Catalogue | Ce qu'il couvre | Marque |
|---|---|---|
| [Lee & Haug 2010, §4](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf) | AGDT 1.x contre PROIEL : nœuds vides, arêtes secondaires, porteur de l'étiquette des syntagmes prépositionnels, argument contre adjoint, infinitifs, `ATR` contre `APOS` | [S] |
| [Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) | AGDT, PROIEL et UD : coordination, mots-outils, ellipse, prédicats seconds, granularité ; table d'étiquettes latines Perseus → PROIEL | [S] |
| [Celano 2019, p. 292–293](https://doi.org/10.1515/9783110599572-016) | Différences PROIEL et Perseus, d'après le renvoi de K&VH | [N] |
| [K&VH 2024, §4, Table 4, §5.2](https://doi.org/10.1017/S1351324923000384) | Styles de coordination ; 33 catégories d'incohérences internes à l'AGDT, dont quatre seulement sont nommées dans la partie lue | [S] |
| [Kostkan et al. 2023, §2.1](https://aclanthology.org/2023.latechclfl-1.14.pdf) | UD Perseus contre UD PROIEL : `PROPN`, traits, lemmes, caractères, ponctuation | [S] |
| [Page de comparaison UD](https://universaldependencies.org/treebanks/grc-comparison.html) | Statistiques automatiques des trois treebanks | [A] |

Aucun de ces catalogues ne traite l'article, les particules, la copule, les relatives ou les comparatives comme des divergences de schéma, et aucun ne compare les trois treebanks UD construction par construction (constat des notes). Sur les incohérences internes, l'analyse de 500 erreurs d'analyseur par Leuven donne l'ordre de grandeur : 55 % d'erreurs réelles, 26 % (130) d'incohérences de l'étalon, 10 % d'erreurs de l'étalon ([K&VH 2024, §5.2](https://doi.org/10.1017/S1351324923000384)) [S] ; pour l'étiquetage morphologique, 41 % des erreurs analysées sont des fautes de l'étalon et 15 % des incohérences de données ([Keersmaekers & Mercelis 2024, Table 7](https://aclanthology.org/2024.ml4al-1.17.pdf)) [S].

### Problèmes ouverts

1. **Ellipse et nœuds vides.** Trois représentations coexistent (étiquettes composites AGDT 1.x, nœuds elliptiques AGDT 2.0 aux usages non réglés, nœuds vides PROIEL), et UD n'en garde que la relation `orphan`. Leuven n'a pu réduire que 49 % des nœuds elliptiques de son test et juge la reconstruction ambiguë ([K&VH 2024, §4.2, §4.4](https://doi.org/10.1017/S1351324923000384)) [S]. L'affirmation de 2018 selon laquelle les deux représentations se convertissent sans perte vaut pour le style Prague d'origine ; elle est affaiblie par la pratique ultérieure (inférence des notes à partir de [Celano 2025, §3.1](https://aclanthology.org/2025.lm4dh-1.5.pdf) [S]).
2. **Coordination et modificateurs partagés.** Le style à conjoint tête s'apprend mieux mais perd la portée des modificateurs partagés ; avec le format Perseus, 30,7 % seulement des modificateurs partagés sont rattachés à la bonne tête par l'analyseur ([K&VH 2024, §4.4](https://doi.org/10.1017/S1351324923000384)) [S]. UD Perseus est en outre resté au sens de rattachement d'UD v1 (mesure UD 2.19).
3. **Arêtes secondaires et prédicats seconds.** Produire depuis l'AGDT les sujets implicites des structures de contrôle est une difficulté reconnue ([Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c)) [S] ; côté PROIEL, l'information existe mais n'est pas exportée. La position actuelle des auteurs de PROIEL sur les dépendances enrichies d'UD n'est documentée nulle part (constat des notes).
4. **Distinctions non mécanisables.** Argument contre adjoint, type d'infinitif, `ATR` contre `APOS`, `OBJ` contre `ADV` : elles demandent un classifieur ou une relecture ([Lee & Haug 2010, §5.2, §6](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf)) [S].
5. **Tête unique et fluidité des catégories.** Leuven estime qu'on ne pourra pas éliminer toutes les incohérences, parce que plusieurs analyses sont souvent défendables ([K&VH 2024, §3.1, §5.2](https://doi.org/10.1017/S1351324923000384)) [S].
6. **Constructions sans règle UD pour le grec.** Trois décisions restent à motiver (inférence des notes) : relation nominale ou propositionnelle pour l'infinitif articulaire et le participe substantivé ; `cc`, `advmod`, `discourse` ou `mark` pour les particules de deuxième position, et sur quelle tête ; `advcl`, `xcomp` ou un sous-type à la latine pour le prédicatif libre. Un alignement sur le latin (`advcl:abs`, `advcl:pred`, `advmod:neg`, relatives sous-typées) supposerait de faire enregistrer pour le grec plusieurs sous-types absents du validateur, dont `advcl:pred` ([deprels.json](https://github.com/UniversalDependencies/tools/blob/master/data/deprels.json)) [S].
7. **Temps, aspect et voix.** Trois codages incompatibles de l'aoriste et du parfait, deux lectures du médio-passif (tableau B) ; la source de UD PROIEL a déjà perdu la distinction.
8. **Lemmes et caractères.** Pas de schéma canonique de lemmatisation, ce que les auteurs d'odyCy relèvent aussi ([Kostkan et al. 2023, §3.1](https://aclanthology.org/2023.latechclfl-1.14.pdf)) [S] ; trois caractères d'apostrophe ; trois traitements de la crase ; aucune norme Unicode proposée au-delà des choix pratiques de Celano (constat des notes).
9. **Couverture.** Aucun papyrus n'est en UD ([K&VH 2024, §3.1](https://doi.org/10.1017/S1351324923000384)) [S] ; Sphrantzès, seul texte byzantin doté d'une syntaxe annotée, n'a pas été converti ; aucune conversion en dépendances des arbres en constituants du Nouveau Testament n'a été trouvée (recherche des notes, limitée). L'équilibre des sous-corpus est aussi le premier obstacle cité par UD4HL ([Brigada Villa et al. 2023](https://www.uni-heidelberg.de/md/slav/forschung/tagungen/ichl26/ichl26_w14.2.pdf)) [S].
10. **Un format unique est-il souhaitable ?** Keersmaekers pose la question pour un corpus de seize siècles, avec l'exemple de ἵνα, final puis complétif, que le schéma AGDT oblige à ranger d'un côté ou de l'autre ([Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)) [S].
11. **Documentation des conversions.** Ni la conversion de Celano, ni `tb2ud`, ni les modifications Pedalion ne sont décrites règle par règle dans une publication (constat des notes).

### Méthodes recommandées par les auteurs

- **Scripts publiés, par treebank, avec référence et mesure avant et après.** C'est la recette de Gamba & Zeman, qui proposent la détection automatique d'incohérences comme étape suivante ([Gamba & Zeman 2023a, §3, §6](https://aclanthology.org/2023.udw-1.2.pdf)) [S]. Udapi est l'outil commun à ce travail, à `tb2ud` et aux correctifs de UD Perseus ; PTNK a de son côté employé des règles de réécriture Grew dans Arborator-Grew ([Swanson et al. 2024, §3](https://aclanthology.org/2024.lrec-main.1145.pdf)) [S].
- **Révision construction par construction** des treebanks convertis et natifs, pour corriger les erreurs de conversion et produire des guidelines, avec amélioration des convertisseurs et usage du champ `MISC` ([Brigada Villa et al. 2023](https://www.uni-heidelberg.de/md/slav/forschung/tagungen/ichl26/ichl26_w14.2.pdf)) [S]. Les seules propositions publiées de ce type pour le grec concernent les préverbes « absolus » et le double accusatif chez Homère ([Brigada Villa, Biagetti & Zanchi 2022](https://aclanthology.org/2022.lt4hala-1.4/) ; [Biagetti, Mambrini & Zanchi](https://publicatt.unicatt.it/handle/10807/277817)) [N].
- **L'analyseur comme détecteur d'incohérences**, à manier avec prudence pour ne pas biaiser les résultats, complété par des techniques de détection d'anomalies ([K&VH 2024, §4.1, §5.2](https://doi.org/10.1017/S1351324923000384)) [S].
- **Guidelines plus détaillées et meilleure communication entre projets** ([K&VH 2024, §5.2](https://doi.org/10.1017/S1351324923000384)) [S] ; les annotateurs de PTNK tirent la même conclusion de leur accord de 0,813 sur les relations ([Swanson et al. 2024, §4](https://aclanthology.org/2024.lrec-main.1145.pdf)) [S].
- **Conversion puis révision manuelle continue**, modèle de Daphne ([dépôt](https://github.com/francescomambrini/Daphne)) [S].
- **Pivot lexical plutôt que normalisation des lemmes**, modèle LiLa repris par LiGre ([Swaelens, Mambrini & Passarotti 2026](https://aclanthology.org/2026.lt4hala-1.10/)) [S] ; une harmonisation UD impose au contraire un choix de forme, et les deux démarches sont complémentaires (inférence des notes).

Deux manques méthodologiques ressortent (inférences des notes). Les évaluations disponibles sont presque toutes indirectes, par scores d'analyseurs ; une évaluation directe sur un échantillon réannoté en UD, à la manière de Lee & Haug, n'existe pas. Et aucun auteur ne fait du validateur UD un critère d'acceptation explicite pour le grec, alors que deux des trois treebanks y échouent.

## Ce qui reste à vérifier

### Sources à lire en texte intégral avant de les citer

| Source | Pourquoi elle compte | État dans les notes |
|---|---|---|
| [Celano 2019](https://doi.org/10.1515/9783110599572-016), p. 292–293 | Seul catalogue publié des différences PROIEL et Perseus selon K&VH ; à lire en priorité, le chapitre est en accès ouvert | Non lu (erreur de l'éditeur à la consultation) [N] |
| Communication de F. Mambrini, novembre 2024 | Porte exactement sur le sujet de l'article | Connue par extraits ; page des résumés en erreur 404 le 18 décembre 2026 ; aucun article retrouvé [N] |
| [Guidelines AGDT 2.0](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md), en entier | Tokenisation, crase, numéraux, table exacte du tag (valeur `g`, liste des 11 catégories), modificateurs partagés, μέν… δέ, copule omise, discours direct | 100 000 premiers caractères sur 228 763 analysés, par extraction [A] |
| Guidelines AGDT 1.7 | Citées par Daphne et par le README UD Perseus | Non retrouvées en ligne |
| [Guidelines PROIEL](https://dev.syntacticus.org/proiel-annotators-handbook-v1.pdf), §15.3, §15.7, §15.8, §16.1–16.5 | Comparaison, portée, impersonnels, questions générales | Lues en partie ; identité entre la version HTML et le PDF de 2010 non contrôlée |
| Code de `tb2ud` et dépôt `Udapi_AGLDT` | Seule description possible des règles AGLDT → UD de Mambrini | README lu, code non lu |
| Fichier de modifications Pedalion et dossier `guidelines` de GLAUx | Règles concrètes d'homogénéisation de Leuven | Non lus ; l'étude séparée annoncée par les auteurs n'a pas été retrouvée |
| [K&VH 2024](https://doi.org/10.1017/S1351324923000384), liste des 33 catégories d'incohérences | Point de départ d'une table des divergences internes à l'AGDT | Quatre catégories seulement relevées |
| Mambrini & Passarotti 2012 ; Mambrini 2016 ; Celano & Crane 2015 ; Celano, Crane & Majidi 2016 | Pratiques de lemme, d'étiquetage et limites de l'AGDT | Non lus [N] |
| Vatri & McGillivray 2018 et 2020 | Diorisis ; comparaison des lemmatiseurs ; les chiffres de seconde main divergent (0,91 et 0,97 d'un côté, 91 % et 93 % de l'autre) | Non lus [N] |
| Kindt 2004 | Seule publication trouvée entièrement consacrée à des principes de lemmatisation du grec | Non consultée [N] |
| Vierros 2018 ; Dell'Oro & Celano 2019 ; Macleod et al. 2021 (DiGreC) ; Swaelens, De Vos & Lefever (*Language Resources and Evaluation*) | Sematia, inscriptions, treebank diachronique, épigrammes byzantines | Non lus [N] |
| Zeman et al. 2012 et 2014 ; Rosa et al. 2014 | Traitement du grec ancien dans HamleDT | Non consultés ; l'inclusion du grec n'est attestée que par un message de commit et le wiki |
| Brigada Villa, Biagetti & Zanchi 2022 ; Biagetti, Mambrini & Zanchi 2023 ou 2024 | Seules propositions UD publiées pour des constructions grecques | Non lus [N] |
| Issues `docs` #1028, #1066, #1192, #985 | Mentionnent le grec ancien | Non dépouillées |
| Pages rendues `grc/pos`, `grc/feat`, `grc/dep` de la documentation UD | État exact de la documentation | Sources markdown lues, pages rendues non consultées |

### Contradictions entre sources à trancher

| Point | Version A | Version B | Ce que les notes proposent |
|---|---|---|---|
| Préposition et subordonnant dans PROIEL natif | Têtes, comme dans l'AGDT : [Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) [S] ; [Lee & Haug 2010, Table 3](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf) [S] (seul le porteur de l'étiquette diffère) ; [guidelines PROIEL, §9.1](https://dev.syntacticus.org/annotation-guide) [S] | Dépendants du nom ou du verbe : [K&VH 2024, §4.1](https://doi.org/10.1017/S1351324923000384) [S] | La formulation de Leuven est vraisemblablement une simplification ; à trancher sur les fichiers XML avant de la reprendre |
| Syntagmes prépositionnels dans l'AGDT | Tous traités comme adjoints : [Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) [S] | Perseus a des syntagmes prépositionnels arguments (`OBJ` sous `AuxP`), mais en identifie moins : [Lee & Haug 2010, §4, §5.2.2](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf) [S] | Suivre Lee & Haug, plus précis |
| Ellipse AGDT ↔ PROIEL | Conversion sans perte d'information : [Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) [S] | Styles de nœuds elliptiques hétérogènes ([Celano 2025, §3.1](https://aclanthology.org/2025.lm4dh-1.5.pdf) [S]) ; reconstruction ambiguë ([K&VH 2024, §4.4](https://doi.org/10.1017/S1351324923000384) [S]) | L'affirmation de 2018 ne vaut que pour le style Prague d'origine |
| Tokenisation AGDT et PROIEL | Aucune différence : [Eckhoff et al. 2018, §9](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) [S] | PROIEL restaure les deux mots d'une crase (mesure PROIEL 20230428) ; UD Perseus la garde en un token (mesure UD 2.19) | À tester sur les fichiers natifs de l'AGDT |
| Crase et tokens multi-mots dans UD | Crase résolue, pas de token multi-mots : [doc UD grc](https://universaldependencies.org/grc/index.html) [S] | Perseus : non résolue ; PTNK : 10 tokens multi-mots (mesure UD 2.19) | La documentation est à corriger |
| Premier accord inter-annotateurs pour le grec | Revendiqué pour les épigrammes byzantines : [Swaelens, De Vos & Lefever 2023, §3](https://aclanthology.org/2023.law-1.1.pdf) [S] | L'AGDT en publie un dès 2009 : [Bamman, Mambrini & Crane 2009, Table 1](https://static.perseus.tufts.edu/publications/tlt8.pdf) [S] | La revendication ne tient que restreinte à la morphologie |
| Schéma des treebanks existants | Tous utiliseraient ou étendraient UD : [Swaelens, De Vos & Lefever 2023, §3](https://aclanthology.org/2023.law-1.1.pdf) [S] | Gorman, Pedalion et PapyGreek sont en AGDT ; seuls l'AGDT et PROIEL ont une version UD ([Celano 2024](https://arxiv.org/abs/2404.00739) [S]) | À ne pas reprendre |
| Numéraux dans AGDT 2.0 | Étiquette « numéral » pour adjectifs, noms et adverbes numéraux (lecture d'une note, §2.9) [A] | Cardinaux et ordinaux étiquetés comme l'adjectif (lecture d'une autre note, même section ; c'est aussi ce que PapyGreek dit d'AGDT 2.0) [A] | Relire le §2.9 à la source |
| Valeurs `t` (participe) et `e` (exclamation) du tag | Présentes dans la clé PapyGreek [S] | Absentes de l'extrait lu d'AGDT 2.0 [A] | Vérifier dans les guidelines et dans les XML |
| Licence des Gorman Trees | CC0 1.0 (article, miroir Perseids) [A] | CC BY-NC-SA 4.0 (README du dépôt principal) [A] | Demander à l'autrice |
| Licence de PROIEL | CC BY-NC-SA 4.0 depuis la release 20180408 [S] | 3.0 dans le README UD et dans un ancien README source [S] | Citer la 4.0 pour la source ; signaler l'écart du README UD |
| Release source de UD PROIEL | 20180408 selon le README [S] | 20170214 selon la documentation UD [S] | La documentation n'a pas été mise à jour |
| Version courante de l'AGDT | 2.0 selon le README du dépôt [A] | 2.1 selon la page web ; `v2.1_IGDS` chez Celano 2025 [S] | Citer la version réellement téléchargée |
| ἄν dans UD PROIEL | `ADV` `advmod` dans les données 2.19 (mesure) | `AUX` d'après le code actuel du convertisseur [S] | Identifier la version du convertisseur qui a produit la release |
| Tailles (AGDT, Gorman, Pedalion, PapyGreek, GLAUx, PROIEL) | Voir les fiches | Voir les fiches | Recompter sur les fichiers, en dédoublonnant AGDT et Gorman |

### Écarts entre les notes de recherche elles-mêmes

- **Robie 2017, « Nine Kinds of Ancient Greek Treebanks ».** Une note en fait un billet de blog (*Open Data for Digital Biblical Humanities*, 20 décembre 2017), une autre un article d'*Open Linguistics* 3. Aucune des deux n'a vu le texte : référence à établir avant citation [N].
- **AthDGC.** Date de première version (13 ou 14 juin 2026) et ordre des auteurs après le quatrième diffèrent selon les notes ; à relever sur arXiv.
- **Article LiGre (LT4HALA 2026).** Deux notes en citent les tableaux, une troisième dit n'avoir lu que la documentation du dépôt : les chiffres des tableaux sont à recontrôler dans le PDF.
- **PapyGreek.** Une note retient 44 000 tokens (version 1.01), une autre 65 702 (version 3.0) : ce sont deux versions, la seconde est à jour.
- **Adresse de `proiel-cli`.** `proiel/proiel-cli` (ancienne) ou `syntacticus/proiel-cli` (actuelle) selon les notes ; le chemin exact des fichiers du convertisseur n'a été vérifié que dans la seconde.
- **Références bibliographiques flottantes.** Volume de *Classics@* pour Keersmaekers & Depauw (18 annoncé, 20 affiché) ; année du chapitre de Biagetti, Mambrini & Zanchi (2023 ou 2024) ; année de l'article de Keersmaekers dans *Digital Scholarship in the Humanities* (en ligne 2019, volume 35(1) de 2020) ; deux adresses pour le PDF de Celano 2025.
- **Statistiques publiées contre mesures de cette revue.** `XPOS` de UD Perseus : 847 (Riemenschneider & Frank) contre 869 ; UD PROIEL : 27 `XPOS` contre 23, 213 999 tokens contre 214 005, 9 348 lemmes contre 9 398 ; lemmes de Perseus : 13 413 contre 13 600. Les versions d'UD diffèrent ; ne pas mélanger les deux séries.

### Mesures à refaire sur les données avant publication

- Recalculer tous les comptages UD sur la release visée, avec un script publié ; une note signale que la version des fichiers n'a pas été contrôlée lors d'un des comptages.
- Valider à la main les heuristiques (génitif absolu, AcI, infinitif articulaire, relatives), qui sous-estiment les constructions à sujet non exprimé ou coordonnées.
- Vérifier si des passages identiques d'Hérodote sont annotés dans UD Perseus et UD PROIEL ; si oui, mesurer l'accord entre les deux annotations.
- Compter les tokens par texte de l'AGDT 2.1, des Gorman Trees et de Pedalion, et mesurer leur recouvrement.
- Compter les nœuds elliptiques de l'AGDT qui ont disparu de UD Perseus.
- Quantifier ce que UD PROIEL ne reprend pas de la source (part d'Hérodote, phrases retirées en avril 2023).
- Établir sur les données les points que la littérature ne documente pas : verbes contractes, supplétifs, lemme des pronoms personnels, capitalisation, adjectifs verbaux, prépositions impropres, πᾶς, ἄλλος, αὐτός.

### Affirmations à ne pas reprendre telles quelles

- Que tous les treebanks grecs utilisent ou étendent UD, et que le premier accord inter-annotateurs pour le grec date de 2023 (voir le tableau des contradictions).
- Que UD Perseus est une conversion HamleDT : ce n'est vrai que d'un état transitoire d'octobre 2015, remplacé avant la release 1.2 ([commits](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus/commits/dev)) [S].
- Que UD Perseus couvre l'AGDT : il n'en reprend qu'environ deux cinquièmes, et l'*Odyssée* n'est pas dans la liste de son README.
- Les statistiques du README de UD Perseus (25 relations, 14 `UPOS`), périmées.
- Les « tokens » des README PROIEL comme nombre de mots : ils incluent les nœuds vides et excluent la ponctuation.
- Le chiffre de 4 955 phrases de l'AGDT à nœuds elliptiques sur 21 261, tiré d'un fil de tickets non académique et connu par extrait seulement [N].
- Les affirmations de la prépublication AthDGC sur PROIEL (date de Sphrantzès, périmètre limité au Nouveau Testament, attributs XML, sortie du modèle Stanza), que les notes ont trouvées inexactes ou douteuses.
- Les exactitudes de Diorisis et des lemmatiseurs tirées de citations secondaires.
- L'absence d'un équivalent grec de l'harmonisation latine comme fait établi : c'est un résultat de recherche négatif, formulé comme tel par les notes, de même que l'absence de groupe de travail UniDive, CLARIN ou DARIAH sur le grec ancien.

### Personnes à consulter avant de revendiquer la nouveauté

La liste découle des lacunes relevées ci-dessus ; les notes ne recommandent nommément que de confirmer la communication de 2024 auprès de son auteur.

| Personne ou groupe | Question à poser |
|---|---|
| F. Mambrini | Contenu et publication éventuelle de la communication de 2024 ; règles de `tb2ud` ; statut de Daphne et de Katholou ; état du treebank homérique UD annoncé en 2022 |
| A. Keersmaekers, T. Van Hal | État de la version UD de GLAUx et de Pedalion annoncée avec Perseus et Perseids ; règles d'homogénéisation |
| G. Celano | Code et règles de la conversion AGDT → UD ; possibilité d'une reconversion ; contenu du chapitre de 2019 |
| D. Haug et l'équipe Syntacticus | Version du convertisseur ayant produit la release ; règles de conversion d'avril 2023 ; position sur les dépendances enrichies ; règles de lemmatisation du grec |
| D. Zeman | Statut de mainteneur de fait de UD Perseus et UD PROIEL ; conditions d'acceptation de treebanks harmonisés dans les releases |
| D. Swanson, F. Tyers | Guidelines appliquées à PTNK ; suites des issues #957 à #960 et #969 |
| S. Luraghi, C. Zanchi, E. Biagetti, L. Brigada Villa (UD4HL) | Activité du groupe depuis 2023 ; décisions prises pour le grec |
| F. Gamba, F. M. Cecchini | Retour d'expérience latin ; sous-types latins transposables au grec |
| C. Swaelens, M. Passarotti (LiGre) | Calendrier de publication en données liées ; alignement des lemmes d'un treebank UD sur la banque |
| M. Vierros, P. Yordanova (PapyGreek) | Intérêt pour une version UD ; traitement des deux couches |
| V. Gorman | Licence applicable ; recouvrement avec l'AGDT |

## Bibliographie

Le signe † marque les entrées dont les données sont incomplètes ou non vérifiées à la source (texte non lu, pages, volume, titre ou liste d'auteurs repris de seconde main) ; la nature du manque est indiquée entre parenthèses. Les entrées sans signe ont été contrôlées sur le document ou sur sa notice, ce qui ne dispense pas d'un contrôle avant l'export BibTeX.

### Publications, guidelines et communications

- Bamman, David ; Crane, Gregory. 2008. *Guidelines for the Syntactic Annotation of the Ancient Greek Dependency Treebank (1.1)*. Rapport technique, The Perseus Project, Tufts University, 1er septembre 2008, 43 p. [https://static.perseids.org/guidelines-syntactic-annotation-greek-1-1.pdf](https://static.perseids.org/guidelines-syntactic-annotation-greek-1-1.pdf)
- † Bamman, David ; Crane, Gregory. 2011. « The Ancient Greek and Latin Dependency Treebanks ». In C. Sporleder, A. van den Bosch, K. Zervanou (éd.), *Language Technology for Cultural Heritage*, Berlin/Heidelberg : Springer, p. 79–98. Prépublication lue : [https://static.perseus.tufts.edu/docs/latech.pdf](https://static.perseus.tufts.edu/docs/latech.pdf) (DOI probable, non vérifié : 10.1007/978-3-642-20227-8_5)
- Bamman, David ; Mambrini, Francesco ; Crane, Gregory. 2009. « An Ownership Model of Annotation: The Ancient Greek Dependency Treebank ». In *Proceedings of the Eighth International Workshop on Treebanks and Linguistic Theories (TLT8)*, Milan : EDUCatt, p. 5–15. [https://static.perseus.tufts.edu/publications/tlt8.pdf](https://static.perseus.tufts.edu/publications/tlt8.pdf) (pages et éditeur d'après une notice)
- † Bamman, David ; Passarotti, Marco ; Crane, Gregory ; Raynaud, Savina. 2007. *Guidelines for the Syntactic Annotation of Latin Treebanks* (v. 1.3). Rapport technique, Tufts Digital Library. Adresse citée par PROIEL : http://nlp.perseus.tufts.edu/syntax/treebank/1.3/docs/guidelines.pdf (non lu)
- † Bary, Corien ; Berck, Peter ; Hendrickx, Iris. 2017. « A Memory-Based Lemmatizer for Ancient Greek ». In *Proceedings of DATeCH 2017*, ACM, p. 91–95. [https://doi.org/10.1145/3078081.3078100](https://doi.org/10.1145/3078081.3078100) (connu par descriptions secondaires)
- † Biagetti, Erica ; Mambrini, Francesco ; Zanchi, Chiara. 2023 ou 2024. « Universal Homeric Dependencies. Annotating Double Accusative Constructions in Homeric Greek and beyond ». In P. Cotticelli-Kurras, F. De Decker (éd.), *Berthold Delbrück, Historical and Comparative Indo-European Syntax 1922–2022*, Wiesbaden : Reichert, p. 261–280. ISBN 978-3-7520-0773-2. Notice : [https://publicatt.unicatt.it/handle/10807/277817](https://publicatt.unicatt.it/handle/10807/277817) (année, ordre des auteurs, éditeur et contenu à vérifier)
- † Biagetti, Erica ; Zanchi, Chiara ; Mambrini, Francesco. 2022. « Universal Homeric Dependencies? Towards a complete and updated UD treebank of the Homeric poems ». Communication, Delbrück Symposium on Indo-European Syntax, Università di Verona, 9–12 novembre 2022 (d'après la bibliographie du résumé ICHL26 ; contenu non trouvé)
- Biagetti, Erica ; Zanchi, Chiara ; Luraghi, Silvia (éd.). 2021. *Building New Resources for Historical Linguistics*. Pavia University Press. ISBN 978-88-6952-132-4 ; ebook 978-88-6952-141-6. [https://archivio.paviauniversitypress.it/oa/9788869521416.pdf](https://archivio.paviauniversitypress.it/oa/9788869521416.pdf) (lu en partie)
- Bizzoni, Yuri ; Boschetti, Federico ; Diakoff, Harry ; Del Gratta, Riccardo ; Monachini, Monica ; Crane, Gregory. 2014. « The Making of Ancient Greek WordNet ». In *Proceedings of LREC 2014*, Reykjavik, p. 1140–1147. [https://aclanthology.org/L14-1054/](https://aclanthology.org/L14-1054/)
- † Brigada Villa, Luca ; Biagetti, Erica ; Zanchi, Chiara. 2022. « Annotating "Absolute" Preverbs in the Homeric and Vedic Treebanks ». In *Proceedings of the Second Workshop on Language Technologies for Historical and Ancient Languages (LT4HALA 2022)*, Marseille, 25 juin 2022. [https://aclanthology.org/2022.lt4hala-1.4/](https://aclanthology.org/2022.lt4hala-1.4/) (texte non lu, pages non vérifiées)
- Brigada Villa, Luca ; Biagetti, Erica ; Zanchi, Chiara ; Luraghi, Silvia. 2023. « Universal Dependency for Historical Languages (UD4HL): Towards Standardized Syntactic Data for Historical Languages ». Résumé, atelier « Exploiting standardized cross-linguistic data in historical linguistics », ICHL26, Heidelberg, 4–8 septembre 2023. [https://www.uni-heidelberg.de/md/slav/forschung/tagungen/ichl26/ichl26_w14.2.pdf](https://www.uni-heidelberg.de/md/slav/forschung/tagungen/ichl26/ichl26_w14.2.pdf)
- † Burns, Patrick J. 2020. « Ensemble lemmatization with the Classical Language Toolkit ». *Studi e Saggi Linguistici* 58(1), p. 157–176 (titre, volume et pages non vérifiés)
- Celano, Giuseppe G. A. 2014. *Guidelines for the annotation of the Ancient Greek Dependency Treebank 2.0*. PerseusDL, Tufts University et Universität Leipzig. [https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md](https://github.com/PerseusDL/treebank_data/blob/master/AGDT2/guidelines/Greek_guidelines.md) (lu par extraits ; cité « Celano 2018 » par Swaelens et al. 2023)
- † Celano, Giuseppe G. A. 2018. « An automatic morphological annotation and lemmatization for the IDP papyri ». In N. Reggiani (éd.), *Digital Papyrology II*, Berlin/Boston : De Gruyter, p. 139–147 (non lu)
- † Celano, Giuseppe G. A. 2019. « The Dependency Treebanks for Ancient Greek and Latin ». In M. Berti (éd.), *Digital Classical Philology: Ancient Greek and Latin in the Digital Revolution*, Berlin/Boston : De Gruyter Saur, p. 279–298. [https://doi.org/10.1515/9783110599572-016](https://doi.org/10.1515/9783110599572-016) (texte non lu)
- † Celano, Giuseppe G. A. 2023. « A Neural Network Approach to Ellipsis Detection in Ancient Greek ». In *Proceedings of the 6th International Conference on Natural Language and Speech Processing (ICNLSP 2023)*, p. 151–158. [https://aclanthology.org/2023.icnlsp-1.15/](https://aclanthology.org/2023.icnlsp-1.15/) (notice seulement)
- Celano, Giuseppe G. A. 2024. « Opera Graeca Adnotata: Building a 34M+ Token Multilayer Corpus for Ancient Greek ». arXiv:2404.00739, 31 mars 2024. [https://arxiv.org/abs/2404.00739](https://arxiv.org/abs/2404.00739)
- Celano, Giuseppe G. A. 2025. « A State-of-the-Art Morphosyntactic Parser and Lemmatizer for Ancient Greek ». In *Proceedings of the First Workshop NLP and Language Models for Digital Humanities associated with RANLP 2025 (LM4DH)*, Varna, 11 septembre 2025, p. 48–65. [https://aclanthology.org/2025.lm4dh-1.5.pdf](https://aclanthology.org/2025.lm4dh-1.5.pdf) ; DOI 10.26615/978-954-452-106-6-005 ; prépublication [arXiv:2410.12055](https://arxiv.org/abs/2410.12055) (15 octobre 2024)
- † Celano, Giuseppe G. A. ; Crane, Gregory. 2015. « Semantic Role Annotation in the Ancient Greek Dependency Treebank ». In M. Dickinson et al. (éd.), *Proceedings of the Fourteenth International Workshop on Treebanks and Linguistic Theories (TLT14)*, Varsovie, p. 26–34 (non lu)
- † Celano, Giuseppe G. A. ; Crane, Gregory ; Majidi, Saeed. 2016. « Part of Speech Tagging for Ancient Greek ». *Open Linguistics* 2(1), p. 393–399. [https://doi.org/10.1515/opli-2016-0020](https://doi.org/10.1515/opli-2016-0020) (non lu)
- Crane, Gregory. 1991. « Generating and Parsing Classical Greek ». *Literary and Linguistic Computing* 6(4), p. 243–245. [https://doi.org/10.1093/llc/6.4.243](https://doi.org/10.1093/llc/6.4.243)
- † de Graaf, Evelien ; Stopponi, Silvia ; Bos, Jasper ; Peels-Matthey, Saskia ; Nissim, Malvina. 2022. « AGILe: The First Lemmatizer for Ancient Greek Inscriptions ». In *Proceedings of LREC 2022*. [https://aclanthology.org/2022.lrec-1.571](https://aclanthology.org/2022.lrec-1.571) (titre et auteurs non vérifiés)
- † de Marneffe, Marie-Catherine ; Manning, Christopher D. ; Nivre, Joakim ; Zeman, Daniel. 2021. « Universal Dependencies ». *Computational Linguistics* 47(2), p. 255–308 (notice seule)
- † Dell'Oro, Francesca ; Celano, Giuseppe G. A. 2019. « Epigraphic Treebanks: Some Considerations from a Work in Progress ». *First Drafts@Classics@*. [https://core.ac.uk/download/275661949.pdf](https://core.ac.uk/download/275661949.pdf) (non vérifié)
- Dereza, Oksana ; Doyle, Adrian ; Rani, Priya ; Ojha, Atul Kr. ; Moran, Pádraic ; McCrae, John P. 2024. « Findings of the SIGTYP 2024 Shared Task on Word Embedding Evaluation for Ancient and Historical Languages ». In *Proceedings of SIGTYP 2024*, p. 160–172. [https://aclanthology.org/2024.sigtyp-1.19](https://aclanthology.org/2024.sigtyp-1.19)
- † Dik, Helma ; Whaling, Richard. 2008. « Bootstrapping Classical Greek Morphology ». *Digital Humanities 2008*, Oulu, p. 105–106 (connu de seconde main, titre non vérifié)
- Eckhoff, Hanne ; Bech, Kristin ; Bouma, Gerlof ; Eide, Kristine ; Haug, Dag ; Haugen, Odd Einar ; Jøhndal, Marius. 2018. « The PROIEL treebank family: a standard for early attestations of Indo-European languages ». *Language Resources and Evaluation* 52(1), p. 29–65 (en ligne le 9 mai 2017). [https://doi.org/10.1007/s10579-017-9388-5](https://doi.org/10.1007/s10579-017-9388-5) ; manuscrit accepté lu : [https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c](https://ora.ox.ac.uk/objects/uuid:52798cfb-8a29-4fe9-b70e-242d6880389c) (cité par section, non par page)
- Gamba, Federica ; Zeman, Daniel. 2023a. « Universalising Latin Universal Dependencies: a harmonisation of Latin treebanks in UD ». In *Proceedings of the Sixth Workshop on Universal Dependencies (UDW, GURT/SyntaxFest 2023)*, Washington, 9–12 mars 2023, p. 7–16. [https://aclanthology.org/2023.udw-1.2](https://aclanthology.org/2023.udw-1.2)
- † Gamba, Federica ; Zeman, Daniel. 2023b. « Latin Morphology through the Centuries: Ensuring Consistency for Better Language Processing ». In *Proceedings of the Ancient Language Processing Workshop (ALP 2023)*, Varna, p. 59–67. [https://aclanthology.org/2023.alp-1.7/](https://aclanthology.org/2023.alp-1.7/) (notice lue, texte non lu)
- Gorman, Vanessa B. 2020. « Dependency Treebanks of Ancient Greek Prose ». *Journal of Open Humanities Data* 6(1) : 1. [https://doi.org/10.5334/johd.13](https://doi.org/10.5334/johd.13) (lu par extraits)
- Gorman, Vanessa B. 2021. *Treebanking Tips for Dependency Syntax [Greek]*. 4 p., mise à jour de mai 2021. [https://github.com/vgorman1/Greek-Dependency-Trees/blob/master/Treebanking%20Tips%20for%20Dependency%20Syntax.pdf](https://github.com/vgorman1/Greek-Dependency-Trees/blob/master/Treebanking%20Tips%20for%20Dependency%20Syntax.pdf)
- Haug, Dag T. T. 2010. *PROIEL Guidelines for Annotation*. Manuscrit, Université d'Oslo, 29 juin 2010, 114 p. [https://dev.syntacticus.org/proiel-annotators-handbook-v1.pdf](https://dev.syntacticus.org/proiel-annotators-handbook-v1.pdf) ; version HTML : [https://dev.syntacticus.org/annotation-guide](https://dev.syntacticus.org/annotation-guide) (lu en partie)
- † Haug, Dag T. T. 2012. « From dependency structures to LFG representations ». In M. Butt, T. H. King (éd.), *Proceedings of LFG12*, CSLI Publications, p. 271–291 (non vérifié ; cité « Haug 2011 » par Eckhoff et al.)
- † Haug, Dag T. T. ; Eckhoff, Hanne M. ; Majer, Marek ; Welo, Eirik. 2009. « Breaking down and putting back together: analysis and synthesis of New Testament Greek ». *Journal of Greek Linguistics* 9(1), p. 56–92. [https://doi.org/10.1163/156658409X12529372103308](https://doi.org/10.1163/156658409X12529372103308) (non lu ; ordre des auteurs différent selon Crossref)
- † Haug, Dag T. T. ; Eckhoff, Hanne M. ; Welo, Eirik. 2014. « The theoretical foundations of givenness annotation ». In K. Bech, K. G. Eide (éd.), *Information Structure and Syntactic Change in Germanic and Romance Languages*, Amsterdam : John Benjamins, p. 17–52. [https://doi.org/10.1075/la.213.02hau](https://doi.org/10.1075/la.213.02hau) (non lu)
- Haug, Dag T. T. ; Jøhndal, Marius L. 2008. « Creating a Parallel Treebank of the Old Indo-European Bible Translations ». In C. Sporleder, K. Ribarov (éd.), *Proceedings of the Second Workshop on Language Technology for Cultural Heritage Data (LaTeCH 2008)*, Marrakech, p. 27–34. [http://www.lrec-conf.org/proceedings/lrec2008/workshops/W22_Proceedings.pdf](http://www.lrec-conf.org/proceedings/lrec2008/workshops/W22_Proceedings.pdf)
- Haug, Dag T. T. ; Jøhndal, Marius L. ; Eckhoff, Hanne M. ; Welo, Eirik ; Hertzenberg, Mari J. B. ; Müth, Angelika. 2009. « Computational and Linguistic Issues in Designing a Syntactically Annotated Parallel Corpus of Indo-European Languages ». *Traitement Automatique des Langues* 50(2), p. 17–45. [https://aclanthology.org/2009.tal-2.2.pdf](https://aclanthology.org/2009.tal-2.2.pdf)
- Janssen, Maarten ; Jouravel, Anna ; Lendvai, Piroska. 2026. « From Semi-Digital Edition to Historical NLP Resource: Constructing and Annotating Historical Multilingual Parallel Text Collections on the TEITOK Platform ». In *Proceedings of LREC 2026*, Palma de Majorque, p. 1553–1561. [https://aclanthology.org/2026.lrec-1.120/](https://aclanthology.org/2026.lrec-1.120/) (lu par extraction)
- Keersmaekers, Alek. 2020. « Creating a richly annotated corpus of papyrological Greek: The possibilities of natural language processing approaches to a highly inflected historical language ». *Digital Scholarship in the Humanities* 35(1), p. 67–82 (en ligne 2019). [https://doi.org/10.1093/llc/fqz004](https://doi.org/10.1093/llc/fqz004) ; prépublication lue : [https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)
- † Keersmaekers, Alek. 2020. *A Computational Approach to the Greek Papyri*. Thèse de doctorat, KU Leuven (titre à vérifier ; d'après la bibliographie de K&VH 2024)
- Keersmaekers, Alek. 2021. « The GLAUx corpus: methodological issues in designing a long-term, diverse, multi-layered corpus of Ancient Greek ». In *Proceedings of the 2nd International Workshop on Computational Approaches to Historical Language Change (LChange 2021)*, p. 39–50. [https://aclanthology.org/2021.lchange-1.6](https://aclanthology.org/2021.lchange-1.6) ; DOI 10.18653/v1/2021.lchange-1.6
- † Keersmaekers, Alek ; Depauw, Mark. s. d. « Bringing Together Linguistics and Social History in Automated Text Analysis of Greek Papyri ». *Classics@*. [https://classics-at.chs.harvard.edu/bringing-together-linguistics-and-social-history-in-automated-text-analysis-of-greek-papyri/](https://classics-at.chs.harvard.edu/bringing-together-linguistics-and-social-history-in-automated-text-analysis-of-greek-papyri/) (année et volume non vérifiés : 18 annoncé, 20 affiché)
- Keersmaekers, Alek ; Mercelis, Wouter. 2024. « Adapting transformer models to morphological tagging of two highly inflectional languages: a case study on Ancient Greek and Latin ». In *Proceedings of ML4AL 2024*, p. 165–176. [https://aclanthology.org/2024.ml4al-1.17](https://aclanthology.org/2024.ml4al-1.17)
- Keersmaekers, Alek ; Mercelis, Wouter ; Swaelens, Colin ; Van Hal, Toon. 2019. « Creating, Enriching and Valorizing Treebanks of Ancient Greek: the ongoing Pedalion-project ». In *Proceedings of the 18th International Workshop on Treebanks and Linguistic Theories (TLT, SyntaxFest 2019)*, Paris, p. 109–117. [https://aclanthology.org/W19-7812](https://aclanthology.org/W19-7812) ; DOI 10.18653/v1/W19-7812
- † Keersmaekers, Alek ; Pietowski, Frédéric ; Van Hal, Toon ; Depauw, Mark. 2024. « The Browser-Based GLAUx Treebank Infrastructure: Framework, Functionality, and Future ». *Cybernetics and Information Technologies* 24(4). [https://doi.org/10.2478/cait-2024-0041](https://doi.org/10.2478/cait-2024-0041) (texte lu, pages non relevées)
- Keersmaekers, Alek ; Van Hal, Toon. 2024. « Creating a large-scale diachronic corpus resource: Automated parsing in the Greek papyri (and beyond) ». *Natural Language Engineering* 30(5), p. 1035–1064 (en ligne le 15 août 2023). [https://doi.org/10.1017/S1351324923000384](https://doi.org/10.1017/S1351324923000384)
- † Kindt, Bastien. 2004. « La lemmatisation des sources patristiques et byzantines au service d'une description lexicale du grec ancien. Les principes de formulation des lemmes du Dictionnaire Automatique Grec (D.A.G.) ». *Byzantion* 74, p. 213–272 (non consulté)
- Kindt, Bastien. 2018. « Processing Tools for Greek and Other Languages of the Christian Middle East ». *Journal of Data Mining and Digital Humanities*, numéro spécial. [https://jdmdh.episciences.org/4184](https://jdmdh.episciences.org/4184)
- Kostkan, Jan ; Kardos, Márton ; Mortensen, Jacob P. B. ; Nielbo, Kristoffer L. 2023. « OdyCy – A general-purpose NLP pipeline for Ancient Greek ». In *Proceedings of the 7th Joint SIGHUM Workshop on Computational Linguistics for Cultural Heritage, Social Sciences, Humanities and Literature (LaTeCH-CLfL 2023)*, Dubrovnik, p. 128–134. [https://aclanthology.org/2023.latechclfl-1.14](https://aclanthology.org/2023.latechclfl-1.14)
- † Lavidas, Nikolaos ; Nikiforidou, Kiki ; Haug, Dag ; Kulikov, Leonid ; Geka, Vassiliki ; Symeonidis, Vassileios ; Michalareas, Theodoros ; Chionidi, Sofia ; Tsiropina, Anastasia ; Plakoutsi, Eleni ; Argyropoulos, Evangelos. 2026. « AthDGC: An Open Diachronic Greek Treebank with Indo-European Parallels ». Prépublication arXiv:2606.15510, juin 2026 (v2 le 1er juillet 2026). [https://arxiv.org/abs/2606.15510](https://arxiv.org/abs/2606.15510) ; données : DOI 10.5281/zenodo.20439182 (non évalué par les pairs ; date de la v1 et ordre des auteurs à vérifier)
- Lee, John ; Haug, Dag. 2010. « Porting an Ancient Greek and Latin Treebank ». In *Proceedings of the Seventh International Conference on Language Resources and Evaluation (LREC 2010)*, La Valette, p. 1918–1924. [http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf](http://www.lrec-conf.org/proceedings/lrec2010/pdf/631_Paper.pdf) ; notice : [https://aclanthology.org/L10-1433/](https://aclanthology.org/L10-1433/)
- Luraghi, Silvia ; Zanchi, Chiara ; Biagetti, Erica ; Brigada Villa, Luca. 2023. Annonce du groupe UD4HL, liste Lingtyp, 26 janvier 2023. [https://listserv.linguistlist.org/pipermail/lingtyp/2023-January/010258.html](https://listserv.linguistlist.org/pipermail/lingtyp/2023-January/010258.html)
- † Macleod, Morgan ; Anagnostopoulou, Elena ; Mertyris, Dionysios ; Sevdali, Christina. 2021. « The DiGreC Treebank ». *Research Data Journal for the Humanities and Social Sciences* 6, p. 1–12. [https://doi.org/10.1163/24523666-06010004](https://doi.org/10.1163/24523666-06010004) (non lu ; prénoms non vérifiés)
- † Mambrini, Francesco. 2016. « The Ancient Greek Dependency Treebank: Linguistic Annotation in a Teaching Environment ». In G. Bodard, M. Romanello (éd.), *Digital Classics Outside the Echo-Chamber*, Londres : Ubiquity Press, p. 83–99. [https://doi.org/10.5334/bat.f](https://doi.org/10.5334/bat.f) (non lu)
- † Mambrini, Francesco. 2024. « Harmonizing Ancient Greek treebanks in Universal Dependencies: Challenges and perspectives ». Communication, 3rd Workshop on Computational Approaches to Ancient Greek and Latin, Groningue (hybride), 29 novembre 2024. [https://dcagreeklatin.web.rug.nl/abstracts-2024-edition/](https://dcagreeklatin.web.rug.nl/abstracts-2024-edition/) (page en erreur 404 le 18 décembre 2026 ; intitulé, date et lieu connus par extraits)
- † Mambrini, Francesco. 2026. Chapitre au titre partiellement connu (« Towards a Treebank-Based Approach »). Brill. [https://doi.org/10.1163/9789004750227_011](https://doi.org/10.1163/9789004750227_011) (références du volume à compléter ; contenu non vérifié)
- † Mambrini, Francesco ; Passarotti, Marco. 2012. « Will a Parser Overtake Achilles? First experiments on parsing the Ancient Greek Dependency Treebank ». In *Proceedings of the Eleventh International Workshop on Treebanks and Linguistic Theories (TLT11)*, Lisbonne : Edições Colibri, p. 133–144. Notice : [https://publicatt.unicatt.it/handle/10807/37956](https://publicatt.unicatt.it/handle/10807/37956) (texte non vérifié)
- † Nivre, Joakim ; de Marneffe, Marie-Catherine ; Ginter, Filip ; Hajič, Jan ; Manning, Christopher D. ; Pyysalo, Sampo ; Schuster, Sebastian ; Tyers, Francis ; Zeman, Daniel. 2020. « Universal Dependencies v2: An Evergrowing Multilingual Treebank Collection ». In *Proceedings of LREC 2020*, Marseille, p. 4034–4043 (notice seule)
- † Passarotti, Marco ; Mambrini, Francesco ; Franzini, Greta ; Cecchini, Flavio Massimiliano ; Litta, Eleonora ; Moretti, Giovanni ; Ruffolo, Paolo ; Sprugnoli, Rachele. 2020. « Interlinking through Lemmas. The Lexical Collection of the LiLa Knowledge Base of Linguistic Resources for Latin ». *Studi e Saggi Linguistici* 58(1), p. 177–212 (notice seule)
- † Pitts, Reuben J. 2022. « Corpus of the Epigraphy of the Italian Peninsula in the 1st Millennium BCE (CEIPoM) ». *Journal of Open Humanities Data* 8. [https://doi.org/10.5334/johd.65](https://doi.org/10.5334/johd.65) (non vérifié)
- † Popel, Martin ; Žabokrtský, Zdeněk ; Vojtek, Martin. 2017. « Udapi: Universal API for Universal Dependencies ». In *Proceedings of the NoDaLiDa 2017 Workshop on Universal Dependencies (UDW 2017)*, Göteborg, p. 96–101 (notice seule)
- † Porter, Stanley E. ; O'Donnell, Matthew B. 2010. « Building and examining linguistic phenomena in a corpus of representative papyri ». In T. V. Evans, D. D. Obbink (éd.), *The Language of the Papyri*, Oxford : Oxford University Press, p. 287–311 (non vérifié)
- † Ricceri, Rachele et al. 2023. Publication de référence sur la Database of Byzantine Book Epigrams (référence complète à établir)
- Riemenschneider, Frederick ; Frank, Anette. 2023. « Exploring Large Language Models for Classical Philology ». In *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, Toronto, p. 15181–15199. [https://aclanthology.org/2023.acl-long.846](https://aclanthology.org/2023.acl-long.846) ; [arXiv:2305.13698](https://arxiv.org/abs/2305.13698) (lu en partie)
- † Robie, Jonathan. 2017. « Nine Kinds of Ancient Greek Treebanks ». Billet de blog (*Open Data for Digital Biblical Humanities*, 20 décembre 2017) selon une note, *Open Linguistics* 3 selon une autre (support, pages et DOI à vérifier ; non consulté)
- † Robie, Jonathan. s. d. « Many Views of the Same Text ». *Balisage*, vol. 27. [https://www.balisage.net/Proceedings/vol27/html/Robie01/BalisageVol27-Robie01.html](https://www.balisage.net/Proceedings/vol27/html/Robie01/BalisageVol27-Robie01.html) (non vérifié)
- † Rosa, Rudolf ; Mašek, Jan ; Mareček, David ; et al. 2014. « HamleDT 2.0: Thirty Dependency Treebanks Stanfordized ». In *Proceedings of LREC 2014*, Reykjavik. [https://aclanthology.org/L14-1699/](https://aclanthology.org/L14-1699/) (titre et auteurs de mémoire)
- † Singh, Pranaydeep ; Rutten, Gorik ; Lefever, Els. 2021. « A Pilot Study for BERT Language Modelling and Morphological Analysis for Ancient and Medieval Greek ». In *Proceedings of the 5th Joint SIGHUM Workshop (LaTeCH-CLfL 2021)*, p. 128–137 (résultats non vérifiés)
- † Straka, Milan ; Straková, Jana ; Gamba, Federica. 2024. « ÚFAL LatinPipe at EvaLatin 2024: Morphosyntactic Analysis of Latin ». arXiv:2404.05839. [https://arxiv.org/abs/2404.05839](https://arxiv.org/abs/2404.05839) (connu par extrait)
- Swaelens, Colin ; De Vos, Ilse ; Lefever, Els. 2023a. « Medieval Social Media: Manual and Automatic Annotation of Byzantine Greek Marginal Writing ». In *Proceedings of the 17th Linguistic Annotation Workshop (LAW-XVII)*, Toronto, p. 1–9. [https://aclanthology.org/2023.law-1.1](https://aclanthology.org/2023.law-1.1)
- † Swaelens, Colin ; De Vos, Ilse ; Lefever, Els. 2023b. « Evaluating Existing Lemmatisers on Unedited Byzantine Greek Poetry ». In *Proceedings of the Ancient Language Processing Workshop (ALP 2023)*, p. 111–116. [https://aclanthology.org/2023.alp-1.13](https://aclanthology.org/2023.alp-1.13) (pages non vérifiées)
- † Swaelens, Colin ; De Vos, Ilse ; Lefever, Els. 2023/2025. « Linguistic annotation of Byzantine book epigrams ». *Language Resources and Evaluation* 59. [https://doi.org/10.1007/s10579-023-09703-x](https://doi.org/10.1007/s10579-023-09703-x) (non lu ; pages non obtenues)
- Swaelens, Colin ; De Vos, Ilse ; Lefever, Els. 2025. « Lemmatisation & Morphological Analysis of Unedited Greek: Do Simple Tasks Need Complex Solutions? ». In *Findings of the Association for Computational Linguistics: ACL 2025*, p. 7681–7689. [https://aclanthology.org/2025.findings-acl.399](https://aclanthology.org/2025.findings-acl.399)
- Swaelens, Colin ; Mambrini, Francesco ; Passarotti, Marco. 2026. « From Lemmas to Links: A Lemma Bank for Ancient Greek ». In *Proceedings of the Fourth Workshop on Language Technologies for Historical and Ancient Languages (LT4HALA 2026)*, Palma de Majorque, 11 mai 2026, p. 106–111. [https://aclanthology.org/2026.lt4hala-1.10/](https://aclanthology.org/2026.lt4hala-1.10/)
- Swaelens, Colin ; Singh, Pranaydeep ; De Vos, Ilse ; Lefever, Els. 2024. « Lemmatisation of Medieval Greek: Against the Limits of Transformer's Capabilities? ». In *Proceedings of LREC-COLING 2024*, Turin, p. 10293–10302. [https://aclanthology.org/2024.lrec-main.899](https://aclanthology.org/2024.lrec-main.899)
- Swanson, Daniel G. ; Bussert, Bryce D. ; Tyers, Francis M. 2024. « Producing a Parallel Universal Dependencies Treebank of Ancient Hebrew and Ancient Greek via Cross-Lingual Projection ». In *Proceedings of LREC-COLING 2024*, Turin, p. 13074–13078. [https://aclanthology.org/2024.lrec-main.1145](https://aclanthology.org/2024.lrec-main.1145)
- Swanson, Daniel ; Tyers, Francis. 2022. « A Universal Dependencies Treebank of Ancient Hebrew ». In *Proceedings of LREC 2022*, Marseille, p. 2353–2361
- † Van Hal, Toon ; Keersmaekers, Alek. 2022. « Seeing the light through the trees: how treebanks can advance the education of classical languages ». *Les Études Classiques* 89, p. 349–372 (non vérifié)
- † Vatri, Alessandro ; McGillivray, Barbara. 2018. « The Diorisis Ancient Greek Corpus: Linguistics and Literature ». *Research Data Journal for the Humanities and Social Sciences* 3(1), p. 55–65. [https://doi.org/10.1163/24523666-01000013](https://doi.org/10.1163/24523666-01000013) (non lu)
- † Vatri, Alessandro ; McGillivray, Barbara. 2020. « Lemmatization for Ancient Greek: An experimental assessment of the state of the art ». *Journal of Greek Linguistics* 20(2), p. 179–196. [https://doi.org/10.1163/15699846-02002001](https://doi.org/10.1163/15699846-02002001) (non lu)
- † Vidal-Gorène, Chahan ; Kindt, Bastien ; Cafiero, Florian. 2026. « Under-resourced studies of under-resourced languages: lemmatization and POS-tagging with LLM annotators for historical Armenian, Georgian, Greek and Syriac ». arXiv:2602.15753 (lieu de publication non confirmé)
- † Vierros, Marja. 2018. « Linguistic Annotation of the Digital Papyrological Corpus: Sematia ». In N. Reggiani (éd.), *Digital Papyrology II*, Berlin/Boston : De Gruyter, p. 105–118. [https://doi.org/10.1515/9783110547450-006](https://doi.org/10.1515/9783110547450-006) (non lu ; page de fin déduite)
- Vierros, Marja ; Henriksson, Erik. 2017. « Preprocessing Greek Papyri for Linguistic Annotation ». *Journal of Data Mining and Digital Humanities*, numéro spécial « Computer-Aided Processing of Intertextuality in Ancient Languages ». [https://jdmdh.episciences.org/1385](https://jdmdh.episciences.org/1385) ; DOI 10.46298/jdmdh.1385
- Vierros, Marja ; Henriksson, Erik. 2021. « PapyGreek Treebanks: A Dataset of Linguistically Annotated Greek Documentary Papyri ». *Journal of Open Humanities Data* 7 : 26. [https://doi.org/10.5334/johd.55](https://doi.org/10.5334/johd.55) (lu par extraction)
- † Wu, Andi. s. d. Article sur les treebanks du Global Bible Initiative. *HIPHIL Novum*. [https://tidsskrift.dk/hiphilnovum/article/download/142738/186440/311520](https://tidsskrift.dk/hiphilnovum/article/download/142738/186440/311520) (titre et année à établir)
- † Zeman, Daniel. 2021. « Date and Time in Universal Dependencies ». In *Proceedings of the Fifth Workshop on Universal Dependencies (UDW, SyntaxFest 2021)*, Sofia, p. 173–193 (notice seule)
- † Zeman, Daniel ; Dušek, Ondřej ; Mareček, David ; Popel, Martin ; Ramasamy, Loganathan ; Štěpánek, Jan ; Žabokrtský, Zdeněk ; Hajič, Jan. 2014. « HamleDT: Harmonized Multi-Language Dependency Treebank ». *Language Resources and Evaluation* 48(4), p. 601–637. [https://doi.org/10.1007/s10579-014-9275-2](https://doi.org/10.1007/s10579-014-9275-2) (non consulté)
- † Zeman, Daniel ; Hajič, Jan ; Popel, Martin ; Potthast, Martin ; Straka, Milan ; Ginter, Filip ; Nivre, Joakim ; Petrov, Slav. 2018. « CoNLL 2018 Shared Task: Multilingual Parsing from Raw Text to Universal Dependencies ». In *Proceedings of the CoNLL 2018 Shared Task*, Bruxelles, p. 1–21. Résultats consultés : [https://universaldependencies.org/conll18/results-las.html](https://universaldependencies.org/conll18/results-las.html) (article non lu)
- † Zeman, Daniel ; Mareček, David ; Popel, Martin ; et al. 2012. « HamleDT: To Parse or Not to Parse? ». In *Proceedings of LREC 2012*, Istanbul. [https://aclanthology.org/L12-1223/](https://aclanthology.org/L12-1223/) (liste d'auteurs non vérifiée)
- † Zeman, Daniel et al. 2017. « CoNLL 2017 Shared Task: Multilingual Parsing from Raw Text to Universal Dependencies ». In *Proceedings of the CoNLL 2017 Shared Task*, Vancouver. Résultats consultés : [https://universaldependencies.org/conll17/results-las.html](https://universaldependencies.org/conll17/results-las.html) (référence de mémoire)

### Jeux de données, dépôts et documentation en ligne

- *Arethusa* (éditeur de treebanks, Perseids et Alpheios). [https://github.com/alpheios-project/arethusa](https://github.com/alpheios-project/arethusa) ; gabarit de publication : [https://github.com/perseids-publications/treebank-template](https://github.com/perseids-publications/treebank-template)
- Biblical Humanities (Robie, Jonathan ; Palmer, Micheal ; Global Bible Initiative). *greek-new-testament* (arbres GBI, Lowfat, PROIEL-Lowfat ; dépôt déclaré obsolète). [https://github.com/biblicalhumanities/greek-new-testament](https://github.com/biblicalhumanities/greek-new-testament)
- Celano, Giuseppe G. A. *Opera Graeca Adnotata* (v0.2.0). [https://github.com/OperaGraecaAdnotata/OGA](https://github.com/OperaGraecaAdnotata/OGA) ; DOI 10.5281/zenodo.14206061 (v0.1.0 : 10.5281/zenodo.8158675). Analyseur et jeu normalisé : [https://git.informatik.uni-leipzig.de/celano/morphosyntactic_parser_for_oga](https://git.informatik.uni-leipzig.de/celano/morphosyntactic_parser_for_oga)
- Celano, Giuseppe G. A. ; Crane, Gregory ; Almas, Bridget ; et al. *The Ancient Greek and Latin Dependency Treebank (AGLDT)*, v. 2.1. [https://perseusdl.github.io/treebank_data/](https://perseusdl.github.io/treebank_data/) ; [https://github.com/PerseusDL/treebank_data](https://github.com/PerseusDL/treebank_data)
- Clear Bible / Biblica. 2022–2024. *MACULA Greek Linguistic Datasets*. [https://github.com/Clear-Bible/macula-greek](https://github.com/Clear-Bible/macula-greek)
- Gorman, Vanessa B. *Greek-Dependency-Trees*. [https://github.com/vgorman1/Greek-Dependency-Trees](https://github.com/vgorman1/Greek-Dependency-Trees) ; miroir : [https://github.com/perseids-publications/gorman-trees](https://github.com/perseids-publications/gorman-trees) ; Zenodo v1.0.1, 31 décembre 2019, DOI 10.5281/zenodo.3596076
- HamleDT 3.0 (18 août 2015). [https://ufal.mff.cuni.cz/hamledt](https://ufal.mff.cuni.cz/hamledt) ; page du treebank grec : [https://wiki.ufal.ms.mff.cuni.cz/user:zeman:treebanks:grc](https://wiki.ufal.ms.mff.cuni.cz/user:zeman:treebanks:grc)
- Harrington, J. Matthew (éd.). 2018. *Tufts University Treebanked Commentaries (Harrington Trees)*. [https://github.com/perseids-publications/harrington-trees](https://github.com/perseids-publications/harrington-trees)
- Jøhndal, Marius L. et al. *proiel-cli* (convertisseur PROIEL → CoNLL-U). [https://github.com/syntacticus/proiel-cli](https://github.com/syntacticus/proiel-cli) ; ancienne adresse : https://github.com/proiel/proiel-cli (attribution des auteurs du code non vérifiée)
- Keersmaekers, Alek. *GLAUx*. [https://github.com/alekkeersmaekers/glaux](https://github.com/alekkeersmaekers/glaux) ; [https://glaux.be/](https://glaux.be/) ; DOI 10.5281/zenodo.10948374
- Lemay, P. ; Swaelens, C. ; Mambrini, F. ; Passarotti, M. 2026. *LiGre Lemma Bank: a Lemma Bank for Ancient Greek as Linked Open Data*. DOI 10.5281/zenodo.24085996 ; [https://github.com/ligre-lod/ligre_lemmabank](https://github.com/ligre-lod/ligre_lemmabank) ; PapyGreek–LiGre : DOI 10.5281/zenodo.24089052, [https://github.com/ligre-lod/papygreek](https://github.com/ligre-lod/papygreek)
- Mambrini, Francesco. *The Daphne Treebank repository of Ancient Greek Poetry* (v0.6.0). [https://github.com/francescomambrini/Daphne](https://github.com/francescomambrini/Daphne)
- Mambrini, Francesco. *Katholou UD Treebanks of Ancient Greek*. [https://github.com/francescomambrini/katholou](https://github.com/francescomambrini/katholou)
- Mambrini, Francesco. *tb2ud*. [https://github.com/francescomambrini/tb2ud](https://github.com/francescomambrini/tb2ud)
- PapyGreek (Vierros, Marja ; Yordanova, Polina, contributrices principales). 2018–2026. *Sematia/PapyGreek and Papyrus Annotation (AGDT) Guidelines v.1*. [https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit) ; clé du tag : [https://docs.google.com/document/d/1hzrAkSwhTcHVBnJSOJ28j6PP1vPP9MiQo5Zj989dttc/edit?usp=sharing](https://docs.google.com/document/d/1hzrAkSwhTcHVBnJSOJ28j6PP1vPP9MiQo5Zj989dttc/edit?usp=sharing) (consultés le 18 décembre 2026)
- *PapyGreek Treebanks* (v3.0, 10 octobre 2023). [https://github.com/papygreek/papygreek-treebanks](https://github.com/papygreek/papygreek-treebanks) ; DOI 10.5281/zenodo.5074307
- *Pedalion Trees* (Van Hal, Toon ; Keersmaekers, Alek ; et al.). [https://github.com/perseids-publications/pedalion-trees](https://github.com/perseids-publications/pedalion-trees) ; ancien dépôt et liste de modifications : [https://github.com/pedalion/treebanks](https://github.com/pedalion/treebanks)
- *The PROIEL Treebank*, releases 20140611 à 20180408. [https://github.com/proiel/proiel-treebank](https://github.com/proiel/proiel-treebank)
- *Syntacticus treebank data*, release 20230428. [https://github.com/syntacticus/syntacticus-treebank-data](https://github.com/syntacticus/syntacticus-treebank-data) ; *Development guide* : [https://dev.syntacticus.org/development-guide](https://dev.syntacticus.org/development-guide) ; page PROIEL : [https://dev.syntacticus.org/proiel](https://dev.syntacticus.org/proiel)
- *UD_Ancient_Greek-Perseus* (Celano, Giuseppe G. A. ; Zeman, Daniel). Universal Dependencies, depuis v1.2 ; état cité : v2.19. [https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus](https://github.com/UniversalDependencies/UD_Ancient_Greek-Perseus)
- *UD_Ancient_Greek-PROIEL* (Haug, Dag). Universal Dependencies, depuis v1.2 ; état cité : v2.19. [https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL](https://github.com/UniversalDependencies/UD_Ancient_Greek-PROIEL)
- *UD_Ancient_Greek-PTNK* (Swanson, Daniel). Universal Dependencies, depuis v2.13 ; état cité : v2.19. [https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK)
- Universal Dependencies. *UD for Ancient Greek* (documentation). [https://universaldependencies.org/grc/index.html](https://universaldependencies.org/grc/index.html) ; comparaison des treebanks : [https://universaldependencies.org/treebanks/grc-comparison.html](https://universaldependencies.org/treebanks/grc-comparison.html) ; données du validateur : [https://github.com/UniversalDependencies/tools/tree/master/data](https://github.com/UniversalDependencies/tools/tree/master/data) (consultés le 18 décembre 2026)
- Yordanova, Polina. 2018. *Treebank of Aphtonius' Progymnasmata*. [https://github.com/polinayordanova/Treebank-of-Aphtonius-Progymnasmata](https://github.com/polinayordanova/Treebank-of-Aphtonius-Progymnasmata)

### Éditions, lexiques et grammaires de base cités par les projets

- † Friberg, Timothy ; Friberg, Barbara ; Miller, Neva F. 2000. *Analytical Lexicon of the Greek New Testament*. Grand Rapids : Baker (base de lemmatisation du NT PROIEL selon Haug & Jøhndal 2008)
- † Kraft, Robert. 1988. *Morphologically Analyzed Septuagint* (CATSS). University of Pennsylvania (non vérifié)
- Sandborg-Petersen, Ulrik. 2008. *Tischendorf's 8th edition Greek New Testament with morphological tags*, version 2.0. [https://github.com/morphgnt/tischendorf](https://github.com/morphgnt/tischendorf)
- † Smyth, Herbert Weir. 1920. *A Greek Grammar for Colleges*. New York : American Book Company (grammaire de référence des guidelines AGDT 2.0 et de la documentation UD de 2015)
- † Strong, James. 1890. *The Exhaustive Concordance of the Bible*. New York : Methodist Book Concern (idem Friberg)
- † Tauber, James K. (éd.). 2017. *MorphGNT: SBLGNT Edition*. [https://github.com/morphgnt/sblgnt](https://github.com/morphgnt/sblgnt) (non vérifié)
- † Éditions de base de PROIEL, d'après les en-têtes XML : Tischendorf, Constantin von. 1869–1872. *Novum Testamentum Graece. Editio octava critica maior*, Leipzig ; Godley, A. D. 1920. *Herodotus, The Histories* ; Grecu, Vasile. 1966. *Georgios Sphrantzes, Memorii 1401–1477* (références non complétées)
