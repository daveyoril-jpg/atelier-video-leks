---
name: captions-fr
description: Produit et valide des sous-titres français lisibles pour Reels, TikTok et Shorts, avec transcription locale, coupure intelligente des lignes, vitesse de lecture maîtrisée, accents et espaces insécables corrects, mise en valeur des mots clés. À utiliser pour sous-titrer une vidéo ou valider un fichier SRT.
---

# Sous-titres français

## Obtenir le texte

1. Si le script existe, partez du script : il est déjà juste. Alignez-le sur l'audio avec un aligneur local (par exemple `whisper` ou `whisperx`) pour obtenir l'horodatage mot à mot.
2. Sinon, transcrivez localement avec le modèle `medium` ou `large-v3`, langue `fr`, puis relisez les noms propres, sigles et chiffres, qui sont les erreurs les plus fréquentes.

## Règles de mise en forme

- 2 lignes au maximum, 42 caractères par ligne (22 à 28 pour de gros sous-titres animés mot à mot en vertical).
- 17 caractères par seconde au plus. Durée d'affichage entre 1 et 7 secondes.
- Coupe aux frontières de sens : jamais après un article, une préposition, « et », « que », ni entre un nom et son adjectif court.
- Espace insécable avant `:`, `;`, `!`, `?`, `%`, `€`, et entre un nombre et son unité. Guillemets français « ainsi ».
- Accents sur les majuscules (À, É). Apostrophe typographique cohérente dans tout le fichier.
- Nombres : chiffres dans les sous-titres (« 18 % », « 2025 »), même si la voix les dit en lettres.
- Pas de point final sur les sous-titres d'une ligne. Pas de sous-titre qui commence par une virgule.

## Style incrusté

Police grasse et lisible, contour de 4 à 6 px, une couleur d'accentuation unique sur les mots clés (un mot sur dix environ), position verticale autour de 65 % de la hauteur pour rester hors des boutons de l'interface. Animation d'entrée courte (80 à 120 ms).

## Porte de validation

Lance `python3 scripts/srt_lint.py sous-titres.srt`. Corrige tout ce qui est signalé. Livre aussi le SRT séparé, utile pour les plateformes qui acceptent les sous-titres en fichier et pour l'accessibilité.
