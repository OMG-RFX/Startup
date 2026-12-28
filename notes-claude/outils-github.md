# Outils GitHub repérés par pm (28/12/2026)

pm, 28/12 : « prends connaissance de ces dépôts et utilise-les pour ce qu'on fait maintenant et dans le futur si besoin ».
Les deux dépôts sont sous licence **MIT** (usage commercial OK, garder le fichier de licence). Copie figée dans `outils/`.

---

## 1. Cinetic Studio : motion design piloté par Claude (le plus utile)

- Source : https://github.com/Leonxlnx/cinetic (copie : `outils/cinetic-studio/`, commit 07e41b2, v3.1).
- Ce que c'est : un « skill » qui apprend à l'agent à faire un vrai film de motion design : script, typo animée (kinetic type), transitions, calage sur la musique, contrôle de l'export image par image. On garde la vidéo ET le code (on change une couleur en une ligne).
- **À quoi ça nous sert** :
  - **Pubs RepFix** (pm 28/12 : le style 3D ne marche pas → pubs appartenance / urgence) : Cinetic est fait pour ça (typo qui bouge, rythme, accroche dans les 2 premières secondes, lisible sans le son).
  - Vidéos « nouveauté / lancement » : sortie de RepFix sur l'App Store, appli Oh My Glow dispo, nouvelles fonctions (séance à deux, analyse vidéo…).
  - Démo d'écrans de l'appli (mode « walkthrough ») à partir de vraies captures.
  - pm fait du motion design et trouvait nos vidéos « cheap » : Cinetic vise justement un rendu travaillé.
