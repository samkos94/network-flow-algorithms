[English](README.md) | Français

# Algorithmes de flot

Projet de groupe de recherche opérationnelle à l'EFREI Paris (avec Ruben, Aymane, Robin et Nail). Nous avons codé en Python les algorithmes de flot classiques et les avons testés sur 10 graphes.

## Algorithmes

- **Ford-Fulkerson** pour le flot maximal
- **Pousser-réétiqueter** pour le flot maximal, à comparer avec Ford-Fulkerson
- **Flot à coût minimal**, avec les coûts de chaque arc

Pour chaque graphe, le programme affiche la matrice des capacités, le graphe résiduel à chaque étape et le flot final (flot / capacité sur chaque arc), avec le temps d'exécution.

`Complexite.py` lance les algorithmes sur des graphes aléatoires de plus en plus grands et trace les temps d'exécution, pour comparer leur complexité en pratique.

## Lancer le programme

```bash
pip install -r requirements.txt
python Main.py
```

Choisissez un algorithme dans le menu, puis un numéro de graphe (1 à 10). Les graphes sont des fichiers texte dans `graphs/` : la première ligne donne le nombre de sommets, puis vient la matrice des capacités.

Fait avec Python, NumPy et Matplotlib.
