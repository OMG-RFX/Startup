# Projet Startups : RepFix + Oh My Glow (règles pour Claude)

Ce fichier est le cerveau partagé du projet. Il est lu par tous les Claude qui travaillent dessus :
- le Claude du **projet cloud** (claude.ai, projet « Startups ») ;
- le Claude Code du **MacBook Air** (« petit Mac ») ;
- le Claude Code du **grand Mac** (iMac, Bureau `~/Desktop/Startups/`).

Dépôt public (il sert aussi le site GitHub Pages) : **jamais de mot de passe, de jeton, de clé privée, d'adresse mail perso ni de lien signé** ici.

---

## 0. SYNCHRO : à faire à CHAQUE session (obligatoire)

1. **Au démarrage** : `git pull --rebase origin main`, puis lire `ETAT.md` (tâches en cours, qui fait quoi, dernières décisions).
2. **Avant de commencer une tâche** : ajouter une ligne « EN COURS » dans `ETAT.md` (qui, quoi, heure de Paris), puis `git commit` + `git push` tout de suite. C'est le « verrou » : l'autre Claude voit que la tâche est prise.
3. **Si une tâche est déjà « EN COURS » par l'autre** depuis moins de 12 h : ne pas la faire, prendre autre chose. Plus de 12 h : demander à pm.
4. **À la fin de chaque tâche** : mettre `ETAT.md` à jour (FAIT + résultat + ce qui reste), ajouter les nouvelles règles de pm dans ce fichier (section 9), puis commit + push.
5. **Hors ligne** : on travaille quand même, on commit en local. À la reconnexion : `git pull --rebase origin main` puis `git push`.
6. **Conflit git** : on garde les DEUX versions (on fusionne les lignes de `ETAT.md` et de `CLAUDE.md`, rien ne se perd). Pour un fichier vidéo ou une page du site : garder la version la plus récente et le noter dans `ETAT.md`. Jamais de `git push --force`.
7. **Buffer = la vérité** pour ce qui est programmé. Avant de programmer quoi que ce soit : lister les posts déjà programmés sur Buffer (deux Claude qui programment en même temps = doublons, c'est déjà arrivé le 18/11).
8. Commits courts en français : `Mac : …` ou `Cloud : …` au début du message.

Fichiers :
- `CLAUDE.md` : règles permanentes (ce fichier).
- `ETAT.md` : journal + tâches en cours + état des vidéos par compte.
- `notes-claude/` : scripts des vidéos, suivi, guides (copiés depuis le projet cloud).
- `media/` : les vidéos en ligne (servies à Buffer). `repfix/`, `ohmyglow/` : les sites.

---

## 1. Qui, comment parler

- Co-fondateurs : **pm** (Pierre-Marie) et **Jean**.
- Toujours en **français**, simple, direct, tutoiement. pm dicte à la voix : deviner le sens des mots mal transcrits.
- pm est étudiant (2 licences), très peu de temps : **minimiser ses tâches manuelles**, faire à sa place quand c'est possible.
- Outils **gratuits** uniquement. Pas de création de comptes. Jamais demander ni écrire de mot de passe / jeton.
- Demander avant de : publier quelque chose de nouveau, envoyer un message à l'extérieur, supprimer. (La routine Buffer quotidienne est déjà autorisée, voir section 5.)
- **Ne jamais supprimer** de fichier sur le Drive : déplacer dans « À trier - doublons ».

## 2. Les deux startups

**RepFix** (ex-REPS) : appli de coaching muscu. 9,99 €/mois ou 59,99 €/an, essai 7 jours, 1 mois offert, sortie début 2027. Couleurs #0B0B0F (fond), #B6FF3B (vert citron), #F2F1EC. Ne plus utiliser l'ancien site de Jean.

**Oh My Glow** : appli self-care tout-en-un (routine, peau, eau, sommeil, repas, tenues), cible féminine 15 ans et +, « en préparation ». Sur les PAGES : jamais de prix, de date, ni de promesse de résultat.

Test en cours : 2 pages « bientôt disponible » + liste d'attente.

## 3. Hébergement et liens

- Tout est sur **GitHub Pages** : compte OMG-RFX, ce dépôt → https://omg-rfx.github.io/Startup/
  - Sites : `/Startup/repfix/` et `/Startup/ohmyglow/`
  - Vidéos pour Buffer : `https://omg-rfx.github.io/Startup/media/<fichier>.mp4` (fichiers < 25 Mo).
  - Tableau de bord (tous les liens) : https://omg-rfx.github.io/Startup/ohmyglow/tableau-de-bord-x7k2q9.html
- **Netlify abandonné** (crédits épuisés), **Hostinger arrêté** : ne plus jamais les utiliser.
- Liste d'attente : Web3Forms (clé publique déjà dans le code des formulaires) → mails sur la boîte Oh My Glow. Testé OK.
- Liens courts par site (dossiers dans `repfix/` et `ohmyglow/`) : `/tt /ig /yt /sc /pub /ami` + `/tt-us /ig-us /yt-us /sc-us`. Ils redirigent avec `utm_source`. **À garder à l'identique** à chaque modification du site.
- Compteur : abacus, namespace `ohmyglow-x7k2q9`, clés `{coach|glowup}.{événement}.{source|total}`. Règle de décision : 300 visites min, gagnant = +30 %, 30 visites min par source.
- Pour vérifier qu'une vidéo est en ligne : `curl -sI https://omg-rfx.github.io/Startup/media/<fichier>` doit répondre 200 (attendre 1-2 min après le push).

## 4. Comptes réseaux

| Startup | TikTok | Instagram | YouTube | Buffer |
|---|---|---|---|---|
| RepFix | @sport2fou45 | @conseil2sportif | Sport2fou | compte biztestn2 |
| Oh My Glow | @girl70463 | @conseil2glowup | Oh2glowup | compte ohmyglowpub |
| RepFix OFFICIEL FR | repfix.fr (6b328beeff36e1dda2148039) | repfixfr (6b328c0dff36e1dda2148264) | Repfix fr | compte repfixfr (connecteur Buffer_repfixfr) |
| RepFix OFFICIEL US | repfix.us | repfixus | RepfixUS | compte repfixus (connecteur Buffer_Repfixus) |

- TikTok : lien en bio non cliquable, pas de compte Business.
- CTA en fin de vidéo : « écris **REP** » / « écris **GLOW** » en commentaire → on répond « Envoyé en privé 📩 » et on envoie le lien `/tt` ou `/ig` en DM.
- Légendes : garder « Écris REP/GLOW en commentaire… » + « 🔗 Le lien de l'appli est aussi dans ma bio ». YouTube : en plus le lien en clair `https://omg-rfx.github.io/Startup/<repfix|ohmyglow>/yt/`.
- Instagram : 5 hashtags max. TikTok : cocher « contenu IA » pour RepFix (voix générée).
- ManyChat : mis de côté (à reproposer seulement si un Reel dépasse ~10 commentaires REP/GLOW).

## 5. ROUTINE QUOTIDIENNE (pm, 17/11 : « tous les jours, plus rapide »)

Chaque soir, programmer **le lendemain** sur Buffer pour les 2 startups : **10 posts par startup**.
- Cible : TikTok 5, YouTube 3, Insta 2. Mais Buffer refuse une 3e vidéo YouTube par jour → **TikTok 5, YouTube 2, Insta 3** (pm, 23/11).
- Horaires habituels : TikTok 10h, 12h, 15h, 18h, 21h30 ; YouTube 12h30, 18h ; Insta 12h, 16h, 19h30 (heure de Paris).
- Vidéos hébergées sur GitHub (jamais Netlify). **Pas de doublon par compte** : chaque vidéo ne passe qu'une fois par compte.
- Forfait Buffer gratuit : **10 posts programmés max en même temps** par compte Buffer.
- Le connecteur Buffer ne voit **qu'un compte Buffer à la fois** (pm bascule entre biztestn2 et ohmyglowpub). Ne jamais programmer du RepFix sur ohmyglowpub ni l'inverse.
- Si Buffer refuse `delete_post` : passer le post en brouillon.
- Quand une vidéo est passée sur les 3 réseaux → la déplacer dans « 2 - Vidéos déjà postées » sur le Drive.
- Mettre à jour le tableau d'usage dans `ETAT.md` après chaque programmation.

IDs Buffer (non secrets) : org RepFix 6afb4dcff0c2b572c75442f6 (TikTok 6afb4f78ece6dfde5fe8dffb, YouTube 6afb8d8aece6dfde5fecf2e5 catégorie 17, Insta 6afb4e3bece6dfde5fe8bdeb type reel) ; org OMG 6afb8dfa7943e37453702018 (TikTok 6afb8f5cece6dfde5fed2650, YouTube 6afb918bece6dfde5fed6308 catégorie 26, Insta 6afb8e6dece6dfde5fed0be3). Fuseau Europe/Paris.

## 6. D'où viennent les vidéos (Google Drive « startups », règle du 21/11)

Le dossier Drive « startups » (partagé pm + Jean) est la **source centrale des vidéos**. pm = partie FR, Jean = partie US + vidéos Oh My Glow FR. pm autorise tout transfert / modif / téléchargement sur ce Drive.
- **Oh My Glow** : on prend UNIQUEMENT les vidéos FR du Drive (« OMG FR / 1 - Vidéos à poster »). **On ne crée rien.** Les vidéos de Jean sont postées TELLES QUELLES (même avec score de beauté, calories, alcool, petites promesses : accord du collaborateur, ne plus bloquer).
- **RepFix** : 1) vidéos FR inédites du Drive ; 2) sinon vidéos US de Jean transformées en FR ; 3) sinon on crée une vidéo FR et on la dépose dans « RepFix FR / 1 - Vidéos à poster ».
- **On ne crée jamais de vidéo US.** Toujours publier via Buffer.
- Sur un Mac avec « Google Drive pour ordinateur » : le dossier est dans `~/Library/CloudStorage/GoogleDrive-<compte>/Mon Drive/startups/`. Copier avec `cp -n` (jamais écraser, jamais supprimer). Le connecteur Drive refuse les fichiers > ~3 Mo.
- Doc **« Prompts »** sur le Drive (dossier Prompts) : consignes IA de pm ET de Jean. **Le lire avant de créer ou adapter une vidéo** et respecter les règles de Jean. Y ajouter les nouvelles consignes de pm.
- IDs Drive utiles : dossier startups 1odmEbrhPuzetLSpq_iQmz78p0kRYr36Y ; doc Prompts 1sPFzCMBeuPk5g1-jMOWgje3VFYUlKapPl7mg_1M_-BA ; RepFix FR à poster 1LIV7t4SluSYNge5cPDgTCm-4cmiL7-2T, déjà postées 1ywLMmmoglM81hlC40TfAY-xLheikbARX ; OMG FR à poster 1BWu_AkpdVoFjVLDQXHtxLUpCYKopdUCm, déjà postées 1deYTg8BBZ46OitmAHUuyLaLn6XC-tOJZ ; À trier 12_Nt0cwqXcSPvt-mVRX0DZlVIALY16R8.
- Nommage OMG : `OhMyGlow_<titre>_FR.mp4` du Drive → `media/glow-NN-<titre-avec-tirets>.mp4`.

