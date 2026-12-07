# Atelier Vidéo

Suite de skills pour agents (Claude, Codex, Cursor et tout agent qui lit des fichiers `SKILL.md`) qui conduit une vidéo courte de l'idée à l'export, avec des portes de validation entre chaque étape. Pensée d'abord pour le français et pour les vidéos pédagogiques qui doivent être exactes (fiscalité, droit, gestion, éducation).

*English summary: a set of agent skills that runs a short-video production end to end with validation gates, French-first (captions, speech rate, pronunciation lexicon), source tracking for factual videos, and runnable QA scripts. Local-first: no paid service required.*

## Ce qui le distingue

Les suites de skills vidéo existantes se concentrent surtout sur le montage ou sur la viralité. Celle-ci ajoute ce qui manque souvent quand la vidéo doit informer :

- **Un contrat de projet** (`templates/video.yaml`) que l'agent relit à chaque séance, donc pas de dérive entre le brief, le script et le rendu.
- **Des portes de validation** : on n'avance pas tant que l'étape en cours n'est pas conforme.
- **Un contrôle des faits intégré** : chaque chiffre ou règle cité a une source et une date, et la vidéo finit sur une carte de source.
- **Le français d'abord** : durée calculée au débit de parole français, lexique de prononciation des sigles, sous-titres avec espaces insécables et coupures de sens.
- **Local d'abord** : le mode par défaut n'exige aucun service payant. Les services de voix ou d'image sont optionnels.
- **La voix avec consentement** : accord noté, mention de synthèse, pas d'imitation.
- **Des scripts qui s'exécutent** : contrôle qualité vidéo (`qa_check.py`), validation de sous-titres (`srt_lint.py`), normalisation sonore (`normalize_audio.sh`).

Je ne prétends pas qu'aucun projet ne fasse l'une de ces choses isolément. L'intérêt est de les réunir dans un même flux.

## Contenu

```
skills/
  video-director/        chef d'orchestre, 7 étapes, 7 portes
  script-explainer-fr/   script parlé, durée, contrôle des faits
  shot-planner/          plan de plans, zones de sécurité 9:16, cohérence visuelle
  voice-pipeline/        voix, consentement, lexique, loudness
  captions-fr/           sous-titres français lisibles
  hook-lab/              angle, accroches, titre, miniature
  qa-gate/               contrôles automatiques et manuels
scripts/                 qa_check.py, srt_lint.py, normalize_audio.sh
templates/               video.yaml, plan.csv
```

## Installation

Copiez le dossier de chaque skill (`skills/<nom>`) dans le dossier de skills de votre agent, ou téléversez-le comme skill dans Claude. Gardez `scripts/` et `templates/` dans votre projet pour que les skills puissent les appeler.

Prérequis des scripts : Python 3 et FFmpeg (avec ffprobe).

## Utilisation

Demandez par exemple : « Fais une vidéo verticale de 60 secondes qui explique le délai de déclaration de la TVA aux PME ». `video-director` crée le projet, pose au plus trois questions, puis déroule les étapes.

Contrôle d'une vidéo finie :

```
python3 scripts/qa_check.py video.mp4 --profile vertical --max-seconds 90
python3 scripts/srt_lint.py video.srt
```

## Compagnons recommandés

Ces skills orchestrent le travail et délèguent le rendu à des outils de montage. Ils fonctionnent bien avec Remotion, HyperFrames, FFmpeg et les skills listés dans `CREDITS.md`.

## Limites

- Les skills décrivent une méthode : le rendu dépend des outils de montage installés.
- Le contrôle des faits dépend de la rigueur des sources fournies, il ne remplace pas une relecture par un expert.
- Les scripts ont été testés sur des vidéos de démonstration, pas sur toutes les chaînes de production.

## Licence

MIT, voir `LICENSE`.
