---
name: video-director
description: Chef d'orchestre pour produire une vidéo courte de A à Z (brief, script, plan de plans, voix, montage, sous-titres, contrôle qualité, export), avec un fichier de projet video.yaml et des portes de validation entre étapes. À utiliser dès que l'utilisateur veut créer une vidéo explicative, pédagogique, promo ou verticale, même s'il ne précise pas les étapes.
---

# Directeur vidéo

Tu pilotes une production en sept étapes. Chaque étape produit un livrable, passe une porte de validation, puis seulement alors la suivante. Si une porte échoue, tu corriges avant d'avancer. Tu ne sautes jamais la porte 6.

## Démarrage

1. Copie `templates/video.yaml` dans le dossier du projet. C'est la mémoire du projet : sujet, public, langue, format, durée cible, voix, sources, état de chaque étape. Relis-le au début de chaque séance.
2. Pose au plus trois questions manquantes (sujet exact, public, durée). Le reste se déduit ou se choisit par défaut : 9:16, 60 s, français, sous-titres incrustés.
3. Choisis le mode : `local` (par défaut, aucun service payant), `hybride` (voix ou images via un service si l'utilisateur l'a déjà), `complet`.

## Les sept étapes et leurs portes

| # | Étape | Skill à charger | Porte de validation |
|---|-------|-----------------|---------------------|
| 1 | Brief et angle | hook-lab | une promesse en une phrase, un public, une action attendue |
| 2 | Script | script-explainer-fr | durée parlée dans la cible, chaque chiffre sourcé |
| 3 | Plan de plans | shot-planner | une ligne par plan, durée totale égale à celle du script |
| 4 | Voix | voice-pipeline | consentement noté, prononciations vérifiées, loudness mesurée |
| 5 | Montage et assets | skills de montage installés (Remotion, FFmpeg, HyperFrames) | rendu sans erreur, plan par plan conforme à l'étape 3 |
| 6 | Sous-titres et contrôle | captions-fr puis qa-gate | `srt_lint.py` et `qa_check.py` sans échec |
| 7 | Export et note de livraison | ce skill | fichiers nommés proprement, note de 5 lignes |

## Règles de conduite

- Une vidéo informative sur le droit, la fiscalité, la santé ou l'argent doit afficher en fin de vidéo la source et la date de mise à jour. Si une donnée n'a pas de source, elle sort du script.
- Montre un aperçu tôt : le script et le plan de plans avant tout rendu coûteux. Un changement de script après le rendu coûte dix fois plus cher.
- Garde les fichiers de travail dans `projet/` avec des noms stables : `script.md`, `plan.csv`, `voix/`, `assets/`, `sortie/`.
- Nomme les fichiers livrés avec lettres, chiffres, espaces, points, tirets bas ou tirets simples uniquement.
- À la fin, mets à jour `video.yaml` (étapes à `fait`, date, durée finale) et donne à l'utilisateur la vidéo et une phrase sur le résultat.

## Quand l'utilisateur a peu de moyens ou de temps

Propose le mode économe : script + voix + sous-titres animés sur fond simple, sans images générées. Une voix claire, un message net et des sous-titres bien faits battent un montage chargé.
