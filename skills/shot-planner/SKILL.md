---
name: shot-planner
description: Transforme un script en plan de plans (shot list) pour vidéo verticale 9:16 ou horizontale, en réunissant le choix des valeurs de plan, de l'optique, de la lumière, des raccords et des zones de sécurité des plateformes. À utiliser entre le script et le montage ou la génération d'images et de clips.
---

# Plan de plans

Un plan de plans est un tableau, pas un récit. Une ligne par plan, dans `plan.csv`, avec ces colonnes : `n, debut_s, duree_s, texte_dit, valeur_de_plan, angle, mouvement, lumiere, visuel, transition, notes`.

## Règles de découpe

- Un plan par idée. Durée typique en vertical : 1,5 à 4 s. Au-delà de 5 s sans mouvement ni changement de texte, l'attention chute.
- Alterne les valeurs de plan : jamais trois plans de même taille d'affilée. Gros plan pour l'émotion ou le chiffre, plan moyen pour l'explication, plan large pour situer.
- Respecte les raccords : garde le même côté de l'écran pour un personnage qui regarde ou marche (règle des 180°), change nettement d'angle ou de taille entre deux plans du même sujet, enchaîne sur un mouvement plutôt que sur un temps mort.
- Chaque plan finit dans un état que le suivant reprend : position, regard, accessoire. Note-le dans `notes`.
- La durée de la colonne `duree_s` additionnée doit égaler la durée du script à 0,5 s près.

## Zones de sécurité 9:16 (1080 x 1920)

Garde tout texte et tout visage hors de ces bandes : haut 220 px, bas 420 px, droite 140 px (boutons de l'interface). Les sous-titres se placent autour de 62 à 68 % de la hauteur, à l'intérieur de la zone sûre. Test rapide : `qa-gate` propose une capture avec gabarit.

## Optique et lumière en une ligne

Écris l'optique et la lumière dans une phrase réutilisable par un modèle d'image ou de vidéo : « 50 mm, faible profondeur de champ, lumière clé douce à gauche, contre-jour chaud, ambiance cabinet de conseil ». Ne change pas cette phrase d'un plan à l'autre d'une même scène : c'est ce qui garde la cohérence visuelle.

## Personnages et lieux récurrents

Fixe une fois pour toutes une fiche : visage, âge apparent, tenue, couleurs, lieu. Colle la même description mot pour mot dans chaque prompt d'image ou de clip. Si la vidéo est une explication sans personnage, remplace par une charte : couleurs hexadécimales, police, forme des cartes, animation d'entrée.

## Choix des visuels, du plus sûr au plus risqué

1. Texte animé et schémas faits au montage (fiable, rapide, gratuit).
2. Captures réelles et enregistrement d'écran.
3. Images libres de droits ou images générées.
4. Clips générés par IA (lent, incohérent, à réserver aux plans d'ambiance de 2 à 3 s).

## Porte de validation

Relis le tableau à voix haute avec le script. Chaque phrase dite a un visuel, aucun visuel ne contredit ce qui est dit, et le total de durée est juste.
