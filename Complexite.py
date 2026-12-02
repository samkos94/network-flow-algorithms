# -*- coding: utf-8 -*-


import time
import random
import numpy as np
import matplotlib.pyplot as plt
from Graphe import Graph
import FlotMax
import FlotMin as Flotmin

# Initialisation de colorama pour les couleurs ANSI
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    class _Alias:
        RESET = ''
    Fore = Style = _Alias()


def generate_random_graphe(n):
    """
    Génère un graphe aléatoire de taille n avec matrices capacité et coût.
    Retourne un objet Graph prêt pour le calcul de flot.
    """
    C = np.zeros((n, n), dtype=int)
    D = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(n):
            if i != j:
                C[i, j] = random.randint(1, 100)
                D[i, j] = random.randint(1, 100) if C[i, j] > 0 else 0
    graphe = Graph(n=n, C=C, D=D)
    # Calcul initial du flot maximal pour passer à flotmin
    graphe.valeur_flot = FlotMax.ford_fulkerson(graphe)
    return graphe


def time_execution_ford_fulkerson(graphe):
    t0 = time.perf_counter()
    FlotMax.ford_fulkerson(graphe)
    t1 = time.perf_counter()
    duree = t1 - t0
    print(Fore.CYAN + f"[Ford-Fulkerson] Durée : {duree:.5f} s")
    return duree


def time_execution_push_relabel(graphe):
    t0 = time.perf_counter()
    FlotMax.push_relabel(graphe)
    t1 = time.perf_counter()
    duree = t1 - t0
    print(Fore.GREEN + f"[Pousser-Réétiqueter] Durée : {duree:.5f} s")
    return duree


def time_execution_flotmin(graphe):
    reseau = Flotmin.ReseauFlot(
        capacites=graphe.c.tolist(),
        couts=graphe.cout.tolist(),
        noms=graphe.noms_sommets(),
        val_flot=graphe.valeur_flot
    )
    t0 = time.perf_counter()
    reseau.resoudre()
    t1 = time.perf_counter()
    duree = t1 - t0
    print(Fore.MAGENTA + f"[Flot à coût minimal] Durée : {duree:.5f} s")
    return duree


def generer_et_tracer_nuage_de_points(n, num_tests=50):
    """
    Pour un graphe de taille n, mesure num_tests exécutions
    de chaque algorithme et affiche un nuage de points coloré.
    """
    print(Style.BRIGHT + f"\n--- Tests performance pour n = {n} avec {num_tests} répétitions ---")
    graphe_base = generate_random_graphe(n)
    temps_ff, temps_pr, temps_cm = [], [], []

    for i in range(1, num_tests + 1):
        print(Style.DIM + f"Test {i}/{num_tests}")
        temps_ff.append(time_execution_ford_fulkerson(graphe_base))
        temps_pr.append(time_execution_push_relabel(graphe_base))
        temps_cm.append(time_execution_flotmin(graphe_base))

    # Tracé
    plt.figure(figsize=(8, 5))
    x = [n] * num_tests
    plt.scatter(x, temps_ff, label='Ford-Fulkerson', alpha=0.7)
    plt.scatter(x, temps_pr, label='Pousser-Réétiqueter', alpha=0.7)
    plt.scatter(x, temps_cm, label='Flot à coût minimal', alpha=0.7)
    plt.xlabel('Taille du graphe (n)')
    plt.ylabel("Temps d'exécution (s)")
    plt.title(f"Performance des algorithmes pour n = {n}")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == '__main__':
    tailles = [10, 20, 50, 100]
    for taille in tailles:
        generer_et_tracer_nuage_de_points(taille)
