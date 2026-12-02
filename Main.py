# -*- coding: utf-8 -*-

import os
import time
from Graphe import Graph
from FlotMax import ford_fulkerson, push_relabel
from FlotMin import ReseauFlot

# Pour les couleurs ANSI
try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
except ImportError:
    # Si colorama n'est pas installé, définir des alias neutres
    class Aliases:
        RESET = ''
    Fore = Back = Style = Aliases()


def afficher_entete():
    """
    Affiche le titre du projet et les auteurs en couleur.
    """
    print(Fore.CYAN + Style.BRIGHT + "\nPar Ruben, Aymane, Samy, Robin et Nail")
    print(Fore.GREEN + "#" * 60)
    print(Fore.GREEN + Style.BRIGHT + "#   Projet Recherche Opérationnelle : Algorithmes de Flot   #")
    print(Fore.GREEN + "#" * 60)


def afficher_menu():
    """Affiche le menu principal avec couleurs."""
    print(Fore.YELLOW + "\nMenu :")
    print(Fore.YELLOW + "  1 - Ford-Fulkerson")
    print(Fore.YELLOW + "  2 - Pousser-Réétiqueter")
    print(Fore.YELLOW + "  3 - Flot à coût minimal")
    print(Fore.YELLOW + "  4 - Quitter")


def lire_choix_utilisateur():
    """Retourne la saisie de l'utilisateur pour le menu."""
    return input(Fore.BLUE + "Votre choix [1-4] : ").strip()


def lire_numero_fichier(minimum, maximum):
    """
    Demande un numéro de fichier (entre minimum et maximum) en couleur.
    """
    saisie = input(Fore.BLUE + f"Numéro de fichier ({minimum}-{maximum}) : ").strip()
    numero = int(saisie)
    if numero < minimum or numero > maximum:
        raise ValueError(f"Le numéro doit être entre {minimum} et {maximum}.")
    return numero


def executer_algorithme(alg, graphe):
    """Applique l'algorithme et affiche le résultat en couleur."""
    print(Fore.MAGENTA + "Début de l'algorithme...")
    t0 = time.perf_counter()
    alg(graphe)
    t1 = time.perf_counter()
    graphe.Finalflot()
    print(Fore.MAGENTA + f"Temps d'exécution : {t1 - t0:.5f} s")


def main():
    afficher_entete()
    while True:
        afficher_menu()
        choix = lire_choix_utilisateur()

        if choix == '4':
            print(Fore.CYAN + "Au revoir !")
            break

        if choix not in {'1', '2', '3'}:
            print(Fore.RED + "Choix invalide, veuillez réessayer.")
            continue

        borne_min, borne_max = (1, 5) if choix in {'1', '2'} else (6, 10)

        try:
            idx = lire_numero_fichier(borne_min, borne_max)
        except ValueError as e:
            print(Fore.RED + f"Erreur : {e}")
            continue

        chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphs", f"graphe{idx}.txt")
        try:
            graphe = Graph(chemin)
            graphe.print_matrices()
        except FileNotFoundError:
            print(Fore.RED + f"Erreur : fichier '{chemin}' introuvable.")
            continue
        except Exception as e:
            print(Fore.RED + f"Erreur lecture fichier : {e}")
            continue

        if choix == '1':
            executer_algorithme(ford_fulkerson, graphe)
        elif choix == '2':
            executer_algorithme(push_relabel, graphe)
        else:
            try:
                cible = int(input(Fore.BLUE + "Valeur cible du flot : ").strip())
            except ValueError:
                print(Fore.RED + "Erreur : veuillez entrer un entier pour la valeur du flot.")
                continue

            try:
                réseau_min = ReseauFlot(
                    capacites=graphe.c.tolist(),
                    couts=graphe.cout.tolist(),
                    noms=graphe.noms_sommets(),
                    val_flot=cible
                )
                print(Fore.MAGENTA + "Lancement du calcul de flot à coût minimal...")
                t0 = time.perf_counter()
                réseau_min.resoudre()
                t1 = time.perf_counter()
                print(Fore.MAGENTA + f"Temps d'exécution : {t1 - t0:.5f} s")
            except AttributeError as e:
                print(Fore.RED + f"Erreur : données manquantes pour flot à coût minimal ({e}).")


if __name__ == '__main__':
    main()
