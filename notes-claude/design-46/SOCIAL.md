# Séance à deux et partage (build 46)

pm, 27/12 22h01 : « se connecter ça marche, mais après l'écran est trop nul, on ne peut rien faire ». Il veut une vraie séance en même temps : un qui propose, les deux d'accord, écran scindé avec l'avancée, les poids et le temps restant de l'autre, qu'on peut cacher ou afficher. « Si ce n'est pas possible, on l'enlève. » Et : « le partage de programme et de séance lui donne une ligne de code, mais rien d'autre ».

Maquettes : `seance-a-deux.jpg` (5 écrans), `partage.jpg` (3 écrans).

## A. Séance à deux
### Avant
1. Connexion : garder l'actuelle (à côté, ou à distance par FaceTime). Dès que c'est connecté, on arrive sur « On fait quoi, ensemble ? », jamais sur un écran vide.
2. Celui qui a invité propose : sa séance du jour, celle de l'autre, ou une autre. Bouton « Laisser Sam choisir » pour passer la main.
3. L'autre reçoit la proposition avec la liste des exercices : « D'accord, on y va » ou « Proposer autre chose » (la main change de côté, autant de fois que voulu).
4. Interrupteur « Chacun sa séance » : chacun garde la sienne, l'écran partagé reste le même.
5. Même séance : chacun garde SES charges et SES reps visées. Un exercice impossible avec le matériel de l'autre est remplacé chez lui par l'équivalent (même muscle), et c'est écrit.
6. Départ commun : 3, 2, 1 sur les deux écrans.

### Pendant
- Trois affichages, changés d'un toucher et retenus : **Moi** (l'autre réduit à une fine barre avec son avancée), **Les deux** (deux colonnes, ou mon écran en haut et l'autre en bas), **L'autre** en grand.
- Ce qu'on voit de l'autre : exercice et son image, série x sur y, poids et reps de chaque série faite, en série ou en repos avec le décompte, pourcentage de la séance, temps restant estimé. Mis à jour en moins d'une seconde quand on est à côté.
- Mon bouton « Série faite » reste au même endroit dans les trois affichages.
- Quand l'autre finit une série, bat un record ou termine : courte ligne et vibration légère. Pas de fenêtre.
- Réglage « Cacher mes poids » : l'autre voit alors les séries, pas les charges.
- iPhone tourné à l'horizontale : les deux moitiés côte à côte.

### Quand ça coupe
- L'écran ne se met pas en veille pendant une séance à deux.
- Chaque message envoyé contient l'état COMPLET de la séance (numéro, heure), pas seulement le dernier changement : après une coupure, un appel ou un passage dans une autre appli, le premier message remet tout d'aplomb.
- Coupure : ma séance continue exactement comme seul, l'autre passe en gris avec « dernière info il y a 2 min », et la reconnexion est automatique, sans redemander.
- Appli de l'autre fermée ou séance quittée : le dire, proposer de finir seul. Rien de ma séance n'est perdu.
- Versions différentes de l'appli : message clair, pas un écran vide.

### Après
- Récapitulatif à deux colonnes (minutes, séries, reps, records), séance gardée dans l'historique avec le prénom de l'autre, « Refaire avec Sam ».

### Preuve demandée avant d'écrire « ça marche »
Deux simulateurs, séance complète de bout en bout, filmée ou capturée des DEUX côtés à chaque étape : même séance ; chacun sa séance ; contre-proposition ; matériel différent ; coupure de 2 minutes au milieu puis retour ; un des deux finit avant ; français d'un côté, anglais de l'autre ; kg d'un côté, lb de l'autre. Le Bluetooth entre deux vrais iPhone ne peut pas être prouvé au simulateur : le dire, pm le testera avec un ami.
Si un de ces cas ne peut pas être rendu fiable, me le dire tout de suite : pm préfère enlever la fonction plutôt que la laisser à moitié.

## B. Partage d'une séance, d'un programme, d'un défi, d'une invitation
Règle générale : personne ne doit jamais recevoir un code sans savoir quoi en faire.
1. On envoie un LIEN avec un texte normal (« Je t'ai envoyé ma séance pecs et bras. Touche le lien pour l'ouvrir. »), plus aucune ligne de code visible.
2. Adresse : `https://omg-rfx.github.io/Startup/repfix/s/#v=1&k=seance&l=fr&de=Alex&t=Pecs%20et%20bras&n=7&m=38&e=Pompes|Pompes%20archer|Rowing%20au%20sac&d=<code actuel>`
   - `k` : seance, programme, defi ou invitation. `l` : fr ou en. `de` : prénom (facultatif). `t` : titre. `n` : nombre d'exercices (ou de séances pour un programme). `m` : minutes. `e` : noms séparés par `|` (exercices, ou jours pour un programme), 12 au plus. `d` : le code que l'appli fabrique déjà, inchangé.
   - Tout est après le `#` : rien n'est envoyé au serveur. Pas de poids, de mesures ni de photo.
   - Encoder chaque valeur (encodeURIComponent). Garder le lien le plus court possible.
3. La page affiche la séance, un bouton « Ouvrir dans RepFix » (`repfix://recevoir?v=1&k=…&d=…`), et les étapes pour quelqu'un qui n'a pas l'appli. Je la fabrique.
4. L'appli reconnaît `repfix://recevoir`, vérifie le contenu (taille, exercices connus, valeurs possibles : ce lien peut venir de n'importe qui), puis affiche « Alex t'envoie une séance » et les 3 choix qui existent déjà. Appli ouverte ou fermée, questionnaire pas encore fait : la séance attend et s'ouvre après.
5. AirDrop : le fichier s'ouvre directement dans l'appli, même écran.
6. Secours : « J'ai reçu un code » avec le bouton Coller du système, pour les anciens codes et les applis qui bloquent les liens.
7. Exercice inconnu de la version de l'autre : proposer l'équivalent ou dire de mettre à jour, jamais une séance vide.
