# Le Mystère du Louvre

**Projet Python TI101 · EFREI · P1 SC1**  
Jules Labrousse et Romain Vergé-Palles

## Présentation du projet

Pour ce projet, nous avons réalisé un jeu d’enquête en Python qui se joue dans le terminal. Quatre bijoux ont disparu de la galerie d’Apollon au Louvre. Le joueur incarne le détective chargé de comprendre ce qui s’est passé pendant la nuit.

Au début de chaque partie, le programme choisit au hasard l’un des quatre scénarios possibles. Les témoignages et les indices dépendent de ce tirage. On peut donc rejouer sans forcément retrouver le même coupable.

## Installation et lancement

Il faut avoir Python 3 et Git installés sur son ordinateur. Le jeu ne nécessite aucune bibliothèque supplémentaire.

Pour récupérer le projet et lancer une partie, ouvrir un terminal et saisir les commandes suivantes.

```bash
git clone https://github.com/JujuHunter/louvre-labrousse-vergepalles-SC1.git
cd louvre-labrousse-vergepalles-SC1
python main.py
```

Dans PyCharm, on peut aussi ouvrir le dossier du projet et exécuter `main.py`. Il faut rester à la racine du projet pour que le programme trouve les fichiers du dossier `data`.

![Lancement du jeu et saisie du nom du détective](captures/accueil.png)

## Déroulement du jeu

L’enquête se déroule en six chapitres.

1. **Découverte du vol.** Le directeur du musée présente les bijoux disparus et les circonstances du vol.
2. **Inspection de la scène.** Le joueur examine les vitrines et résout une énigme pour accéder à la salle des caméras.
3. **Interrogatoires.** Il peut interroger sept visiteurs et cinq employés. Il doit ensuite retrouver le mot qui revient le plus souvent dans le registre de nuit.
4. **Analyse des indices.** Le joueur consulte son dossier, repère une incohérence parmi trois propositions et découvre le classement des suspects.
5. **Reconstitution chronologique.** Il remet six événements dans l’ordre en saisissant les lettres affichées, séparées par des espaces.
6. **Accusation finale.** Il désigne un visiteur et éventuellement un employé complice. Il peut aussi répondre `aucun` s’il pense que le vol n’a jamais eu lieu.

Pendant les interrogatoires, on utilise les codes `V01` à `V07` pour les visiteurs et `E01` à `E05` pour les employés. La commande `AIDE` rappelle les codes et `SUITE` met fin aux interrogatoires.

![Saisie d’un code invalide puis interrogatoire d’un témoin](captures/interrogatoire.png)

Le score du détective dépend des interrogatoires, des quatre mini-jeux et du verdict. Chaque personnage a aussi son propre score de suspicion, compris entre 0 et 100. Ce score varie selon les indices découverts. Un témoin peut paraître nerveux même s’il est innocent.

Le jeu sauvegarde la progression après chacun des cinq premiers chapitres. Au lancement suivant, après avoir saisi un nom, tapez `y` pour reprendre la partie ou `n` pour en commencer une nouvelle.

## Répartition du travail

- **Jules** a travaillé sur le lancement du jeu, les fonctions utilitaires, les sauvegardes, la gestion des indices, le calcul des scores de suspicion et les deux premiers chapitres.
- **Romain** a travaillé sur le chargement des personnages, les interrogatoires, les quatre mini-jeux, les chapitres 3 à 6, le verdict et le rapport final.

Nous avons tous les deux participé à la génération aléatoire de l’affaire et à l’intégration des différents modules dans `jeu.py`.

## Journal de bord

**Fin novembre et début décembre**, nous avons créé le dépôt GitHub et séparé le projet en plusieurs fichiers pour pouvoir avancer en parallèle. Nous avons commencé par la lecture des fichiers JSON, la création du détective et les sauvegardes.

**Du 9 au 20 décembre**, nous avons relié les trois premiers chapitres. Avant le dépôt intermédiaire, nous avons notamment corrigé la saisie du nom et la question de reprise de partie. Une faute de frappe pouvait lancer une nouvelle enquête.

**Du 23 décembre au 1er janvier**, nous avons terminé les deux derniers mini-jeux, l’analyse des indices et l’accusation finale. Nous avons ensuite relié les six chapitres et ajouté l’écriture du rapport.

## Difficultés rencontrées

Pour le jeu des horaires, les événements sont déjà rangés dans l’ordre chronologique dans le fichier JSON. En gardant la lettre d’origine de chaque événement, la solution aurait toujours été `a b c d e f`. Nous avons donc mélangé les indices de la liste et attribué les lettres selon la position à l’écran.

![Événements mélangés au chapitre 5](captures/horaires.png)

Il fallait aussi pouvoir quitter le jeu juste avant l’accusation. À la fin du chapitre 5, le programme enregistre le chapitre 6 comme prochaine étape. Nous avons placé l’accusation en dehors de la boucle pour que le verdict ne se répète pas.

## Tests et résultats

Voici quelques essais réalisés sur une copie du jeu avec Python 3.12. Les saisies ont été simulées pour pouvoir répéter les tests.

| Essai | Résultat observé |
|---|---|
| Entrer uniquement des espaces pour le nom | Le jeu redemande un nom. |
| Saisir `Z99`, puis interroger deux fois `V01` | Le code inconnu est refusé. Les deux interrogatoires rapportent 5 points au total. |
| Répondre `Z` au QCM | Le jeu redemande une lettre sans retirer de tentative. |
| Reprendre au chapitre 6 avec `y` | Le nom, le score, les indices et le scénario sont conservés. |
| Saisir `E02` à la place d’un code de visiteur | Le jeu signale l’erreur et redemande un code. |

![État du détective lors de la reprise de la partie](captures/reprise.png)

Les tests des quatre scénarios ont permis d’obtenir les quatre verdicts possibles. À la fin de chaque partie, le score et le dénouement figurent dans `data/rapport_final.txt` et dans `data/journal_enquete.txt`. La sauvegarde est alors réinitialisée.

![Verdict et score final du détective](captures/verdict.png)

## Limites connues

Le jeu gère une sauvegarde absente ou vide. En revanche, si le fichier contient du JSON mal écrit, le chargement peut interrompre le programme. Une seule partie peut être sauvegardée à la fois.