- Comment l'utiliser :
  - Lire `outils/cinetic-studio/SKILL.md` puis la référence utile (`references/motion-design.md` pour une pub en typo, `directing.md` pour une démo d'appli, `launch.md` pour un lancement).
  - **Cloud** : testé le 28/12, ça tourne (Python + ffmpeg). Dépendances : `pip install numpy scipy skia-python uharfbuzz opencv-python-headless` + `apt-get install -y libegl1 libgl1` (sinon skia plante : libEGL manquant).
  - **Mac** : pas de ffmpeg sur les Mac → faire le rendu dans le cloud, ou installer le plugin Claude Code : `/plugin marketplace add Leonxlnx/cinetic` puis `/plugin install cinetic@cinetic` (ou `npx skills add Leonxlnx/cinetic --skill cinetic-studio`).
- Nos réglages à imposer (Cinetic part sur du 1920x1080 60 i/s par défaut) :
  - **Vertical 1080x1920** dès le premier plan, zone sûre TikTok (pas de texte en bas ni à droite).
  - Couleurs RepFix #0B0B0F / #B6FF3B / #F2F1EC ; voix Hugo (ElevenLabs) ; export H.264 10-12 Mbps, AAC 256k, < 25 Mo.
  - Musique : l'outil propose des morceaux libres (CC BY) avec le crédit à mettre. Le crédit CC BY doit aller dans la légende. Sinon garder nos phonks validées.
  - Oh My Glow : on ne crée toujours rien (règle du 21/11) sauf si pm le demande.

## 2. Liquid Glass UI : effet « verre liquide » façon Apple, pour le web

- Source : https://github.com/bilalgursen/liquid-glass (copie du skill : `outils/liquid-glass/`, commit 64e8148). Démo : https://liquidglass.onemorethink.dev
- Ce que c'est : boutons, onglets, cartes, menus, « glisser pour confirmer »… en verre qui réfracte la lumière (WebGL2). Composants **React 19 + Tailwind v4** à copier tels quels (ne jamais réécrire le shader).
- **À quoi ça nous sert** :
  - Pages web : sites RepFix / Oh My Glow, page de partage `repfix/s/`, tableau de bord. Attention : nos pages sont en HTML simple (pas de React) → il faudrait une petite page React compilée (Vite) ; à faire seulement sur une refonte de page.
  - Vidéos : filmer une maquette d'écran en verre (rendu « iOS 26 ») pour une pub ou une démo (avec Cinetic, export Canvas image par image).
  - **Pas pour l'appli iPhone** : RepFix est en SwiftUI, où le verre liquide existe déjà en natif (`.glassEffect()` depuis iOS 26). On ne porte pas ce code dans l'appli.
- Comment l'utiliser : lire `outils/liquid-glass/SKILL.md` (choisir le composant par son verbe : Press, Travel, Hold…), installer avec `npx shadcn@4.24.1 add https://liquidglass.onemorethink.dev/r/liquid-glass.json`.

## 3. Le 3e lien n'est pas un dépôt : article « How to make your App impossible to ignore »

- Source : https://x.com/michael_dng/status/2124696299677372692 (Michael, Nexgen, 23/11/2026). Pas de code, une méthode marketing pour les applis. Ce qu'on en garde (résumé à nous) :
  1. **Une seule cible très précise** qui se dit « c'est moi » (âge, situation, problème). RepFix : ex. l'étudiant qui va à la salle depuis 6 mois et stagne. Oh My Glow : la lycéenne qui veut une routine simple.
  2. **Carte d'attention** : les centres d'intérêt de la cible × les plateformes (TikTok = découvrir, YouTube = voir l'appli marcher, Reddit / avis = vérifier). Pour chaque idée : « ils s'intéressent à X, preuve (liens), comment l'appli aide, vidéo à tester ».
  3. **Vidéo « hors norme »** = vues ÷ médiane des 10-20 dernières vidéos du compte (5x, 10x, 20x). Un seul buzz n'est pas une tendance : il faut 3 exemples sur au moins 2 comptes. → à appliquer dans l'étude concurrents du matin (`etude-concurrents-repfix.md`).
  4. Classement (sans budget) : en tête Reddit et tutos / comparatifs YouTube ; puis affiliation créateurs et petits créateurs ; short-form sur nos propres comptes = utile mais probabilité moyenne. Podcasts = en bas.
  5. **Un message, plusieurs formes** : une même idée déclinée en Reel, carrousel, tuto, réponse à un commentaire.
  6. **Mesurer** : par action, le coût, les installs, les utilisateurs actifs, les payants. Nous : abacus + `?ct=` App Store ; Process propose PostHog (`aso_posthog_*`) si on veut le parcours dans l'appli.
  7. Tenir dans la durée : poster longtemps, pas une rafale.

## 4. Effets sonores : Openverse + Real SFX + Earshot (TikTok envoyé par pm, 28/12 14h23)

Source : TikTok @0xloucash (« Claude est nul en effets sonores, voici 3 dépôts »). Les 3 outils vont ensemble : **Openverse** trouve de vrais sons libres, **Real SFX** repère dans la vidéo chaque moment qui demande un son et le pose à la frame exacte, **Earshot** écoute / compare les sons (Claude ne peut pas entendre) et en fabrique un par code si rien ne colle. Tous gratuits, **aucune clé API**.

- **Openverse** (openverse.org, API publique sans compte, 5 M+ de sons sous licence libre). Script : `outils/openverse/openverse.py` (repris du skill MIT santiagobarrient-sketch/efectos-de-sonido, en espagnol : `buscar "whoosh" --licencia cc0`, `bajar ID --tipo whoosh`, `creditos`). La bibliothèque va dans `SFX_BIBLIOTECA` (par défaut `~/Documents/Sonidos SFX/openverse`) avec un `catalog.json` que Real SFX lit.
  - Licences : **CC0 / domaine public par défaut**. CC BY seulement si on met le crédit dans la légende. Jamais NC (non commercial) ni ND : nos pubs sont commerciales.
  - Cloud : api.openverse.org autorisé par pm le 28/12 (testé : recherche OK). Les fichiers sont souvent sur cdn.freesound.org : si le téléchargement est bloqué, demander à pm d'autoriser ce domaine (carte envoyée le 28/12).
- **Real SFX** (github.com/Clipwing/skills, scripts MIT, sons uisfx CC0 ; copie `outils/real-sfx/`, commit edbefcb). `python scripts/setup.py check`, puis `look.py FILM.mp4`, `find_moments.py` / `suggest_cues.py` (ou `from_cues.py` si on a la liste des moments), `mix.py --voice-safe` (on garde la voix Hugo), `verify.py`, `critique.py`. Rend un nouveau MP4 + une piste WAV des effets + un rapport. Sans bibliothèque : seulement 78 sons d'interface (uisfx). Ajouter la bibliothèque Openverse dans `config.json` → `libraries`, puis `build_index.py`. Testé dans le cloud le 28/12 : OK (ffmpeg, node, uisfx).
- **Earshot** (github.com/Leonxlnx/earshot, MIT, même auteur que Cinetic ; skills copiés dans `outils/earshot/`, commit 613c867). Installer : `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` (PAS `pip install earshot`, c'est un autre projet). `earshot make "a fast whoosh transition" -o w.ogg` (922 sons rendus par code, libres de droits), `earshot build` pour composer un son, et l'écoute d'un fichier (description en mots + chiffres). Serveur MCP + plugin Claude Code dispo. Le skill `real-sound` d'Earshot fait aussi la bande-son complète d'un film (musique coupée sur la mesure, foley, mastering). Testé dans le cloud le 28/12 : whoosh et impact générés.
- **Quand** : sur CHAQUE vidéo RepFix qu'on fabrique (pubs Cinetic comprises) : un son pour chaque action visible (whoosh sur les transitions, impact sur le texte qui tombe, pop sur les cartes), voix devant, musique ~7 dB dessous. Viser −14 LUFS, pic < −1 dBTP. Dire ce qui a été mesuré, jamais « ça sonne bien ».

## 5. Article de Tobi « How to Make Claude Design Like a Real Studio » (pm, 28/12 15h26)

- Source : https://x.com/tobiadonadon_/status/2124269680122638822. Il présente **Construct Design** (bibliothèque de 223 designs + un MCP), mais elle est réservée à sa communauté **payante** (clé personnelle) → **pas installée** (règle : outils gratuits). Si pm a une clé un jour : `claude mcp add --transport http construct-design "https://www.tobiadonadon.com/api/mcp?key=…"` (ne jamais écrire la clé dans ce dépôt public).
- Ce qu'on garde, gratuit (à appliquer à chaque page web, écran d'appli ou visuel de pub) :
  1. **Les 4 looks par défaut d'une IA** : « édition papier » (titre serif avec un mot en italique de couleur, petites étiquettes en police mono partout), « page de lancement » (fond noir, halo violet, capture penchée), « tableau de bord » (4 cartes de chiffres avec mini-courbes), « outil de dev sombre ». Si notre page a 3 traits de l'un d'eux → revenir à l'idée.
  2. **Un seul geste signature** : une interaction qu'on raconterait à un pote (le fondu au scroll ou la carte qui se soulève au survol ne comptent pas).
  3. **Test du logo** : mettre le logo d'un concurrent sur notre page ; si rien ne cloche, notre idée n'est pas sur la page.
  4. Piège inverse : « pas générique » donne le portfolio de studio (fond blanc cassé, titre géant, numéros en mono, horloge). Viser **précis**, pas forcément minimal.
- Pour RepFix : l'identité noir #0B0B0F + vert citron frôle le look « outil de dev sombre » → le geste signature et le test du logo sont d'autant plus importants (pubs, site, écrans App Store).

## Règle

Avant de créer une vidéo RepFix (pub, lancement, démo) : regarder si Cinetic convient. Avant de refaire une page web avec un effet verre : Liquid Glass. Avant un plan marketing ou l'étude concurrents : la méthode du point 3. Pour tout design (page, écran, pub) : les 4 looks à éviter + geste signature + test du logo (point 5). Pour le son de chaque vidéo : Openverse + Real SFX + Earshot (point 4).