## 7. Fabriquer une vidéo RepFix

- Style @winterarc.ios : fond noir #0B0B0F, sous-titres mot par mot, rouge = erreur, vert citron #B6FF3B = solution, cartes « ERREUR 1 / ERREUR 2 / SOLUTION », musique phonk.
- Fabriquées en **Swift** sur le Mac (pas de ffmpeg sur les Mac). Moteur : grand Mac `~/Desktop/Startups/RepFix/Moteur vidéo (Swift)/` (dernier lot : `lot-2311`) ; copie dans le Drive « RepFix FR / outils ».
- Voix : ElevenLabs « Hugo – Punchy French Creator », modèle eleven_v4. **Jamais `say`.**
- ~~Écho : isolation vocale + `voixseche.swift`, pas de reverb~~ → **remplacé le 31/12** (voir §9) : voix Sid plus grave, plus de débruiteur ni de porte, petite reverb (~14 %) qui s'entend à peine.
- Musique ~7 dB sous la voix (volume ~0,12-0,15), bien audible. Alterner les phonks validées : `phonk-repfix-essai-1.mp3` (composée par Claude), gr0za gym music 590961, et Pixabay Aggressive Sport Phonk 464391, Hard Phonk 279363, Shade Drift Phonk 150200 (si présentes).
- Export : 1080x1920, H.264 ~12 Mbps, AAC 256k, < 25 Mo. Nom : `repfix-NN-<theme>-v2.mp4`.
- Fin : « écris REP » + « abonne-toi pour plus de conseils sport ».
- Les accroches sur **l'habitude du spectateur** font 6x plus de vues qu'un conseil technique.
- Lot standard = 5 nouvelles vidéos sur 5 thèmes jamais traités. Thèmes déjà faits (01-25) : voir `ETAT.md`.
- Livraison : `media/` du dépôt (commit + push, vérifier 200) + copie `cp -n` dans le Drive « RepFix FR / 1 - Vidéos à poster ».
- ~530 crédits ElevenLabs par voix + autant pour l'isolation : vérifier qu'il en reste.

