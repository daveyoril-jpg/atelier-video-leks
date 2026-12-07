---
name: script-explainer-fr
description: Écrit et vérifie le script parlé d'une vidéo explicative ou pédagogique en français (fiscalité, droit, gestion, éducation), avec accroche, structure en quatre temps, durée calculée à partir du débit de parole, et contrôle des chiffres et des sources. À utiliser avant toute voix off ou tout plan de plans.
---

# Script explicatif en français

## Débit et durée

Un script se mesure à l'oreille, pas à l'écran. Débit de référence en français : 150 mots par minute pour un contenu pédagogique dense, 165 pour un ton vif, 135 pour des chiffres et des sigles à expliquer. Compte les mots du texte parlé, divise par le débit, ajoute 0,3 s par pause de respiration. Annonce la durée calculée avant de continuer. Un format vertical de 60 s tient en 130 à 160 mots.

## Structure en quatre temps

1. **Accroche (0 à 3 s).** Un fait précis, un enjeu chiffré ou une question dont le public connaît la réponse fausse. Jamais « Bonjour à tous et bienvenue ».
2. **Contexte (3 à 12 s).** Qui est concerné et pourquoi maintenant. Une seule idée.
3. **Cœur (12 s jusqu'aux 8 dernières secondes).** Trois points au maximum. Chaque point : règle, exemple chiffré court, conséquence pratique.
4. **Clôture (8 dernières secondes).** Ce que la personne doit faire, et la source avec la date.

## Style parlé

- Phrases de 8 à 18 mots. Un sujet, un verbe, une idée.
- Chiffres dits comme on les dit : « dix-huit pour cent », pas « 18 % » dans le texte à lire. Dans les sous-titres, on garde « 18 % ».
- Sigles : à la première occurrence, le nom complet puis le sigle. Note la prononciation dans `voix/lexique.txt` (voir voice-pipeline).
- Évite les deux-points en rafale, les formules creuses, les triades automatiques et les contrastes « ce n'est pas X, c'est Y ». Si le skill humanizer est installé, passe le texte dedans avant de valider.
- Le registre suit le public : un chef d'entreprise pressé n'a pas besoin du même vocabulaire qu'un étudiant.

## Porte de validation : le contrôle des faits

Pour chaque chiffre, taux, seuil, date ou article de loi, remplis une ligne dans `sources` de `video.yaml` :

```
- affirmation: "Le taux normal de TVA est de 18 %"
  source: "Code général des impôts 2025, article X"   # nom exact du texte
  url: "https://..."
  verifie_le: 2026-12-07
```

Règles : une affirmation sans source est supprimée ou reformulée en conseil général. Une source de plus de 18 mois sur un texte réglementaire est revérifiée. Si deux sources divergent, dis-le au lieu de choisir sans prévenir. Ajoute à la fin de la vidéo une carte « Source : ... , à jour au ... ».

## Livrable

`script.md` avec, par bloc : le texte à dire, la durée estimée, une indication visuelle d'une ligne. Termine par le décompte total de mots et la durée.
