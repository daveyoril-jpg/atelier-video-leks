---
name: qa-gate
description: Contrôle qualité automatisé et manuel d'une vidéo finie avant publication (résolution, fréquence d'images, durée, loudness, crêtes audio, silences, écrans noirs, sous-titres, zones de sécurité, sources). À utiliser avant tout export final ou toute publication.
---

# Porte qualité

## Contrôles automatiques

```
python3 scripts/qa_check.py sortie/video.mp4 --profile vertical --max-seconds 90
python3 scripts/srt_lint.py sortie/video.srt
```

`qa_check.py` vérifie : présence vidéo et audio, 1080 x 1920 (ou 1920 x 1080), 24 à 60 images par seconde, codec H.264 ou HEVC, durée maximale, loudness entre -16 et -12 LUFS, crête vraie sous -1 dBFS, aucun silence de plus de 1,5 s, aucun écran noir de plus de 0,4 s. Un échec renvoie le code 1 : corrige et relance, ne publie pas.

Pour réparer la loudness : `scripts/normalize_audio.sh entree.mp4 sortie.mp4`.

## Contrôles manuels (cinq minutes)

1. Premier plan : l'accroche est lisible et audible dans les 3 premières secondes.
2. Capture du plan à 25 %, 50 % et 75 % : rien de coupé, texte hors des bandes d'interface.
3. Sous-titres : relus en entier, aucun nom propre ou chiffre faux.
4. Chaque chiffre ou règle citée est dans la liste de sources de `video.yaml`, avec date.
5. Sons : aucun extrait de musique ou de voix sans droit. Mentionne les licences des musiques et images utilisées.
6. Visionnage sur un vrai téléphone, son réglé à 50 %.

## Rapport

Termine par un bloc de cinq lignes : résultat des contrôles, durée finale, taille du fichier, points qui restent faibles, décision (publier ou corriger).
