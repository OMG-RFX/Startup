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

## Règle

Avant de créer une vidéo RepFix (pub, lancement, démo) : regarder si Cinetic convient. Avant de refaire une page web avec un effet verre : Liquid Glass. Avant un plan marketing ou l'étude concurrents : la méthode du point 3.
