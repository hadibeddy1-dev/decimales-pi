# π — calcul des décimales de pi

Projet de mathématiques appliquées à l'informatique (Université de Rennes) : implémentation en **Python** de deux algorithmes de calcul des décimales de π, accompagnée d'un rapport en **LaTeX** expliquant les mathématiques derrière.

## 📐 Algorithmes
- **Formule de Machin** (`machin_pi.py`) : calcul des décimales de π en base 10 avec une arithmétique entière en grande précision.
- **Formule BBP** de Bailey–Borwein–Plouffe (`bbp_hex_digit.py`) : extraction directe du *n*-ième chiffre **hexadécimal** de π, sans calculer les précédents.

## ▶️ Utilisation
```bash
python3 machin_pi.py
python3 bbp_hex_digit.py
python3 -m unittest test_pi_algorithms.py   # tests
```

## 📄 Rapport
`rapport.pdf` (source : `rapport.tex`) : démonstrations, explications et analyse des implémentations.

## 🛠️ Technologies
Python · tests unitaires · LaTeX