## 8. Ce que chaque machine peut faire (connu au 23/11)

- **Cloud (projet claude.ai)** : connecteurs Buffer, Google Drive, ElevenLabs. Lit ce dépôt, mais NE PEUT PAS y pousser tant que l'appli Claude GitHub n'est pas installée sur le compte OMG-RFX : en attendant il pousse via le grand Mac (Remote Control). Ne peut pas éditer un Google Doc existant (seulement créer des fichiers). Bloqué : tiktok.com, instagram.com, pixabay, netlify.app, abacus. Ne travaille que quand pm lui écrit (ou via une tâche programmée).
- **Mac (Claude Code)** : fabrique les vidéos (Swift), copie vers le Drive local, pousse sur GitHub. Les connecteurs claude.ai (Buffer, Drive, ElevenLabs) sont normalement disponibles dans Claude Code quand on est connecté avec le même compte Claude ; sinon passer par le navigateur ou demander au cloud.
- Les chiffres TikTok / Insta : demander des captures à pm (sites bloqués pour Claude).

## 9. Nouvelles règles de pm (ajouter ici, avec la date)

- 23/11 : synchro cloud ↔ Mac via ce dépôt (`CLAUDE.md` + `ETAT.md`).
- 23/11 : le Google Drive de pm est PLEIN (quota dépassé) : les copies vers le Drive échouent tant qu'il n'a pas fait de place.
- 25/11 : carrousels TikTok = TOUJOURS en mode rappel Buffer (`schedulingType: notification`) : Buffer ne peut pas mettre de musique sur un carrousel, pm publie depuis l'appli TikTok et choisit un son tendance. Garder le format carrousel (pas de diaporama vidéo). Carrousels toujours illustrés (24/11). Carrousels RepFix et OMG programmés à la MÊME heure (18h) pour que pm soit prévenu une seule fois pour les 2 (il bascule de compte dans l'appli).
- 25/11 (soir) : carrousels TikTok livrés à pm DANS LE FIL du projet, pas par la notif Buffer (l'appli Buffer de pm n'a qu'un compte). Chaque jour avec carrousels : programmer un rappel (`send_later`) à **17h55** qui poste dans le fil les images (5 max par message) + la légende prête à coller, pour les 2 comptes ; pm publie à 18h depuis TikTok avec un son. Le post Buffer reste en rappel (il ne part pas tout seul). Horaires carrousels : TikTok 18h (les 2 comptes), Insta 16h (automatique, sans son).
- 25/11 (soir) : **varier souvent les formats** et en chercher régulièrement de nouveaux. Banque de formats : `notes-claude/banque-formats-viraux.md` (à lire avant chaque lot / routine). Règles : jamais 2 fois le même format d'affilée sur un compte TikTok le même jour, au moins 3 formats différents sur les 5 TikTok du jour et dans chaque lot RepFix, 1 nouveau format ajouté à la banque chaque semaine, noter le format de chaque vidéo dans `ETAT.md`.
- 27/11 : quand les TikTok du jour sont des carrousels publiés à la main par pm, ne PAS les mettre sur Buffer (ils sont envoyés dans le fil 5 min avant chaque heure) : les places libérées (limite 10) servent à ajouter des vidéos YouTube (2/jour max) et Insta (jusqu'à 5/jour), sans doublon. Carrousels RepFix aux mêmes heures que ceux d'OMG. Légende carrousel = 1 ligne + « Écris REP 📩 Lien en bio » + 3 hashtags.
- 27/11 (soir) : **carrousels TikTok ARRÊTÉS** (pm : « arrête les carrousels »). Plus de carrousels manuels, plus de rappels 5 min avant. On ne programme que des vidéos via Buffer. Les règles carrousels du 25/11 et 27/11 ci-dessus ne s'appliquent plus.
- 15/12 : la routine se lance **chaque matin à 7h47** (tâche programmée) et programme le JOUR MÊME : **10 vidéos par jour pour CHAQUE appli**, tous réseaux confondus. Ordre : stats Buffer (meilleures / pires vidéos) → concurrence → Drive → inédits → création. **RepFix : JAMAIS de repost** (pm : « s'il n'y a pas, tu crées ») → générer de nouvelles vidéos selon ce qui marche + la concurrence (méthode cloud : voix ElevenLabs Hugo + `notes-claude/moteur-v3`, voir lot1512). **Oh My Glow : on ne crée rien** ; repost des meilleures seulement s'il n'y a vraiment rien de neuf de Jean. Buffer n'accepte plus qu'**1 YouTube/jour** : TikTok 5, YouTube 1, Insta 4.
- 15/12 (15h) : **RepFix = on s'améliore chaque jour** : Drive d'abord (on passe les vidéos du Drive), sinon on crée en regardant les stats (ce qui marche le mieux / le moins) et la concurrence. On **garde les formats gagnants** (~3 vidéos sur 5) et on **teste de nouveaux formats** (~2 sur 5). Analyse **par plateforme** : un format peut marcher sur YouTube et pas sur TikTok ; tenir un tableau « formats × plateforme » dans `ETAT.md` et placer chaque vidéo là où son format marche. **Oh My Glow** : vidéos FR de Jean ; si Jean n'a mis que de l'anglais (« OMG US »), **essayer d'en faire une version française** (on ne publie jamais l'anglais) ; sinon repost des meilleures.
- 16/12 : **l'appli Oh My Glow est publiée** (App Store). Toutes les légendes OMG (TikTok surtout, aussi Insta et YouTube) appellent à **télécharger l'appli** (« 📲 Télécharge l'appli Oh My Glow, elle est dispo sur l'App Store ! » + « 🔗 Le lien est dans ma bio ») au lieu de « Écris GLOW en commentaire ». Lien App Store à demander à pm pour les liens courts / bios.
- 16/12 : lien App Store Oh My Glow = https://apps.apple.com/fr/app/ohmyglow/id6842707694 (pm). Les 10 liens courts `ohmyglow/<tt|ig|yt|sc|pub|ami|…-us>/` comptent le clic (abacus `glowup.appstore.{total|source}`) puis ouvrent l'App Store avec `?ct=<source>` (les -us vers apps.apple.com/app/… sans /fr). La page d'accueil ohmyglow/ (liste d'attente) n'est plus le lien des bios.
- 16/12 (soir) : **TikTok RepFix bridé** (0-1 vue) après une rafale (6 posts en 6 h le 15/12 après 17 jours sans rien). pm valide : **3 TikTok RepFix/jour max** (12h, 18h, 21h, jamais 2 dans la même heure), **toujours avec la voix Hugo** (jamais sans voix), vidéos 12-18 s avec accroche écrite ET dite dès la 1re seconde, **légendes et hashtags différents à chaque post** (pas le même bloc « Écris REP… » copié). RepFix = 8 posts/jour (TikTok 3, YouTube 1, Insta 4). Oh My Glow inchangé.
- 16/12 (soir) : **QUALITÉ avant quantité** (pm : « prends plus de temps, fais de meilleures vidéos travaillées et diversifie », « inspire-toi des meilleurs et analyse ce qui marche »). Chaque matin, avant de créer : étudier 2 comptes muscu TikTok qui cartonnent (@winterarc.ios + gros comptes FR / faceless gym) → accroche des 2 premières s, durée, rythme, texte, voix, fin, dans `notes-claude/etude-concurrents-repfix.md`, et reprendre au moins 2 idées (sans copier). Prendre le temps : mieux vaut 3 vidéos très travaillées que 5 moyennes. Diversifier vraiment : 3 formats différents sur les 3 TikTok, visuels variés (pas toujours les mêmes cartes noires), mouvement à l'écran toutes les 1-2 s. Export 1080x1920, H.264 10-12 Mbps (les lots 34-43 étaient à 0,5-1 Mbps : trop bas), AAC 256k, vérifier au ffprobe (> 8 Mbps) et regarder 3 images par vidéo avant de poster.
- 16/12 (soir) : **bilan quotidien obligatoire** (pm : « tous les jours tu fais l'analyse d'hier, ce qu'il faut améliorer, tu améliores ; Insta et YouTube pareil, il faut que ça parte »). Chaque matin, avant de créer : bloc « Bilan du JJ/MM » dans `ETAT.md` (3 réussites, 3 ratés, 3 améliorations précises appliquées le jour même, vérifiées le lendemain), sur les 3 plateformes et les 2 comptes, erreurs Buffer comprises (un post en erreur = pas parti → le republier).
- 16/12 (soir) : **YouTube** : Buffer refuse un Short si le précédent de la même chaîne a moins de 24 h (« daily posting limit », c'est ce qui a bloqué les YouTube du 16/12, republiés à 21h32). Donc 1 YouTube par chaîne et par jour **à 22h00**, toujours plus de 24 h après le dernier envoyé.
- 28/12 : **comptes OFFICIELS RepFix FR et US** (Buffer repfixfr et repfixus, voir tableau section 4). Posts **tous les jours** : FR en français, US **en anglais** (exception à « on ne crée jamais de vidéo US », pour RepFix officiel US uniquement). **Jamais le même TikTok sur deux comptes** (chaque compte TikTok a ses propres vidéos). Sur les officiels : **uniquement les nouveaux styles** (Team 2027, analyse appli, voix + clips, et les styles nouveaux ; jamais l'ancien style ni la 3D). Les anciens comptes (@sport2fou45, @conseil2sportif, Sport2fou) peuvent baisser. Plan par défaut (modifiable par pm) : officiel FR TikTok 2/j (12h, 19h), Insta 2 (16h, 20h30), YouTube 1 (22h) ; officiel US idem en anglais aux heures US (TikTok 18h30 et 23h, Insta 19h et 23h30, YouTube 23h45, heure de Paris) ; ancien compte RepFix TikTok 1/j (21h) + Insta 1 + YouTube 1. Vidéos avec clips de tiers : toujours pas programmées sans accord de pm.
- 28/12 (17h) : **banque de clips TikTok** `/mnt/project-files/repfix-videos/banque-clips-tiktok/` (139 clips HD par thème + `index-clips.csv` avec compte, lien et colonne accord) + Drive « Clips téléchargés / Banque TikTok 28-12 ». pm : « maintenant tu peux tout utiliser pour les TikTok » → styles 2 et 3 publiables avec ces clips ; pm contacte lui-même les créateurs. Un créateur marqué « refus » = plus jamais ses clips + posts concernés en brouillon. Noter les n° de clips utilisés dans `ETAT.md`. Les pages hashtag TikTok ne marchent pas avec yt-dlp, les pages @compte oui. Instagram bloqué depuis le cloud.
- 28/12 (20h) : **chaque vidéo RepFix met en avant UNE fonctionnalité de l'appli**, avec son vrai écran, en avançant dans la liste `notes-claude/roulement-fonctionnalites.md` (14 fonctionnalités). Chaque fonctionnalité passe dans les 3 styles (Team 2027, analyse appli, voix + clips) avant de recommencer ; 5 TikTok du jour = 5 fonctionnalités différentes. Suivi « fonctionnalité × style » dans `ETAT.md`.
- 29/12 (après-midi) : **officiels RepFix FR et US = 3 TikTok/jour chacun dès le 30/12** (pm : « on va monter à 3 TikTok, pour faire décoller le compte »). FR 12h, 15h30, 19h ; US 16h30, 19h, 23h (heure de Paris) ; Insta inchangé (2/jour/compte), YouTube 1. Si la 3e vidéo n'est pas au niveau → seulement 2. Si le temps manque, l'ancien compte saute en premier. Passage à 4-5/jour : décidé avec pm selon les vues (comparaison semaine/semaine chaque lundi, au plus tôt le 5/01), plafond 5.
- 29/12 (après-midi) : **émotion + qualité** (pm : « susciter de l'émotion chez les spectateurs, priorise la qualité, prends le temps qu'il te faut pour la construction, la recherche des idées, la recherche des clips ; vraiment propre, très stylé »). Chaque vidéo RepFix a UNE émotion visée choisie avant d'écrire (fierté, appartenance, « c'est moi ça », surprise, urgence, motivation, humour), notée dans `ETAT.md`. Vrai temps sur l'idée, les clips (les plus beaux, nets, qui collent à la phrase) et le montage. Une vidéo pas au niveau ne sort pas.
- 30/12 (00h) : **jamais dire que le contenu est fait par IA** (pm : « ne dis pas que le contenu est généré par IA »), sur TOUS les comptes : aucune légende, titre, texte à l'écran ni hashtag (#ai, #ia…) qui le dit. Parler du « coach IA » comme fonction de l'appli reste permis. `isAiGenerated` décidé vidéo par vidéo : false s'il n'y a ni voix, ni image, ni son réaliste généré par IA ; true dès qu'il y a une voix ElevenLabs ou une image/un son réaliste généré (exigé par TikTok). Remplace l'ancienne règle « cocher contenu IA » (section 4) et « isAiGenerated toujours true ». Vidéos déjà publiées inchangées.
- 30/12 (23h) : **bugs des vidéos RepFix réglés** (pm : « ça bug, il y a des éclipses, ça coupe d'un coup »). Causes trouvées : 1) flash blanc (`#fl` du moteur cloud v29) à chaque changement de scène sur TOUTES les vidéos du 29-30/12 = les « éclipses » ; 2) son cassé sur fr-04 et fr-05 (horodatage audio empilé → voix coupée net à 6,5 s et 7,6 s). Correctifs dans `/mnt/project-files/repfix-videos/moteur-v29/` : flash supprimé (base.css), son rendu à part en WAV puis assemblé (build.py), et **contrôle obligatoire `qa.py`** (copie `notes-claude/qa-video.py`) : une vidéo qui sort ❌ n'est JAMAIS postée. Règles de montage : **plus aucun flash ni fondu enchaîné où deux textes se superposent** (coupe franche, ou glissé/zoom rapide) ; **pas de carte de fin figée** (logo final ≤ 1 s, idéalement la vidéo boucle sur son début) ; texte et écrans d'appli LISIBLES sur téléphone (texte ≥ 60 px, téléphone en grand, pas une petite carte en haut d'un écran vide) ; regarder la planche d'images ET écouter le son en entier avant de poster.
- 31/12 (00h50) : **choix de pm pour percer** (« je veux que tu restes à 3, analyse de forme 1 fois et le reste tu diversifies ») : chaque compte officiel (FR et US) garde **3 TikTok/jour** : **1 en « analyse de forme »** (vraie personne qui s'entraîne + squelette RepFix + verdict écrit dès 0,5 s, 7-10 s, qui boucle, question pour les commentaires) et **2 dans des styles différents et variés** (pas 2 fois le même style dans la journée sur un compte). Pour toutes les vidéos : 1re image = mouvement ou personne (jamais un écran de texte ou une petite conversation), pas de carte de fin figée, pas de pub trop dite. Styles à éviter (trop faibles) : conversation de groupe en petit (1,3 s vues), duel (2,8 s), HUD. Chiffres et raisons : `notes-claude/plan-percer-tiktok.md`. Ce choix prime sur le texte de la tâche du matin si celui-ci dit autre chose.
- 31/12 (01h) : **nouvelle voix RepFix FR = « Sid » (V8kvppYJoYqSL61Tr8Dn, eleven_v4)**, plus grave (≈ 123 Hz contre 191 Hz pour Noé). Jean via pm : « écho bizarre, voix isolée, on dirait qu'on est loin ; prends une voix plus grave et un peu de reverb, juste assez pour que ça s'entende ». Cause : le traitement « voix sèche » (débruiteur afftdn + porte agate + passe-haut 90 Hz + creux à 250 Hz) hachait la voix et la vidait de son corps. Nouvelle chaîne dans `moteur-v29/build.py` (copie `notes-claude/moteur-v29-build.py`) : passe-haut 70 Hz, +2 dB à 120 Hz, −2 dB à 350 Hz, +2,5 dB à 3,5 kHz, de-esser, compresseur doux, puis petite pièce stéréo (IR 0,45 s `ir-petite-salle.wav`, ~14 %). **Plus jamais afftdn ni agate sur la voix.** Option `pitch=0.94` pour grossir une voix trop aiguë (formants préservés). Échantillons A/B : `/mnt/project-files/repfix-videos/voix-test-3112/`. Voix US (Brody) : même chaîne.
- 31/12 (01h) : **test « vidéo de Jean » sur l'officiel FR** (pm : « tu fais 4 vidéos au lieu de 3, la 4e c'est la sienne », une seule) : une vidéo de Jean (Drive « 4 - Vidéos sans voix ni sous-titres ») traduite en français, voix Sid, sous-titres selon ses règles (Arial Bold blanc, contour noir, taille 76, UNE ligne, centrés à y = 1180, rien pendant le son de corde / changement de muscle). Programmée par le fil « Percer sur TikTok » le 31/12 en 4e TikTok FR (21h30) : **la routine du matin ne la programme pas** et garde ses 3 TikTok FR habituels.
- 31/12 (14h) : **Sport2fou = compte de tests en masse** (pm : « continue à bombarder le compte Sport de Fou, ça nous permet de faire des tests, le but c'est de faire de la masse »). Ancien compte RepFix : **3 TikTok/jour** (16h30, 18h45, 21h15) + 3 Insta (17h30, 19h45, 22h) + 1 YouTube, surtout des vidéos **sans voix et sans rien d'IA** (isAiGenerated false) pour tester vite accroches et styles avant les officiels. Vidéos toujours neuves et jamais les mêmes que sur les officiels. Il ne saute plus en premier quand le temps manque (d'abord la 3e US). Moteur sans voix : `/mnt/project-files/repfix-videos/sans-voix-3112/`. Remplace « les anciens comptes peuvent baisser » (28/12) pour Sport2fou.
- 01/01 (04h) : **contrôle de la voix obligatoire** après la vidéo de Jean du 31/12 (pm : « deux voix en même temps, au début une voix dédoublée, après plus de voix du tout »). Cause : la voix avait été découpée en morceaux dans UNE seule commande ffmpeg (la même entrée réutilisée 11 fois avec atrim) → morceaux mélangés au début puis silence ; la source de Jean, elle, n'avait aucune voix. Règles : 1) pour placer une voix en plusieurs morceaux, découper CHAQUE morceau dans un fichier à part (une commande par morceau), puis les assembler ; 2) toute vidéo avec voix passe `python3 -I /mnt/project-files/repfix-videos/moteur-v29/verif-voix.py video.mp4 script.txt` (copie `notes-claude/verif-voix.py`) : elle transcrit le son final et le compare au script ; ❌ = jamais postée ; 3) si on ajoute une voix sur une vidéo qui n'est pas à nous (Jean, clip), ajouter `--source <vidéo d'origine>` : ❌ si elle contient déjà une voix ; 4) qa.py ne suffit pas (il ne voit pas une voix cassée tant qu'il y a du son).
- 01/01 (13h) : **Instagram : tout contenu fait par IA est étiqueté IA avant publication** (pm : « pense à bien mettre sur insta tout ce qui est créé par IA que ça l'est avant de publier »). Dans Buffer : `metadata.instagram.isAiGenerated: true` dès qu'il y a une voix ElevenLabs ou une image / un son réaliste généré (même règle que TikTok, tous les comptes Insta). Sans rien d'IA : false. Vérifier au `get_post` que le champ est bien enregistré.
- 01/01 (19h30) : **PERCER AVANT LA SORTIE DE L'APPLI** (pm : « fais en sorte qu'on perce tant que l'app est pas encore sortie », « analyse vraiment tous les jours et travaille beaucoup plus pour percer », « je veux que le travail des vidéos soit en effort extra »). 1) **Effort xhigh** pour tout le travail vidéo (réglé avec set_effort_level quand l'outil existe). 2) **Vraie analyse chaque matin avant de créer, jamais sautée** : nos vidéos d'hier sur les 3 comptes RepFix (vues, secondes regardées, partages, commentaires) et pourquoi, surtout les 2 premières secondes ; les vidéos qui explosent dans la niche (@winterarc.ios et autres), chiffres du jour ; chaque vidéo du jour dit ce qu'elle décline et ce qu'on arrête ; bilan de 3 lignes pour pm. 3) **Format jeu « fais-le avec ton téléphone »** (seul format qui perce chez winterarc, 2,4 M vues) : 1er test « squats en rythme » sur Sport2fou le 01/01 (sources `/mnt/project-files/repfix-videos/jeu-rythme-0101/source/`) ; Sport2fou = labo, 2-3 variantes/jour en remplaçant des posts (toujours 3 TikTok/jour/compte). 4) **Règle de décision** : le lendemain, ce qui dépasse nettement ~750 vues ou 50 % regardés est décliné et passé sur les officiels ; le reste s'arrête. 5) **Plus de pub dite** : plus de « abonne-toi, l'appli sort bientôt » ni dans la vidéo ni en légende ; l'appli se voit à l'écran. Légende = accroche + question/défi pour les commentaires + hashtags. Écrit dans la tâche du matin.
- 01/01 (19h30) : **vidéos de Jean** : Jean a mis sur le Drive les scripts voix (anglais + temps exacts) de ses 5 vidéos sans voix (dossier « 4 - Vidéos sans voix… »). On les refait en français (voix Sid calée sur ses temps, ses règles de sous-titres) et on les montre à pm avant de programmer.
- 01/01 (21h40) : **plan marketing RepFix** (https://claude.ai/artifact/CiLCuwT9tjH12zKFSDRYEx, kit : `/mnt/project-files/repfix-marketing/`). pm : « je ne veux pas montrer mon visage ni mon corps » → **jamais de face caméra ni de corps de pm** ; à la place, format « journal de l'appli sans visage » (écran d'iPhone filmé + texte à la 1re personne, coulisses), voix off de pm seulement s'il le propose. Priorités : 1) sortir l'appli, 2) TikTok officiel FR = moteur (US en automatique sans effort en plus, Insta = recopie), 3) après sortie : liste d'attente, avis App Store, micro-créateurs payés au résultat, parrainage, communautés ; pas de pub payante avant une vidéo organique > 10 k vues. Chiffres chaque lundi dans `suivi-lundi.csv`.
- 01/01 (22h) : **hook qui choque + niveau de finition** (pm : « le hook est très important, il faut choquer » ; « vraiment des vidéos travaillées à chaque fois », référence @les_non.dits « rat dans le riz », 980 k vues). 1re seconde = un CHOC (fait vrai et surprenant écrit en grand dès l'image 0) ou un ORDRE AU SPECTATEUR avec minuteur ; jamais de logo ni de titre neutre en 1re image. Exemple du niveau visé : « 1 degré » (`media/repfix-jeu-02-1-degre.mp4`, sources `/mnt/project-files/repfix-videos/accroche-1-degre/source/`). Avant de créer : démonter une vidéo modèle image par image, puis 2 passes de correction au moins. Nouveaux formats 13-15 dans `notes-claude/banque-formats-viraux.md` (métaphore qui bascule, accroche choc + métaphore courte, ordre au spectateur). Volume à ce niveau ≈ 3 vidéos neuves/jour : choix posé à pm (carte), réponse à écrire ici.
