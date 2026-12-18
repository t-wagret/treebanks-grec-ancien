# Treebanks du grec pré-moderne hors des deux lignées littéraires centrales (AGDT Perseus, PROIEL) : papyrus, inscriptions, Bible, byzantin, autres

Notes de recherche arrêtées au 18 décembre 2026. Citations laissées dans la langue d'origine.

**Niveau de vérification, indiqué pour chaque fait :**
- **[V]** = texte lu directement à la source (PDF, README, document de guidelines, API GitHub).
- **[V-ext]** = page consultée à la source mais par extraction automatique : les faits sont fiables, les citations courtes sont à recontrôler mot à mot avant publication.
- **[NV]** = non vérifié à la source (extrait de moteur de recherche, citation de seconde main, ou mémoire).

---

## 1. Inventaire : pour chaque projet, qui, quand, quels textes, taille, licence, dépôt, format, état de maintenance

### Takeaway
Hors Perseus et PROIEL, il n'existe en décembre 2026 qu'un seul treebank UD natif de grec ancien (PTNK, Septante, 39 K tokens). Le seul treebank manuel de papyrus est PapyGreek (65,7 K tokens, schéma AGDT 2.0 adapté). Tout le reste est soit automatique (GLAUx / Trismegistos Words), soit en constituants (Nouveau Testament : GBI, Lowfat, MACULA), soit limité à la morphologie et aux lemmes (DBBE byzantin, Diorisis), soit à l'état de projet (inscriptions).

### Cited Findings

