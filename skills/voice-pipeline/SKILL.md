---
name: voice-pipeline
description: Prépare, génère et contrôle la voix off d'une vidéo (voix de l'utilisateur clonée avec son accord, voix de synthèse ou enregistrement direct), avec lexique de prononciation français, consentement noté, normalisation à -14 LUFS et vérification à l'oreille. À utiliser avant le montage dès qu'une voix est nécessaire.
---

# Pipeline de voix

## 1. Consentement et transparence

- Ne clone qu'une voix dont la personne a donné l'accord clair, de préférence la sienne. Note dans `video.yaml` : `voix.proprietaire`, `voix.accord: oui`, `voix.date`.
- Pas d'imitation d'une personnalité, d'un élu ou d'un proche sans accord écrit.
- Si la voix est synthétique, indique-le dans la description de la vidéo (« voix générée avec l'accord de son propriétaire »).

## 2. Choisir le moteur

| Situation | Choix |
|-----------|-------|
| L'utilisateur peut enregistrer | Enregistrement direct, meilleur résultat, zéro risque |
| Voix de l'utilisateur déjà clonée dans un outil qu'il utilise | Cet outil, via ses réglages existants |
| Aucun service payant | Moteur ouvert local de synthèse (par exemple F5-TTS, Piper) avec 10 à 30 s de voix propre |

Ne change pas de moteur en cours de projet : le timbre doit rester identique d'une vidéo à l'autre.

## 3. Lexique de prononciation

Crée `voix/lexique.txt` avant toute génération. Une ligne par mot difficile : `CGI -> C G I`, `FCFA -> franc C F A`, `DGI -> D G I`, noms propres, lieux africains, chiffres longs écrits en toutes lettres. Génère d'abord un court échantillon de dix secondes qui contient tous ces mots, écoute-le, corrige le lexique, puis seulement génère la voix complète.

## 4. Génération

- Découpe le script en phrases, une par fichier, `voix/001.wav`, `voix/002.wav`. Une erreur se corrige sans tout régénérer.
- Réglages de départ : vitesse 1,0, stabilité élevée. Pas de bruit de fond.
- Insère 0,25 s de silence entre phrases, 0,5 s entre blocs, avec FFmpeg.

## 5. Mixage et loudness

Assemble les phrases, pose une musique à -26 LUFS sous la voix si besoin (abaisse-la de 8 dB pendant que la voix parle), puis normalise la vidéo finale avec `scripts/normalize_audio.sh` : cible -14 LUFS intégrés, crête vraie sous -1,5 dBTP.

## Porte de validation

Écoute en entier au casque puis sur un haut-parleur de téléphone. Cherche : mots mal prononcés, respirations coupées, claquements, sauts de timbre. Mesure avec `qa_check.py`. Si un seul de ces points échoue, régénère uniquement la phrase fautive.
