#!/usr/bin/env python3
"""Verifie un fichier SRT pour des sous-titres francais lisibles.

Regles: 2 lignes max, 42 caracteres par ligne, 17 caracteres/seconde max,
duree entre 1 s et 7 s, pas de chevauchement, pas de ligne terminee par une
preposition ou un article (coupure maladroite).
Usage: python3 srt_lint.py sous-titres.srt
"""
import re, sys

MAX_LINE, MAX_CPS, MIN_D, MAX_D = 42, 17.0, 1.0, 7.0
BAD_END = {"le", "la", "les", "un", "une", "des", "de", "du", "à", "au", "aux", "et", "ou", "que", "qui", "en", "dans", "pour", "sur", "avec", "d'", "l'"}

def secs(t):
    h, m, rest = t.split(":")
    s, ms = rest.replace(",", ".").split(".")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000

def main(path):
    text = open(path, encoding="utf-8").read().strip().replace("\r\n", "\n")
    blocks = [b for b in re.split(r"\n\s*\n", text) if b.strip()]
    problems, prev_end = [], 0.0
    for b in blocks:
        lines = b.split("\n")
        idx = lines[0].strip()
        m = re.match(r"(\d+:\d+:\d+[,.]\d+)\s*-->\s*(\d+:\d+:\d+[,.]\d+)", lines[1] if len(lines) > 1 else "")
        if not m:
            problems.append(f"#{idx}: horodatage illisible")
            continue
        start, end = secs(m.group(1)), secs(m.group(2))
        body = lines[2:]
        dur = end - start
        chars = sum(len(l) for l in body)
        if len(body) > 2:
            problems.append(f"#{idx}: {len(body)} lignes (max 2)")
        for l in body:
            if len(l) > MAX_LINE:
                problems.append(f"#{idx}: ligne de {len(l)} caracteres (max {MAX_LINE})")
        if dur < MIN_D:
            problems.append(f"#{idx}: duree {dur:.2f}s trop courte")
        if dur > MAX_D:
            problems.append(f"#{idx}: duree {dur:.2f}s trop longue")
        if dur > 0 and chars / dur > MAX_CPS:
            problems.append(f"#{idx}: {chars / dur:.1f} car/s (max {MAX_CPS:.0f})")
        if start < prev_end - 0.001:
            problems.append(f"#{idx}: chevauche le sous-titre precedent")
        if len(body) > 1:
            last_word = body[0].rstrip().split(" ")[-1].lower()
            if last_word in BAD_END:
                problems.append(f"#{idx}: ligne coupee apres '{last_word}'")
        prev_end = end
    for p in problems:
        print("A CORRIGER", p)
    print(f"{len(blocks)} sous-titres, {len(problems)} probleme(s)")
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