**Universal Dependencies : état de la liste**
- [V] L'organisation GitHub UniversalDependencies ne contient que trois dépôts `UD_Ancient_Greek-*` : Perseus (créé 2015-10-06), PROIEL (2015-10-20) et PTNK (2021-12-19), tous poussés le 2026-11-10. Les autres dépôts « Greek » sont du grec moderne ou dialectal moderne (GDT, GUD, GLCII, Messinian, Cretan, Griko, Lesbian, Cypriot). Aucun treebank UD de papyrus, d'inscriptions ou de grec byzantin. — [API GitHub, recherche `org:UniversalDependencies Greek in:name`](https://api.github.com/search/repositories?q=org:UniversalDependencies+Greek+in:name&per_page=50)
- [V-ext] La page UD du grec ancien ne cite encore que Perseus et PROIEL. — [universaldependencies.org/grc](https://universaldependencies.org/grc/index.html)

**UD_Ancient_Greek-PTNK (Septante, UD natif)**
- [V] Daniel G. Swanson, Bryce D. Bussert, Francis M. Tyers (Indiana University ; Gateway Seminary). Genèse (1 491 phrases, 37 099 tokens) et Ruth (85 phrases, 2 400 tokens), soit 1 576 phrases et 39 499 tokens, « roughly 7% of the total corpus ». Texte de base : Codex Alexandrinus, copie annotée morphologiquement par John Barach (GreekDoc). — [Swanson, Bussert & Tyers 2024, §2 et Table 1](https://aclanthology.org/2024.lrec-main.1145.pdf)
- [V] README : Lemmas, UPOS, Features, Relations « manual and native » ; XPOS « not available » ; licence CC BY-SA 4.0 ; première diffusion UD v2.13 (2023-11-15) ; v2.16 (2025-05-15) ajoute `ExtPos`, `NumType`, des valeurs de `PronType` et les sous-relations `advcl:relcl`, `cc:preconj`, `nmod:poss`, `obl:tmod` ; v2.17 (2025-11-15) ajoute `Ref` en MISC et la métadonnée `parallel_id`. — [README UD_Ancient_Greek-PTNK](https://github.com/UniversalDependencies/UD_Ancient_Greek-PTNK/blob/master/README.md)
- [V] Le treebank hébreu parallèle (UD_Ancient_Hebrew-PTNK) a une syntaxe dérivée en partie du treebank en constituants MACULA Hebrew : « The parsing process draws heavily on the constituency treebank developed by the Groves Center and released by Biblia, Inc as part of the MACULA Hebrew dataset ». — [README UD_Ancient_Hebrew-PTNK](https://github.com/UniversalDependencies/UD_Ancient_Hebrew-PTNK/blob/master/README.md)

**Sematia → PapyGreek Treebanks (papyrus documentaires, manuel)**
- [V] Marja Vierros et Erik Henriksson (Université d'Helsinki). Sematia est la plateforme d'origine (2017) ; le README précise : « PapyGreek portal has replaced the older platform Sematia (no longer used), and we have imported some of the annotations included in Sematia into PapyGreek. » Financement ERC n° 758481. — [README papygreek-treebanks](https://github.com/papygreek/papygreek-treebanks/blob/master/README.md)
- [V] Version 3.0 (10 octobre 2023) : 558 textes, 4 557 phrases, 65 702 tokens. Papyrus documentaires en grec postclassique (env. 300 av. – 700 apr. J.-C.), source IDP / papyri.info en TEI EpiDoc. Format XML (type AGDT/Arethusa, avec attributs `orig` et `reg`). Licence CC BY-SA 4.0. Dernier push du dépôt : 2023-10-23. — [README papygreek-treebanks](https://github.com/papygreek/papygreek-treebanks/blob/master/README.md)
- [V-ext] Data paper : v1.01 = 44 K tokens (lettres env. 25 K, pétitions env. 11 K) ; création 2019-09-06 à 2021-06-23 ; DOI Zenodo 10.5281/zenodo.5074307. Le corpus représente environ 1,6 % des tokens annotables de la DDbDP. — [Vierros & Henriksson 2021, JOHD 7:26](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.55)
- [V-ext] Taille intermédiaire : 4 012 phrases / 55 134 tokens en octobre 2022. — [Keersmaekers & Van Hal 2024, note f](https://www.cambridge.org/core/journals/natural-language-engineering/article/creating-a-largescale-diachronic-corpus-resource-automated-parsing-in-the-greek-papyri-and-beyond/C0DB71F2C87CD0CE3B33DE6CD6056C29)
- [V] Tailles antérieures : Sematia « ca. 6K tokens » en 2019 ; « Currently 115 annotated texts have been released on https://sematia.hum.helsinki.fi ». — [Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf) ; [Keersmaekers 2020, §2.1](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)
- [V] Les guidelines propres au projet sont un document Google vivant intitulé « SEMATIA/PAPYGREEK AND PAPYRUS ANNOTATION (AGDT) GUIDELINES v.1 (2018–2026) developed by the PapyGreek team (main contributors M. Vierros and P. Yordanova) ». Elles sont donc toujours mises à jour en 2026. — [Guidelines PapyGreek](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Dépôts liés : `papygreek/papygreek-grammar` (push 2026-01-07), `erikhenriksson/papygreek-tagger`, `-tokenizer`, `-bert` (2023–2024, MIT). — [API GitHub, recherche « papygreek »](https://api.github.com/search/repositories?q=papygreek)

**PapyGreek–LiGre et LiGre Lemma Bank (2026, données liées)**
- [V] LiGre Lemma Bank : banque de lemmes du grec ancien en RDF (OntoLex-Lemon, classe `Lemma` de LiLa), liste compilée par Colin Swaelens, Francesco Mambrini et Marco Passarotti ; article « From Lemmas to Links: A Lemma Bank for Ancient Greek », LT4HALA 2026, p. 106–111 ; données CC BY-SA 4.0, code MIT ; DOI 10.5281/zenodo.24085996. Dépôt créé le 2026-08-17, poussé le 2026-12-17. — [README ligre_lemmabank](https://github.com/ligre-lod/ligre_lemmabank)
- [V] PapyGreek–LiGre : chaque token de PapyGreek est relié à un lemme LiGre (`lilaOntology:hasLemma`), sur le modèle des corpus LiLa ; DOI 10.5281/zenodo.24089052 ; dépôt créé le 2026-10-26. — [README ligre-lod/papygreek](https://github.com/ligre-lod/papygreek)

**Papyrus annotés automatiquement : Keersmaekers, Trismegistos Words, GLAUx (KU Leuven)**
- [V] Alek Keersmaekers : première annotation automatique complète des papyrus documentaires, « about 4.5 million words of non-literary texts ranging from the 3rd century BC to the 8th century AD » ; interface de recherche : trismegistos.org/words. — [Keersmaekers 2020, §1 et note 2](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)
- [V] GLAUx (« the Greek Language AUtomated ») : plus de 27 millions de tokens en 2021, dont littéraire 23,2 M (Open Greek and Latin, web), papyrologique 4,5 M (IDP), épigraphique 3,2 M « (to be added) » (Packard Humanities Institute). Annotation entièrement automatique, entraînée sur les treebanks manuels. — [Keersmaekers 2021, Table 1 et §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)
- [V] Plateforme www.glaux.be (2024) ; les données « is available for free on GitHub » ; les papyrus sont dans `alekkeersmaekers/dukenlp` et doivent être intégrés à l'infrastructure ; les inscriptions restent à venir. — [Keersmaekers, Pietowski, Van Hal & Depauw 2024, §4–5](https://cit.iict.bas.bg/CIT-2024/v-24-4/10341-Volume24_Issue_4-09_paper.pdf)
- [V] Dépôt de démonstration `perseids-publications/glaux-trees` : licence MIT, dernier push 2022-01-20. — [API GitHub](https://api.github.com/repos/perseids-publications/glaux-trees)
- [NV] Trismegistos Words : base créée à partir du XML du Papyrological Navigator de septembre 2016, avec 18 783 lemmes reconstruits (noms propres exceptés). La page « about » a refusé la consultation directe (HTTP 403). — [trismegistos.org/words/about.php](https://trismegistos.org/words/about.php)

**Pedalion Trees (KU Leuven ; manuel, AGDT)**
- [V] 119 K tokens en 2019, dont « Papyrus texts » 12 K et « (Septuagint) Parts of Genesis » 14 K (POS repris de Kraft 1988) ; produits « in keeping with the guidelines of the Perseus Dependency Treebanks », à partir de versions pré-analysées. — [Keersmaekers et al. 2019, Table 1 et §4.1](https://aclanthology.org/W19-7812.pdf)
- [V] 320 000 tokens en 2021. Dépôt `pedalion/treebanks` : dernier push 2019-08-25, pas de licence déclarée. — [Keersmaekers 2021, §2.2](https://aclanthology.org/2021.lchange-1.6.pdf) ; [API GitHub](https://api.github.com/repos/pedalion/treebanks)

**Autres petits treebanks AGDT recensés par Leuven**
- [V] Gorman (prose, env. 240 K en 2019, « Complies with the AGDT annotation scheme ») ; Harrington (env. 18 K, « a modified version of the AGDT annotation scheme », avec sémantique) ; Aphthonius de Polina Yordanova (env. 7 K, AGDT). — [Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)
- [V-ext] Gorman 2020 = JOHD 6(1):1, DOI 10.5334/johd.13 ; Mambrini 2020 « Daphne Trees ». — [Keersmaekers & Van Hal 2024, bibliographie](https://www.cambridge.org/core/journals/natural-language-engineering/article/creating-a-largescale-diachronic-corpus-resource-automated-parsing-in-the-greek-papyri-and-beyond/C0DB71F2C87CD0CE3B33DE6CD6056C29)

**Papyrus : projet OpenText de Porter & O'Donnell**
- [V] « Porter and O'Donnell (2010) […] tagged forty-five papyrus letters for morphology, syntax, and sociolinguistic and pragmatic information. Their corpus has not yet been publicly released. » — [Keersmaekers 2020, §2.1](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)

**Nouveau Testament : arbres en constituants (GBI, Lowfat, MACULA)**
- [V] Dépôt `biblicalhumanities/greek-new-testament` : « THIS REPOSITORY IS OBSOLETE - This data has moved to the Macula Greek repository ». Il contient les éditions SBLGNT et Nestle1904 « with syntax trees produced by the Global Bible Initiative, and Lowfat trees created from them », plus une transformation du NT PROIEL. Dossiers : `nestle1904`, `nestle1904-lowfat`, `sblgnt`, `sblgnt-lowfat`, `proiel-lowfat`. Dernier push 2024-09-22. — [README greek-new-testament](https://github.com/biblicalhumanities/greek-new-testament)
- [V-ext] Nestle1904 Lowfat : arbres issus d'un balisage © 2014-2015 Global Bible Initiative ; balisage Lowfat © Jonathan Robie et Micheal Palmer (2014-2017), CC-BY-SA ; arbres générés automatiquement puis corrigés à la main ; analyse morphologique et lemmatisation d'Ulrik Sandborg-Petersen (domaine public) ; transcription de Diego Renato dos Santos. — [README nestle1904-lowfat](https://github.com/biblicalhumanities/greek-new-testament/blob/master/syntax-trees/nestle1904-lowfat/README.md)
- [V] MACULA Greek (Clear Bible / Biblica) : « © 2022-2024 by Biblica, Inc is licensed under CC BY 4.0 » ; arbres aux formats Node et Lowfat ; morphologie (`@lemma`, `@pos`, `@morph`, `@person`, `@number`, `@gender`, `@case`, `@voice`, `@tense`, `@mood`) ; sens des mots, cadres sémantiques, référents des participants ; alignement N1904–SBLGNT. Dernier push 2026-09-24 (maintenu). — [LICENSE.md macula-greek](https://github.com/Clear-Bible/macula-greek/blob/main/LICENSE.md) ; [API GitHub](https://api.github.com/repos/Clear-Bible/macula-greek)
- [V-ext] MACULA Greek : textes Nestle1904 et SBLGNT ; formats `lowfat`, `nodes`, TSV (sans arbre) ; domaines sémantiques Louw-Nida via UBS MARBLE. — [README macula-greek](https://github.com/Clear-Bible/macula-greek/blob/main/README.md)
- [NV] Andi Wu indique que GBI construit des treebanks bibliques depuis 2005 et a versé deux jeux d'arbres grecs (Nestle 1904, SBLGNT) en Creative Commons. Conversions Text-Fabric des arbres Lowfat N1904 : Tony Jurg (`tonyjurg/Nestle1904LFT`) et CenterBLC (`centerblc/N1904`), en lien avec la VU Amsterdam. — [Wu, HIPHIL Novum](https://tidsskrift.dk/hiphilnovum/article/download/142738/186440/311520) ; [Nestle1904LFT](https://tonyjurg.github.io/Nestle1904LFT/about.html) ; [VU Amsterdam](https://vu.nl/en/research/greek-new-testament-conversion-project)

**Byzantin : DBBE (Gand)**
- [V] Colin Swaelens, Ilse De Vos, Els Lefever. La Database of Byzantine Book Epigrams compte 12 192 « Occurrences » (transcriptions fidèles, non éditées) et 4 924 « Types » (versions éditées, normalisées). — [Swaelens et al. 2024, §3](https://aclanthology.org/2024.lrec-main.899.pdf)
- [V] Étalon-or de 10 000 tokens tirés des Occurrences, annoté à la main en POS et morphologie complète ; pas d'annotation syntaxique publiée. — [Swaelens, De Vos & Lefever 2023, §3.2](https://aclanthology.org/2023.law-1.1.pdf)
- [V] Même étalon réutilisé pour la lemmatisation et l'analyse morphologique (Findings ACL 2025, p. 7681–7689). — [Swaelens, De Vos & Lefever 2025](https://aclanthology.org/2025.findings-acl.399.pdf)

**Diachronique incluant le byzantin : AthDGC (2026)**
- [V-ext] Lavidas, Nikiforidou, Haug, Kulikov et al., « AthDGC: An Open Diachronic Greek Treebank with Indo-European Parallels », arXiv:2606.15510, v0.4.0 du 29 mai 2026. Huit périodes de l'archaïque au moderne. Pré-annotation Stanza (modèles PROIEL) puis révision manuelle sur la plateforme PROIEL. Publication « PROIEL XML 2.0 only ». « v0.4 is samples-only on the public site » ; aucun décompte de tokens publié. — [AthDGC data paper](https://athdgc.github.io/data_paper.html)

**Corpus lemmatisés sans syntaxe**
- [NV] Diorisis (Vatri & McGillivray 2018) : 820 textes, 10 206 421 mots, d'Homère au Ve s. apr. J.-C. ; lemmatisation désambiguïsée par un étiqueteur POS ; CC BY 4.0 selon le dépôt de Cambridge, « Not specified » selon LINDAT. — [Dépôt Cambridge](https://www.repository.cam.ac.uk/handle/1810/286766) ; [LINDAT](https://lindat.mff.cuni.cz/repository/xmlui/handle/11372/LRT-4769?show=full)
- [V] Exactitude de lemmatisation de Diorisis rapportée : 91 %. — [Keersmaekers 2021, §2.2](https://aclanthology.org/2021.lchange-1.6.pdf)
- [V] Opera Graeca Adnotata (Celano 2024) : 40 M tokens, « all annotated automatically ». — [Swaelens et al. 2025, §2](https://aclanthology.org/2025.findings-acl.399.pdf)

**Inscriptions**
- [NV] Dell'Oro & Celano 2019, « Epigraphic Treebanks: Some Considerations from a Work in Progress » (First Drafts@Classics@) : proposition d'adapter les guidelines AGDT 2.0 aux inscriptions dialectales grecques de Sicile (IGDS I–II de Dubois), avec Arethusa. — [Notice Serval](https://serval.unil.ch/notice/serval:BIB_D01362C9A0BD) ; [PDF CORE](https://core.ac.uk/download/275661949.pdf)
- [NV] I.Sicily / Crossreads (Oxford) : projet de treebank des inscriptions d'I.Sicily (grec, latin, phénico-punique, sikèle, élyme, hébreu), avec une version modifiée d'Arethusa et un outil de conversion annoncé entre trois formalismes. La page est hors ligne (site en migration). — [Crossreads](https://crossreads.web.ox.ac.uk/node/2754571)
- [NV] CEIPoM (Pitts 2022, JOHD 8, DOI 10.5334/johd.65) ne contient pas de grec : osque, ombrien, sud-picène, messapien, vénète, latin épigraphique. Il suit AGDT 2.0 avec écarts (pas de rôle syntaxique pour la ponctuation). — [Pitts 2022](https://doi.org/10.5334/johd.65)

**Corpus parallèle TEITOK (2026)**
- [V-ext] Janssen, Jouravel & Lendvai 2026 (LREC, p. 1553–1561) : collection parallèle centrée sur un texte grec du IVe s. apr. J.-C. reconstruit, avec analyses UD corrigées à la main. — [ACL Anthology 2026.lrec-1.120](https://aclanthology.org/2026.lrec-1.120/)

### Inferences
- Le paysage hors AGDT/PROIEL est presque entièrement dérivé d'AGDT (PapyGreek, Pedalion, Gorman, Harrington, Aphthonius, GLAUx, DBBE). PROIEL n'a qu'un héritier récent (AthDGC) et UD natif n'en a qu'un (PTNK). Une harmonisation vers UD doit donc surtout traiter des variantes d'AGDT 2.0.
- Les seules données manuelles post-classiques non littéraires sont PapyGreek (65,7 K) et les 12 K de papyrus Pedalion : c'est le maillon le plus mince pour évaluer une harmonisation.

### Gaps
- Aucun treebank syntaxique publié d'inscriptions grecques n'a pu être confirmé ; les deux projets identifiés sont [NV].
- Aucun treebank dédié aux dialectes grecs anciens, aucun treebank « Polis » de koinè, aucune ressource syntaxique Chicago Homer n'ont été trouvés (recherches non concluantes, sujet non approfondi).
- Dépôt `mgbilby/aXa-trees` (treebanks du NT annoncés en UD et AGDT) : signalé par un moteur de recherche, introuvable sur GitHub (404). Non vérifié.
- OpenText.org et Cascadia Syntax Graphs : aucune source primaire consultée ; l'article de synthèse de Robie (2017) est inaccessible (HTTP 405).
- Tailles en tokens de MACULA et des arbres Lowfat non relevées.

---

## 2. Schéma d'annotation suivi et modifications explicitement documentées

### Takeaway
PapyGreek est le projet qui documente le mieux ses écarts : AGDT 2.0 (chapitres 1 à 3, pas le 4), plus un document de règles propres couvrant les deux couches (original / régularisé), les abréviations, les lacunes, les noms égyptiens, les numéraux et les formules épistolaires. Leuven modifie AGDT pour l'analyse automatique (coordination, ellipse). DBBE ajoute une seule étiquette. PTNK est UD natif, obtenu par projection depuis l'hébreu.

### Cited Findings

**Sematia (2017) : choix du cadre et couches**
- [V] « The most reasonable solution, in our opinion, was to follow the same framework of annotation also with the papyrological material. In this way we can utilize best practices and an annotation infrastructure in those projects as well as gain maximal synergy between the corpora of literary and documentary texts. » — [Vierros & Henriksson 2017, §1.2](https://jdmdh.episciences.org/1385/pdf)
- [V] « The analysis is performed according to the Guidelines for the annotation of Ancient Greek (see [Bamman and Crane 2008] and [Celano 2014] for versions 1.1 and 2.0, respectively). » Outil : Arethusa sur Perseids. — [Vierros & Henriksson 2017, §1.2](https://jdmdh.episciences.org/1385/pdf)
- [V] Deux couches annotées séparément : « the original layer contains only what has been preserved in the papyrus and in the form the ancient writer wrote them. For abbreviated words, for example, only the part that was written is taken into the original layer to prevent us annotating case inflection that the ancient writer did not produce. The standard layer, on the other hand, includes all the editorial work: the expanded abbreviations, supplements, as well as the standardized forms of misspelled words are all accepted. » — [Vierros & Henriksson 2017, §2.1](https://jdmdh.episciences.org/1385/pdf)
- [V] La couche originale n'est pas diplomatique : « The original layer, in fact, contains some editorial work too, i.e., it does not present a so-called diplomatic transcript » (divisions de mots et diacritiques de l'éditeur conservés, pour la lisibilité et la lemmatisation automatique). — [Vierros & Henriksson 2017, §2.1](https://jdmdh.episciences.org/1385/pdf)
- [V] Tokenisation identique dans les deux couches (« It was important to keep the word count, i.e., keep the tokenization the same in both layers »), avec éléments factices : `A` (abréviation, ex. στερεA), `SU` (supplément), `OM` (omission), `G` (lacune sans supplément, dans les deux couches). — [Vierros & Henriksson 2017, §2.2 et Table 1](https://jdmdh.episciences.org/1385/pdf)
- [V] Une troisième couche « variation » était prévue, car « spelling is not taken into account in the existing Treebank templates ». — [Vierros & Henriksson 2017, §4.1](https://jdmdh.episciences.org/1385/pdf)

**PapyGreek (2021–2026) : schéma et écarts**
- [V] « We have followed the Ancient Greek Dependency Treebank Guidelines 2.0 (Celano 2014) for the morphological and syntactic layer (the advanced syntactic/semantic layer is not included). » — [README papygreek-treebanks](https://github.com/papygreek/papygreek-treebanks/blob/master/README.md)
- [V] « Firstly, we follow the Ancient Greek and Latin Dependency Guidelines 2.0. (but many phenomena occuring in papyri are not described there) […] 2.0 Celano, G. (Chapters 1, 2, and 3; NOT 4) ». Référence d'appoint : guidelines 1.1 (Bamman & Crane 2008) ; pour le latin, guidelines 1.3. — [Guidelines PapyGreek, II.2](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V-ext] Les deux versions du texte ne sont plus deux treebanks mais des attributs suffixés `_orig` et `_reg` sur l'élément `<word>` (ex. `postag_orig`, `postag_reg`). — [Vierros & Henriksson 2021](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.55)
- [V] Règles de couches (guidelines, II.1) :
  - Forme originale reconnaissable : « it should be marked as that form in the original layer (e.g. masculine dative even when a feminine is expected) […] The syntactic label can be marked according to the expected role (e.g. OBJ for indirect object for a word in nominative (pro dative)). »
  - Variante phonologique : « like conjunction ἐπεί written as ἐπί in the original layer, annotate it as the expected form, in this case as conjunction with the lemma ἐπεί (and label AuxC, not AuxP). »
  - Abréviations : « the morphological case should be left unmarked (----), if the case ending is not visible. If the word is abbreviated with a symbol […] only the lemma should be given (with part-of-speech and gender). »
  - Mots raturés par le scripteur : annotés dans la couche originale, « but not attached to the main syntactic tree » ; non annotés dans la couche régularisée.
  - Mots partiellement conservés : « annotate according to what can securely be said ».
  - Texte omis ⟨abc⟩ : pas de morphologie ni de lemme dans la couche originale ; texte superflu {abc} : laissé hors de la couche régularisée.
  — [Guidelines PapyGreek, II.1](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Données morphologiques : d'abord proposées par Morpheus dans Arethusa, puis « automatically parsed morphological data by Alek Keersmaekers, for which occasional corrections have been done ». Chaque texte passe par une relecture (comité : Marja Vierros et Polina Yordanova). — [README papygreek-treebanks](https://github.com/papygreek/papygreek-treebanks/blob/master/README.md)

**Keersmaekers / GLAUx : AGDT 2.0 automatique, modifié pour l'analyse**
- [V] « The morphological annotation is consistent with the (2.0 version) tag set of the AGDT » ; syntaxe « consistent with the AGDT (2.0) guidelines ». — [Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)
- [V] Couches original / régularisé côté Leuven : « Each token was assigned an 'original' form […] and a 'regularized' form […]. For part-of-speech/morphology tagging the regularized version will be chosen when only the spelling is corrected, while the original version will be used in the case of morphological corrections […]. For lemmatization and syntactic parsing, the regularized version of the token was used in all cases ». — [Keersmaekers 2020, §4.1](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)
- [V] Dans GLAUx, la morphologie « originale » est reconstruite par règles à partir de l'analyse de la forme standard (exemple Μάρων / Μάρωνος après παρά). — [Keersmaekers 2021, §3 « Problems », sous-section sur les variantes textuelles](https://aclanthology.org/2021.lchange-1.6.pdf)
- [V-ext] Modifications du format AGDT pour l'analyseur (Keersmaekers & Van Hal 2024) : coordination réécrite avec les conjoints comme têtes et suppression des suffixes `_CO` ; modifieurs partagés rattachés au premier conjoint, « unlike the AGDT style, which attaches shared modifiers to the coordinating conjunction » ; ellipses à nœuds artificiels remplacées par des étiquettes composites (ex. PRED/SBJ) ; lacunes des papyrus remplacées par un token factice, mots sans relation claire rattachés à la racine en ExD. — [Keersmaekers & Van Hal 2024, §4–5](https://www.cambridge.org/core/journals/natural-language-engineering/article/creating-a-largescale-diachronic-corpus-resource-automated-parsing-in-the-greek-papyri-and-beyond/C0DB71F2C87CD0CE3B33DE6CD6056C29)
- [V] Première version de ce test : rattacher les nœuds coordonnés à un conjoint précédent avec la relation « CO », « in a way comparable to the style of annotation of the Universal Dependencies project », gain de 5 à 6 points de LAS global. — [Keersmaekers et al. 2019, §3](https://aclanthology.org/W19-7812.pdf)

**DBBE**
- [V] « This evaluation set has been manually annotated, following the AGDT annotation guidelines (Celano, 2018), so that the DBBE, when eventually annotated, is complementary to the existing resources. » — [Swaelens, De Vos & Lefever 2023, §3.2](https://aclanthology.org/2023.law-1.1.pdf)
- [V] Seul ajout : « we saw it necessary to add one label to the AGDT label set, namely missing », pour les lacunes notées (...) dans les transcriptions de manuscrits. — [Swaelens, De Vos & Lefever 2023, §3.2](https://aclanthology.org/2023.law-1.1.pdf)

**PTNK**
- [V] Arbres projetés depuis le treebank hébreu par alignement de lemmes (Eflomal), puis réécritures systématiques par requêtes dans Arborator-Grew et correction manuelle de toutes les phrases par l'un de deux éditeurs. Kappa de Cohen entre projection initiale et version finale : 0,580 (têtes), 0,503 (étiquettes). — [Swanson, Bussert & Tyers 2024, §3](https://aclanthology.org/2024.lrec-main.1145.pdf)
- [V] Accord inter-annotateurs sur Ruth 2–4 : 0,868 (têtes), 0,813 (étiquettes) ; les auteurs concluent que ce dernier score « suggests that it may be advisable to expand and clarify some of the Ancient Greek-specific annotation guidelines ». — [Swanson, Bussert & Tyers 2024, §4](https://aclanthology.org/2024.lrec-main.1145.pdf)

**Arbres du NT**
- [V-ext] Lowfat : éléments `<sentence>`, `<wg>` (groupe de mots), `<w>` ; `wg/@class` = np, cl, pp, vp, adjp, advp, nump, adv, conj ; `@role` = s, v, vc, o, p, io, o2, adv ; les mots portent `head`, `lemma`, `case`, `tense`, `voice`, `mood`. Environ deux fois moins d'éléments et trois fois moins d'attributs que les arbres GBI équivalents. — [README nestle1904-lowfat](https://github.com/biblicalhumanities/greek-new-testament/blob/master/syntax-trees/nestle1904-lowfat/README.md)

**AthDGC**
- [V-ext] Adopte « the PROIEL XML 2.0 schema verbatim » ; le validateur prévu « rejects UD-style labels such as nsubj and dobj ». — [AthDGC data paper](https://athdgc.github.io/data_paper.html)

### Inferences
- « Deux couches » ne recouvre pas la même chose selon les projets : Sematia = deux treebanks alignés par identifiants de mots ; PapyGreek = un XML à attributs doublés ; Leuven = choix dynamique de la forme par tâche, syntaxe toujours sur la forme régularisée. Une cible UD devra décider où loger la forme originale (MISC, ou attributs de type `CorrectForm`) et laquelle des deux morphologies va dans FEATS.
- Les éléments factices de Sematia (A, SU, OM, G), l'étiquette `missing` de DBBE et le token factice de lacune de Leuven sont trois solutions non alignées au même problème matériel.

### Gaps
- Texte intégral de Vierros 2018 (Sematia, Digital Papyrology II) non consulté.
- Version exacte et contenu détaillé des guidelines d'adaptation épigraphique de Dell'Oro & Celano non vérifiés.
- Documentation du schéma GBI d'origine et de son rapport à Lowfat non consultée.

---

## 3. Règles de lemmatisation, de POS/morphologie et de syntaxe

### Takeaway
Tous les projets de lignée AGDT partagent l'étiquette morphologique à neuf positions et les lemmes de type LSJ/Morpheus, mais divergent sur des points précis : numéraux, participes et infinitifs comme classes, sous-classes de pronoms, lemme des adverbes, des comparatifs irréguliers et des formes dialectales, noms propres non grecs. En syntaxe, PapyGreek fixe des conventions absentes d'AGDT 2.0 (apposition restrictive, formules épistolaires, datations, patronymes).

### Cited Findings

**Tableau de synthèse (tous les éléments sont sourcés dans les puces qui suivent)**

| Niveau | PapyGreek (manuel) | Keersmaekers 2020 / GLAUx (auto) | DBBE (étalon-or) | PTNK (UD) | Lowfat / MACULA (NT) |
|---|---|---|---|---|---|
| Lemme de référence | Morpheus + dictionnaire (LSJ) ; Trismegistos People/Places pour les noms | LSJ + Morpheus ; noms de Trismegistos People | Forme attique, degré positif | Lemmes de J. Barach (GreekDoc) | Sandborg-Petersen (N1904) |
| Étiquettes POS/morph | Chaîne AGDT à 9 positions | AGDT 2.0 ; en 2020 jeu modifié | 9 positions AGDT + `missing` | UPOS + FEATS, pas d'XPOS | `@pos`, `@morph` et traits séparés |
| Syntaxe | AGDT 2.0 ch. 3 + règles propres | AGDT 2.0, reformaté pour l'analyseur | aucune | UD, sous-relations propres | constituants + rôles |

**Lemmatisation**
- [V] Sematia : Arethusa « employs the [Morpheus] tool in providing each word with a lemma and with morphological analysis […] the human annotator must evaluate the correctness of the analyses where several options are possible in the case of homonyms and add forms in cases where the tool does not recognize the lemma (e.g. many Egyptian names in the papyri). » — [Vierros & Henriksson 2017, §1.2](https://jdmdh.episciences.org/1385/pdf)
- [V] PapyGreek, adverbes : « the lemma for an adverb should be the corresponding adjective/pronoun lemma (in masc.sg) (cf. Guidelines 2.0 chapter 2.6); this applies also to neuter adjective accusative forms used as adverbs. » — [Guidelines PapyGreek, « Adverbs »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] PapyGreek, noms de mois égyptiens : « No accent in lemma (not an integrated loanword and never inflected). This has not been applied totally systematically! », genre et cas « undefined ». Noms de personnes et de lieux non grecs : « check the lemma from Trismegistos People, no accent, but spiritus according to TM ». — [Guidelines PapyGreek, « Names »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] PapyGreek, numéraux en chiffres : « When the numeral is written with numeric symbol, not as a word, the lemma is just the letter symbol (e.g. γ). » — [Guidelines PapyGreek, « Numerals »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] PapyGreek, comparatifs irréguliers : « check the dictionary: if there is an entry for comp./sup. form, that can be given as lemma, always good option to give the positive form as lemma (if it exists) » (κρείσσων et πλείων admis comme lemmes). — [Guidelines PapyGreek, « Questions »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] PapyGreek, pronoms personnels : « for 1st person singular and plural the lemma is ἐγώ and for the 2nd person singular and plural the lemma is σύ. » Lemmes des tokens artificiels facultatifs : « They are not required, and usually it is better not to guess. » — [Guidelines PapyGreek, « Questions »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Keersmaekers 2020 : lemmatiseur Lemming avec « all lemmas included in the Liddell-Scott-Jones Greek-English Lexicon », contraint par Morpheus ; exactitude 0,969 puis 0,985 (1 150/1 167). Vocabulaire de Morpheus étendu à la main (emprunts latins, ex. ποταμοφυλακίς). — [Keersmaekers 2020, §4.3 et §5](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)
- [V] GLAUx : « The lemmas are generally consistent with the LSJ lexicon as well as the lemmas included in the Morpheus codebase (which is largely based on LSJ). » Exactitude 0,969 à 0,980. En 2024 : « We are currently improving the quality of the lemmatization by removing inconsistencies ». — [Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf) ; [Keersmaekers et al. 2024, §3.3](https://cit.iict.bas.bg/CIT-2024/v-24-4/10341-Volume24_Issue_4-09_paper.pdf)
- [V-ext] Trismegistos Words : noms propres de Trismegistos People ajoutés au dictionnaire de Lemming ; exactitude d'environ 99 % (2130/2158) ; la version en ligne « still uses only the regularized version for automated analysis ». — [Keersmaekers & Depauw, Classics@](https://classics-at.chs.harvard.edu/bringing-together-linguistics-and-social-history-in-automated-text-analysis-of-greek-papyri/)
- [V] DBBE, conventions de l'étalon-or révélées par l'analyse d'erreurs : forme attique du lemme (νοῦς et non νόος ; συντάσσω et non συντάττω) ; mais « our gold standard contains the more general form βύβλος » là où les outils donnent βίβλος ; « The gold standard returns the positive grade of every adjective as lemma » (ἀγαθός pour ἀρίστης), alors que ἄριστος « is in fact a headword in the reference dictionary », d'où « relaxation of the evaluation might be inevitable ». — [Swaelens et al. 2024, §5](https://aclanthology.org/2024.lrec-main.899.pdf)
- [V] LiGre : liste de lemmes « based on the Ancient Greek WordNet (AGWN), whose lemmas were partly generated automatically. It therefore contains errors » ; 99,8 % des lemmes s'écrivent comme une entrée du LSJ (lien vers Logeion) ; « Most proper nouns are not distinguished from common nouns » ; variantes d'écriture (WR) et variantes de lemme (LV) regroupées. — [README ligre_lemmabank](https://github.com/ligre-lod/ligre_lemmabank)
- [V] Liaison PapyGreek–LiGre : « The lemma is PapyGreek's regularized lemma, so a misspelled form still links to its standard lemma. » Restent non reliés surtout « personal and place names and alphabetic numerals ». — [README ligre-lod/papygreek](https://github.com/ligre-lod/papygreek)
- [V] PTNK : lemmes repris du site GreekDoc, où chaque mot renvoie à une entrée de lexique (« headword, morphological features, and translations »). — [Swanson, Bussert & Tyers 2024, §2](https://aclanthology.org/2024.lrec-main.1145.pdf)

**POS et morphologie**
- [V] Sematia / PapyGreek : « The "postag" is a nine-place string marking each lemma with 1) part of speech 2) person 3) number 4) tense 5) mood 6) voice 7) gender 8) case 9) the degree of comparison ». La clé PapyGreek liste les POS : noun (n), verb (v), participle (t), adjective (a), adverb (d), article (l), particle (g), conjunction (c), preposition (r), pronoun (p), numeral (m), exclamation (e), punctuation. — [Vierros & Henriksson 2017, §1.2](https://jdmdh.episciences.org/1385/pdf) ; [Clé POSTAG PapyGreek](https://docs.google.com/document/d/1hzrAkSwhTcHVBnJSOJ28j6PP1vPP9MiQo5Zj989dttc/edit?usp=sharing)
- [V] PapyGreek, écart à AGDT 2.0 sur les pronoms : la section morphologique est suivie « with exception to the notations .R or .I for relative and interrogative pronouns, which are not applied in the project ». — [Guidelines PapyGreek, II.2](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] PapyGreek, numéraux : « POS is 'numeral' for both cardinal and ordinal numbers (in contrast with AGDT 2.0. Guidelines). » — [Guidelines PapyGreek, « Numerals »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] PapyGreek, δέ et καί : « tagged as "conj" (c) when they are used as coordinating conjunctions (relation COORD) and "adv" (d) when they are used as adverbs ». Article sans nom (type οἱ ἀμφί τινα, ὁ μέν… ὁ δέ) : « morphologically annotated as pronoun with the lemma "ὁ" ». — [Guidelines PapyGreek, « Coordination » et « Article + prepositional phrase »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] PapyGreek, genre des pronoms de 2e personne : à marquer quand il est déterminable, bien que le grec ne le distingue pas morphologiquement. Formule d'adieu : « to be taken morphologically as imperative, even when it could be interpreted as optative ». — [Guidelines PapyGreek, « Pronouns and gender » et « Greeting and farewell formulas »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Keersmaekers 2020, jeu d'étiquettes modifié par rapport à AGDT : « I assigned participles and infinitives to unique word classes instead of considering them as a verbal 'mood', and divided pronouns into several subclasses instead of considering them as adjectives—and I also made some minor changes within morphological categories (e.g. 'medio-passive' present and perfect verbs were called 'middle'). » Classes : nom, adjectif, verbe, article, pronom personnel / démonstratif / indéfini / relatif / interrogatif, numéral, adverbe, préposition, conjonction, particule, interjection. — [Keersmaekers 2020, notes 18 et 21](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)
- [V] Keersmaekers 2020, tokenisation : μέντοι traité comme un seul mot ; crase (κἀμοί) non scindée, étiquetée comme le mot de plus fort contenu sémantique, « although it might be preferable to divide these combinations into two tokens ». Sematia suit au contraire les règles de tokenisation d'Arethusa pour la crase. — [Keersmaekers 2020, note 13](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf) ; [Vierros & Henriksson 2017, §2.3.4](https://jdmdh.episciences.org/1385/pdf)
- [V] Keersmaekers 2020, cas ambigus entre graphie et morphologie (υἱῶ corrigé en υἱοῦ) : « the best possible option is to provide both the 'original' tag 'dative' and the 'corrected' tag 'genitive' ». — [Keersmaekers 2020, note 14](https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf)
- [V] GLAUx : catégories personne, nombre, temps/aspect, mode, voix, genre, cas, degré ; classes « nouns, adjectives, verbs, adverbs, pronouns, conjunctions, prepositions, numerals, articles and interjections ». Exactitude moyenne de l'étiquette complète : 0,945. — [Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)
- [V] DBBE : étiquette à neuf positions, « more than 1,200 labels » ; accord inter-annotateurs (trois annotateurs, env. 1 000 tokens, kappa de Fleiss) supérieur à 90 % pour le POS. — [Swaelens, De Vos & Lefever 2023, §3.2](https://aclanthology.org/2023.law-1.1.pdf)

**Syntaxe : conventions propres à PapyGreek**
- [V] Apposition : « Restrictive apposition (RA) = ATR » (titres, épithètes : βασιλεῖ Πτολεμαίωι) ; « Non-restrictive apposition (NRA) = APOS ». — [Guidelines PapyGreek, « Apposition »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Coordination : « if several coordinators, only the final is COORD, and others AuxY » ; attribut ou sujet partagé rattaché au coordonnant « WITHOUT the label _CO. (NB. Some older annotations may have the label _CO in these cases; to be cleaned up later) ». μέν… δέ : δέ coordonnant, μέν dépend de δέ en AuxY « [as of 11/2018] ». — [Guidelines PapyGreek, « Coordination »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Formule de salutation (X au nominatif, Y au datif, χαίρειν) : prédicat elliptique, « X= SBJ, Y=OBJ, χαίρειν=OBJ ». Adresse, auteur et « sujet » de la lettre (souvent au verso) : ExD. Dates hors texte : ExD avec ellipse d'un verbe, année et mois en ADV. Discours direct : ExD pour le verbe tête de l'énoncé rapporté. — [Guidelines PapyGreek, « Greeting and farewell formulas », « Addressee », « Datings », « Direct speech »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Noms : patronyme au génitif sans token artificiel (« we do not introduce an aT for the missing word 'son' or 'daughter' even if that would be the most correct interpretation ») ; alias ὁ καί : article en ATR et conjonction en AuxZ sous le second nom ; noms latins : praenomen et nomen dépendent du cognomen en ATR. — [Guidelines PapyGreek, « Names »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Prix et mesures : « add artificial token for COORD (24 drachmae [and] 2 obols) » ; numéraux multiples sans coordonnant : tous dépendent de la tête en ATR. — [Guidelines PapyGreek, « Questions » et « Numerals »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Arguments : sujet grammatical du passif = SBJ, agent = OBJ ; περί + génitif = OBJ avec les verbes d'écriture et d'information ; infinitif = SBJ avec χρή, δεῖ, δύνατον εἶναι. — [Guidelines PapyGreek, « Subject in passive constructions », « Prepositional phrase (PP) as OBJ », « Impersonal verbs »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)
- [V] Incohérence d'AGDT relevée par PapyGreek : pour πλήρης + génitif, le génitif est ATR, mais « this has not been consistently annotated in the AGDT - other examples include ADV and OBJ ». — [Guidelines PapyGreek, « Πλήρης + gen. »](https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit)

**Syntaxe : PTNK (UD) et limites du schéma AGDT**
- [V] PTNK, écarts hébreu → grec traités par règles : `compound:smixut` → `nmod:poss` quand le dépendant est au génitif ; πᾶς réanalysé en `amod` du nom ; pronom relatif projeté comme `mark` requalifié en `nsubj`/`obj` selon le cas ; exemple avec datif en `iobj` (τῷ Ἰακώβ). — [Swanson, Bussert & Tyers 2024, §3.1–3.3](https://aclanthology.org/2024.lrec-main.1145.pdf)
- [V] Limite d'AGDT pour le grec tardif : l'évolution de ἵνα (finale → complétive) produit des exemples « highly problematic for the annotation format of the AGDT, in which a strict distinction is made between complement clauses and adverbial clauses ». — [Keersmaekers 2021, §3 « Problems », sous-section sur les constructions ambiguës](https://aclanthology.org/2021.lchange-1.6.pdf)

### Inferences
- Trois décisions de lemmatisation divergent entre projets et sont à trancher dans une harmonisation : (a) lemme de l'adverbe (adjectif chez PapyGreek, selon AGDT 2.0 §2.6) ; (b) comparatifs et superlatifs irréguliers (positif obligatoire chez DBBE, entrée du dictionnaire admise chez PapyGreek) ; (c) variante dialectale du lemme (attique chez DBBE, mais βύβλος ; forme LSJ/Morpheus chez Leuven).
- Les noms propres non grecs sont le point faible commun : sans accent chez PapyGreek, issus de Trismegistos chez Leuven, non reliés dans LiGre, mal étiquetés par les outils (75,5 % d'exactitude POS sur les noms propres selon Keersmaekers & Depauw [V-ext]).
- La conversion vers UD des conventions PapyGreek demandera des règles dédiées : ExD épistolaires, tokens artificiels, apposition restrictive en ATR (à répartir entre `flat`, `appos`, `nmod`), patronymes sans tête.

### Gaps
- Aucune description publiée du jeu d'étiquettes et des conventions de lemme de Sandborg-Petersen (N1904) ni de MACULA n'a été lue.
- Le document « PapyGreek instructions » lié depuis les guidelines n'a pas été consulté.
- Les valeurs exactes des positions voix et nombre dans la clé POSTAG (lettres) ne sont pas toutes explicites dans l'export texte.

---

## 4. Ce que les projets disent de la compatibilité, de l'harmonisation et de la conversion

### Takeaway
Les efforts d'harmonisation effectifs sont ceux de Leuven : conversion par règles de PROIEL et de Harrington vers AGDT, corrections d'homogénéisation sur environ 120 K tokens, passage à UD annoncé depuis 2021 et toujours « à venir » en 2024. PapyGreek a choisi AGDT contre UD pour la comparabilité, et juge la conversion faisable. En 2026, l'harmonisation des lemmes prend la forme de données liées (LiGre), tandis qu'AthDGC déclare UD incompatible avec PROIEL.

### Cited Findings

**Leuven : conversion vers le « format majoritaire » et homogénéisation**
- [V] « The annotation styles of both the PROIEL treebank—whose set of syntactic labels is slightly more extensive than the set used in the Perseus treebanks, given that, for instance, special labels are for instance assigned to 'agent' and indirect objects (see Haug, 2010)—and the Harrington treebank were automatically converted to the Perseus standards on the basis of a rule-based method. » — [Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)
- [V] « An important goal of our research is to make the existing treebank data available more homogeneous, since the number of different annotators and standards has led to a large number of inconsistencies. » — [Keersmaekers et al. 2019, §3](https://aclanthology.org/W19-7812.pdf)
- [V] Corrections publiées sur github.com/pedalion/treebanks : « most suggestions are made for purposes of homogenisation. As it is a work in progress, it is safe to say that this file might also contain a number of changes for the worse. The current release version contains modifications of ca. 120K tokens. » — [Keersmaekers et al. 2019, §4.2](https://aclanthology.org/W19-7812.pdf)
- [V-ext] « we chose to convert the PROIEL treebanks to the majority format (AGDT) » ; pour Harrington, où « dependents are annotated with the semantic role they express », la distinction OBJ/ADV a été réintroduite semi-manuellement d'après le lemme de la tête. Les auteurs décrivent leur corpus comme un travail en cours, non entièrement homogénéisé. — [Keersmaekers & Van Hal 2024, §4.1](https://www.cambridge.org/core/journals/natural-language-engineering/article/creating-a-largescale-diachronic-corpus-resource-automated-parsing-in-the-greek-papyri-and-beyond/C0DB71F2C87CD0CE3B33DE6CD6056C29)
- [V-ext] Poids de PROIEL une fois converti : son retrait fait baisser le LAS sur les papyrus de 0,043. La reconversion du format modifié vers AGDT ne retrouve les mêmes têtes que dans 94 % des cas. — [Keersmaekers & Van Hal 2024, §5](https://www.cambridge.org/core/journals/natural-language-engineering/article/creating-a-largescale-diachronic-corpus-resource-automated-parsing-in-the-greek-papyri-and-beyond/C0DB71F2C87CD0CE3B33DE6CD6056C29)
- [V-ext] Incohérences d'annotation relevées dans l'analyse d'erreurs : rattachement des particules, sens de l'apposition, article tête ou dépendant ; confusion la plus fréquente ADV/OBJ (28 cas sur 277), distinction jugée « rather contentious in linguistics ». — [Keersmaekers & Van Hal 2024, §5.2](https://www.cambridge.org/core/journals/natural-language-engineering/article/creating-a-largescale-diachronic-corpus-resource-automated-parsing-in-the-greek-papyri-and-beyond/C0DB71F2C87CD0CE3B33DE6CD6056C29)
- [V-ext] Classics@ : « these data inevitably contain a large number of inconsistent annotations » ; les auteurs évoquent « the difficulties of coming up with a clear and unambiguous annotation format for Greek syntax ». — [Keersmaekers & Depauw, Classics@](https://classics-at.chs.harvard.edu/bringing-together-linguistics-and-social-history-in-automated-text-analysis-of-greek-papyri/)

**Leuven : position sur UD**
- [V] « While the AGDT annotation format was used for historical reasons (most treebank projects of Greek are based on this format), in the future we plan to move to UD (Nivre et al., 2016), which is the annotation standard that is currently widely supported by the broader NLP community. » — [Keersmaekers 2021, §2.4](https://aclanthology.org/2021.lchange-1.6.pdf)
- [V-ext] Les treebanks UD « only account for 30% of the total » des données manuelles et « not a single papyrus text » n'est en UD ; conclusion : « We are also collaborating with other scholars in the Perseus and Perseids projects to provide a version of our data in Universal Dependencies format. » — [Keersmaekers & Van Hal 2024, §4.1 et §7](https://www.cambridge.org/core/journals/natural-language-engineering/article/creating-a-largescale-diachronic-corpus-resource-automated-parsing-in-the-greek-papyri-and-beyond/C0DB71F2C87CD0CE3B33DE6CD6056C29)
- [V] En 2024, toujours au futur : « In the future, we aim to address some inconsistencies in our training data by improving our homogenization efforts. Next, we plan to transition to the Universal Dependencies annotation standard, which has wider support. » — [Keersmaekers et al. 2024, §3.4](https://cit.iict.bas.bg/CIT-2024/v-24-4/10341-Volume24_Issue_4-09_paper.pdf)

**PapyGreek : choix d'AGDT contre UD**
- [V-ext] « We decided to use the AGDT formalism instead of UD », pour rester comparable aux autres genres du grec ancien alors disponibles en AGDT ; la conversion entre formalismes XML est présentée comme « potentially a trivial task » (renvoi à Celano 2019). — [Vierros & Henriksson 2021, « Reuse potential »](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.55)
- [V] Leuven décrit Sematia comme suivant AGDT « (with some minor modifications) ». — [Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)

**DBBE**
- [V] Choix d'AGDT motivé par la complémentarité avec l'existant (citation en section 2). Le même article affirme : « All of the above mentioned treebanks make use of or have extended the Universal Dependencies » et « This label set follows […] the Universal Dependencies label set ». — [Swaelens, De Vos & Lefever 2023, §2 et §3.2](https://aclanthology.org/2023.law-1.1.pdf)

**Harmonisation des lemmes par données liées (2026)**
- [V] LiGre applique au grec les conventions de LiLa (latin) et relie déjà un corpus (PapyGreek) et deux ressources lexicales (IGVLL, Wikidata), plus LSJ via Logeion. Corrections versionnées, IRIs persistants, lemmes fusionnés conservés avec `owl:deprecated` et `dcterms:isReplacedBy`. — [README ligre_lemmabank](https://github.com/ligre-lod/ligre_lemmabank)

**AthDGC (2026)**
- [V-ext] AGDT et Pedalion utilisent « different relation inventories from PROIEL » et ne sont pas réingérés ; UD est décrit comme un « alternative treebanking framework whose label inventory is incompatible with PROIEL » ; aucune correspondance entre schémas n'est fournie. — [AthDGC data paper](https://athdgc.github.io/data_paper.html)

**Inscriptions**
- [NV] Dell'Oro & Celano posent la question : « should we remain as close as possible to the actual epigraphic text, or represent it in an interpreted and normalized version? », et annoncent « a complement to the already existing Guidelines ». Crossreads annonce un outil de conversion entre trois formalismes. — [PDF CORE](https://core.ac.uk/download/275661949.pdf) ; [Crossreads](https://crossreads.web.ox.ac.uk/node/2754571)

### Inferences
- L'affirmation de Swaelens et al. 2023 selon laquelle tous les treebanks cités utilisent ou étendent UD est inexacte au regard des sources primaires : Gorman, Pedalion et PapyGreek sont en AGDT, et seuls AGDT et PROIEL ont une version UD. À ne pas reprendre telle quelle.
- La direction de conversion pratiquée jusqu'ici est PROIEL → AGDT (Leuven), jamais AGDT → PROIEL. Un article visant UD comme pivot propose donc une troisième voie qu'aucun projet de ce périmètre n'a encore réalisée pour les papyrus.
- Le jugement « potentially a trivial task » de PapyGreek sur la conversion contraste avec le constat de Leuven (94 % de têtes retrouvées après aller-retour sur un simple reformatage) : la conversion de schéma est mécanisable, la résorption des incohérences d'annotation ne l'est pas.

### Gaps
- Aucune version UD de GLAUx, des arbres Pedalion ou de PapyGreek n'a été trouvée en décembre 2026 ; l'état de la collaboration annoncée avec Perseus/Perseids est inconnu.
- Les règles de conversion PROIEL → AGDT de Leuven ne semblent pas publiées sous forme documentée (non trouvé).
- Contenu de l'article LiGre (LT4HALA 2026) non lu : seule la documentation du dépôt l'a été.

---

## 5. Arbres en constituants du Nouveau Testament : ont-ils été convertis en dépendances ou en UD, et par qui ?

### Takeaway
Aucune conversion publiée des arbres GBI / Lowfat / MACULA Greek (ni d'OpenText ou de Cascadia) vers les dépendances ou vers UD n'a été trouvée. La seule conversion documentée va dans l'autre sens : le NT PROIEL (dépendances) transformé en Lowfat par Jonathan Robie. Le NT n'existe en UD que par la conversion de PROIEL (texte de Tischendorf).

### Cited Findings
- [V] Conversion dépendances → constituants : « Lowfat trees derived from the PROIEL Treebank using proiel2lowfat.xquery. This provides a "second opinion" on the GBI analysis by converting from two very different frameworks to Lowfat and illustrates the fact that dependency trees can be converted to constituency (and vice versa) provided the analysis is consistent and well conceived. » Couverture incomplète du NT. — [README proiel-lowfat](https://github.com/biblicalhumanities/greek-new-testament/blob/master/syntax-trees/proiel-lowfat/README.md)
- [V-ext] Ni le README de MACULA Greek ni celui de Nestle1904 Lowfat ne mentionnent de grammaire de dépendance ou UD. — [README macula-greek](https://github.com/Clear-Bible/macula-greek/blob/main/README.md) ; [README nestle1904-lowfat](https://github.com/biblicalhumanities/greek-new-testament/blob/master/syntax-trees/nestle1904-lowfat/README.md)
- [V] Précédent pour l'hébreu : UD_Ancient_Hebrew-PTNK tire ses dépendances, générées avec VISL CG-3 et vérifiées par Daniel Swanson, en grande partie du treebank en constituants MACULA Hebrew. La voie constituants MACULA → UD a donc été pratiquée par la même équipe, mais pas pour le grec. — [README UD_Ancient_Hebrew-PTNK](https://github.com/UniversalDependencies/UD_Ancient_Hebrew-PTNK/blob/master/README.md)
- [V] Pour la Septante, PTNK n'a pas converti d'arbres grecs existants : projection depuis l'hébreu. — [Swanson, Bussert & Tyers 2024, §3](https://aclanthology.org/2024.lrec-main.1145.pdf)
- [NV] Les conversions Text-Fabric (Tony Jurg ; CenterBLC) conservent la structure en constituants Lowfat ; UD_Ancient_Greek-PROIEL repose sur l'Editio Octava de Tischendorf. — [Nestle1904LFT](https://tonyjurg.github.io/Nestle1904LFT/about.html) ; [UD Ancient Greek PROIEL](https://universaldependencies.org/treebanks/grc_proiel)
- [V] Leuven renvoie, pour un panorama incluant les treebanks en constituants, à « Robie, 2017 ». — [Keersmaekers et al. 2019, §2](https://aclanthology.org/W19-7812.pdf)

### Inferences
- Les arbres Lowfat portent un attribut `head` sur les mots et des rôles de proposition (s, v, o, io, adv, p) : une dérivation vers des dépendances est techniquement à portée, mais personne ne l'a publiée pour le grec. C'est une lacune que l'article pourrait signaler.
- Le NT est le seul texte disponible dans les deux paradigmes (PROIEL en dépendances, GBI/MACULA en constituants) et sur des éditions différentes (Tischendorf, Nestle 1904, SBLGNT) : terrain d'essai naturel pour une harmonisation, avec un problème d'alignement d'éditions en plus.

### Gaps
- OpenText.org et Cascadia Syntax Graphs : modèle d'annotation, licence et éventuelles conversions non vérifiés.
- Robie 2017, « Nine Kinds of Ancient Greek Treebanks » (Open Linguistics 3) : non consulté ; pages et DOI à vérifier.
- Recherche de conversion UD des arbres du NT limitée à deux requêtes web et aux README : absence de preuve, pas preuve d'absence.

---

## Bibliographie (données pour BibTeX)

Statut entre crochets : [V] référence contrôlée sur le document, [V-ext] contrôlée par extraction de la page, [NV] à vérifier.

**Papyrus**
- [V] Vierros, Marja & Henriksson, Erik (2017). « Preprocessing Greek Papyri for Linguistic Annotation ». *Journal of Data Mining and Digital Humanities*, Special Issue on Computer-Aided Processing of Intertextuality in Ancient Languages. DOI 10.46298/jdmdh.1385. https://jdmdh.episciences.org/1385 (HAL hal-01279493v2).
- [NV pour les pages] Vierros, Marja (2018). « Linguistic Annotation of the Digital Papyrological Corpus: Sematia ». In N. Reggiani (éd.), *Digital Papyrology II: Case Studies on the Digital Edition of Ancient Greek Papyri*. Berlin/Boston : De Gruyter, p. 105–118 (début p. 105 confirmé ; fin déduite). DOI 10.1515/9783110547450-006. Volume en accès ouvert : https://library.oapen.org/bitstream/20.500.12657/27410/1/9783110547450.pdf
- [V-ext] Vierros, Marja & Henriksson, Erik (2021). « PapyGreek Treebanks: A Dataset of Linguistically Annotated Greek Documentary Papyri ». *Journal of Open Humanities Data* 7 : 26. DOI 10.5334/johd.55. Données : DOI 10.5281/zenodo.5074307 ; https://github.com/papygreek/papygreek-treebanks (v3.0, 10 octobre 2023).
- [V] PapyGreek team (Vierros, M. & Yordanova, P., contributrices principales) (2018–2026). *Sematia/PapyGreek and Papyrus Annotation (AGDT) Guidelines v.1*. Document en ligne, consulté le 18 décembre 2026. https://docs.google.com/document/d/1bqZaRU2E_Ixg6Z3s9qcY4EWN6DB1k5C3I4Vgs7vSsh4/edit
- [V] Keersmaekers, Alek (2020). « Creating a richly annotated corpus of papyrological Greek: The possibilities of natural language processing approaches to a highly inflected historical language ». *Digital Scholarship in the Humanities* 35(1) : 67–82 (en ligne 2019). DOI 10.1093/llc/fqz004. Prépublication : https://wwwling.arts.kuleuven.be/qlvl/prints/Keersmaekers_9999draft_annotated_corpus_papyrological_Greek.pdf
- [NV] Keersmaekers, Alek (2020). *A Computational Approach to the Greek Papyri* (sous-titre éventuel à vérifier). Thèse de doctorat, KU Leuven. Cité d'après la bibliographie de Keersmaekers & Van Hal 2024.
- [V-ext, année et volume NV] Keersmaekers, Alek & Depauw, Mark. « Bringing Together Linguistics and Social History in Automated Text Analysis of Greek Papyri ». *Classics@* (annoncé vol. 18 ; la page affiche vol. 20). https://classics-at.chs.harvard.edu/bringing-together-linguistics-and-social-history-in-automated-text-analysis-of-greek-papyri/
- [V] Keersmaekers, Alek ; Mercelis, Wouter ; Swaelens, Colin ; Van Hal, Toon (2019). « Creating, Enriching and Valorizing Treebanks of Ancient Greek: the ongoing Pedalion-project ». *Proceedings of the 18th International Workshop on Treebanks and Linguistic Theories (TLT, SyntaxFest 2019)*, Paris, p. 109–117. https://aclanthology.org/W19-7812
- [V] Keersmaekers, Alek (2021). « The GLAUx corpus: methodological issues in designing a long-term, diverse, multi-layered corpus of Ancient Greek ». *Proceedings of the 2nd International Workshop on Computational Approaches to Historical Language Change (LChange 2021)*, p. 39–50. DOI 10.18653/v1/2021.lchange-1.6.
- [V-ext] Keersmaekers, Alek & Van Hal, Toon (2024). « Creating a large-scale diachronic corpus resource: Automated parsing in the Greek papyri (and beyond) ». *Natural Language Engineering* 30(5) : 1035–1064 (en ligne 15 août 2023). DOI 10.1017/S1351324923000384.
- [V, pages NV] Keersmaekers, Alek ; Pietowski, Frédéric ; Van Hal, Toon ; Depauw, Mark (2024). « The Browser-Based GLAUx Treebank Infrastructure: Framework, Functionality, and Future ». *Cybernetics and Information Technologies* 24(4). DOI 10.2478/cait-2024-0041.
- [NV] Celano, Giuseppe G. A. (2018). « An automatic morphological annotation and lemmatization for the IDP papyri ». In *Digital Papyrology II*, p. 139–147.
- [NV] Porter, Stanley E. & O'Donnell, Matthew B. (2010). « Building and examining linguistic phenomena in a corpus of representative papyri ». In T. V. Evans & D. D. Obbink (éd.), *The Language of the Papyri*. Oxford : OUP, p. 287–311.

**Lemmes en données liées**
- [V pour la référence, contenu NV] Swaelens, Colin ; Mambrini, Francesco ; Passarotti, Marco (2026). « From Lemmas to Links: A Lemma Bank for Ancient Greek ». *Language Technology for Historical and Ancient Languages (LT4HALA)*, ELRA, p. 106–111.
- [V] Lemay, P. ; Swaelens, C. ; Mambrini, F. ; Passarotti, M. (2026). *LiGre Lemma Bank: a Lemma Bank for Ancient Greek as Linked Open Data* [jeu de données]. Zenodo. DOI 10.5281/zenodo.24085996. PapyGreek–LiGre : DOI 10.5281/zenodo.24089052.

**Bible**
- [V] Swanson, Daniel G. ; Bussert, Bryce D. ; Tyers, Francis (2024). « Producing a Parallel Universal Dependencies Treebank of Ancient Hebrew and Ancient Greek via Cross-Lingual Projection ». *Proceedings of LREC-COLING 2024*, Turin, p. 13074–13078. https://aclanthology.org/2024.lrec-main.1145
- [V] Swanson, Daniel & Tyers, Francis (2022). « A Universal Dependencies Treebank of Ancient Hebrew ». *Proceedings of LREC 2022*, Marseille, p. 2353–2361.
- [V] Clear Bible / Biblica (2022–2024). *MACULA Greek Linguistic Datasets*. CC BY 4.0. https://github.com/Clear-Bible/macula-greek
- [V] Biblical Humanities (Robie, Jonathan ; Palmer, Micheal ; Global Bible Initiative). *greek-new-testament* (arbres GBI, Lowfat, PROIEL-Lowfat ; dépôt déclaré obsolète). https://github.com/biblicalhumanities/greek-new-testament
- [NV] Robie, Jonathan (2017). « Nine Kinds of Ancient Greek Treebanks ». *Open Linguistics* 3 (pages et DOI à vérifier).
- [NV] Robie, Jonathan. « Many Views of the Same Text ». *Balisage*, vol. 27. https://www.balisage.net/Proceedings/vol27/html/Robie01/BalisageVol27-Robie01.html
- [NV] Wu, Andi. Article sur les treebanks GBI. *HIPHIL Novum*. https://tidsskrift.dk/hiphilnovum/article/download/142738/186440/311520
- [NV] Kraft, Robert (1988). *Morphologically Analyzed Septuagint* (CATSS), University of Pennsylvania. Tauber, James K. (éd.) (2017). *MorphGNT: SBLGNT Edition*. https://github.com/morphgnt/sblgnt

**Byzantin et diachronique**
- [V] Swaelens, Colin ; De Vos, Ilse ; Lefever, Els (2023). « Medieval Social Media: Manual and Automatic Annotation of Byzantine Greek Marginal Writing ». *Proceedings of the 17th Linguistic Annotation Workshop (LAW-XVII)*, Toronto, p. 1–9. https://aclanthology.org/2023.law-1.1
- [V] Swaelens, Colin ; Singh, Pranaydeep ; De Vos, Ilse ; Lefever, Els (2024). « Lemmatisation of Medieval Greek: Against the Limits of Transformers' Capabilities? ». *Proceedings of LREC-COLING 2024*, p. 10293–10302. https://aclanthology.org/2024.lrec-main.899
- [V] Swaelens, Colin ; De Vos, Ilse ; Lefever, Els (2025). « Lemmatisation & Morphological Analysis of Unedited Greek: Do Simple Tasks Need Complex Solutions? ». *Findings of the Association for Computational Linguistics: ACL 2025*, p. 7681–7689. https://aclanthology.org/2025.findings-acl.399
- [NV] Swaelens, Colin ; De Vos, Ilse ; Lefever, Els. « Linguistic annotation of Byzantine book epigrams ». *Language Resources and Evaluation* 59. DOI 10.1007/s10579-023-09703-x.
- [NV] Ricceri, Rachele et al. (2023). Publication de référence sur la Database of Byzantine Book Epigrams (référence complète à établir).
- [V-ext] Lavidas, Nikolaos ; Nikiforidou, Kiki ; Haug, Dag ; Kulikov, Leonid ; Geka, Vassiliki ; Symeonidis, Vassileios ; Michalareas, Theodoros ; Chionidi, Sofia ; Tsiropina, Anastasia ; Plakoutsi, Eleni ; Argyropoulos, Evangelos (2026). « AthDGC: An Open Diachronic Greek Treebank with Indo-European Parallels ». arXiv:2606.15510. DOI 10.48550/arXiv.2606.15510.
- [V-ext] Janssen, Maarten ; Jouravel, Anna ; Lendvai, Piroska (2026). « From Semi-Digital Edition to Historical NLP Resource: Constructing and Annotating Historical Multilingual Parallel Text Collections on the TEITOK Platform ». *Proceedings of LREC 2026*, Palma de Majorque, p. 1553–1561. DOI 10.63317/2okpwwaemhsn.

**Inscriptions et autres**
- [NV] Dell'Oro, Francesca & Celano, Giuseppe G. A. (2019). « Epigraphic Treebanks: Some Considerations from a Work in Progress ». *First Drafts@Classics@*. https://core.ac.uk/download/275661949.pdf
- [NV] Pitts, Reuben J. (2022). « Corpus of the Epigraphy of the Italian Peninsula in the 1st Millennium BCE (CEIPoM) ». *Journal of Open Humanities Data* 8. DOI 10.5334/johd.65.
- [NV] de Graaf, Evelien et al. (2022). Lemmatiseur pour inscriptions grecques (AGILe), LREC 2022 (référence complète à établir ; mentionné par Swaelens et al. 2024).
- [NV] Vatri, Alessandro & McGillivray, Barbara (2018). « The Diorisis Ancient Greek Corpus ». *Research Data Journal for the Humanities and Social Sciences* 3(1) : 55–65. Données : DOI 10.6084/m9.figshare.6187256.
- [V-ext] Gorman, Vanessa B. (2020). « Dependency Treebanks of Ancient Greek Prose ». *Journal of Open Humanities Data* 6(1) : 1. DOI 10.5334/johd.13.
- [V-ext] Harrington, J. Matthew (2018). *Perseids Project – Treebanked Commentaries at Tufts University*. https://perseids-project.github.io/harrington_trees/
- [V-ext] Yordanova, Polina (2018). *Treebank of Aphtonius' Progymnasmata*. https://github.com/polinayordanova/Treebank-of-Aphtonius-Progymnasmata
- [NV] Celano, Giuseppe G. A. (2019). « The Dependency Treebanks for Ancient Greek and Latin ». In *Digital Classical Philology*. Berlin : De Gruyter, p. 279–298. DOI 10.1515/9783110599572-016.
- [NV] Celano, Giuseppe G. A. (2024). *Opera Graeca Adnotata* (référence complète à établir).
