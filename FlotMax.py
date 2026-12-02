from collections import deque

# Classe englobant les algorithmes de flot
class FlowProcessor:
    def __init__(self, graphe):
        self.graphe = graphe

    def bfs(self, parent):
        visite = [False] * self.graphe.n
        queue = deque([self.graphe.source])
        visite[self.graphe.source] = True
        parent[self.graphe.source] = -1
        while queue:
            u = queue.popleft()
            for v in range(self.graphe.n):
                if not visite[v] and self.graphe.reste[u][v] > 0:
                    queue.append(v)
                    visite[v] = True
                    parent[v] = u
                    if v == self.graphe.g:
                        return True
        return False

    def afficher_parcours_largeur(self, parent):
        niveaux = {}
        noms = self.graphe.noms_sommets()

        for v in range(self.graphe.n):
            if parent[v] != -1:
                niveau = 0
                u = v
                while parent[u] != -1:
                    niveau += 1
                    u = parent[u]
                niveaux.setdefault(niveau, []).append(v)

        print("Parcours en largeur :")
        print("s :")

        for niveau in sorted(niveaux.keys()):
            ligne = "".join(
                [noms[v] if v != 0 and v != self.graphe.n-1 else ('s' if v == 0 else 't')
                 for v in niveaux[niveau]]
            )
            parents = " , ".join(
                [f"Π({noms[v]}) = {noms[parent[v]]}" if v != 0 and v != self.graphe.n-1
                 else (f"Π({('s' if v == 0 else 't')}) = {'-' if parent[v] == -1 else noms[parent[v]]}")
                 for v in niveaux[niveau]]
            )
            print(f"{ligne} : {parents}")

        if self.graphe.n-1 in parent and parent[self.graphe.n-1] != -1:
            print(f"t : Π(t) = {noms[parent[self.graphe.n-1]]}")

    def ford_fulkerson(self):
        parent = [-1] * self.graphe.n
        flotmax = 0
        ite = 1
        print("\nDébut de l'algorithme Ford-Fulkerson")

        while self.bfs(parent):
            print(f"\n⋆ Itération {ite}:")
            self.afficher_parcours_largeur(parent)

            cheminflot = float("inf")
            s = self.graphe.g
            chemin = []
            while s != self.graphe.source:
                chemin.append(s)
                cheminflot = min(cheminflot, self.graphe.reste[parent[s]][s])
                s = parent[s]
            chemin.append(self.graphe.source)
            chemin.reverse()
            noms = self.graphe.noms_sommets()
            print("Chaîne améliorante trouvée:", " → ".join([noms[p] for p in chemin]), f"de flot {cheminflot}")

            v = self.graphe.g
            while v != self.graphe.source:
                u = parent[v]
                self.graphe.reste[u][v] -= cheminflot
                self.graphe.reste[v][u] += cheminflot
                v = parent[v]

            print("Matrice résiduelle après modification :")
            self.graphe.AfficherMatrice(self.graphe.reste)
            flotmax += cheminflot
            ite += 1

        print(f"\nFlot maximal trouvé: {flotmax}")
        return flotmax

    def push_relabel(self):
        print("\nDébut de l'algorithme Pousser-Réétiqueter")
        n = self.graphe.n
        s = self.graphe.source
        t = self.graphe.g

        self.graphe.reste = self.graphe.c - self.graphe.flot
        h = [0] * n
        e = [0] * n
        h[s] = n

        for v in range(n):
            if self.graphe.c[s][v] > 0:
                flow = self.graphe.c[s][v]
                self.graphe.flot[s][v] = flow
                self.graphe.flot[v][s] = -flow
                self.graphe.reste[s][v] -= flow
                self.graphe.reste[v][s] += flow
                e[v] = flow
                e[s] -= flow

        active = [i for i in range(n) if i not in (s, t) and e[i] > 0]

        while active:
            u = active[0]
            pushed = False
            for v in range(n):
                if self.graphe.reste[u][v] > 0 and h[u] == h[v] + 1:
                    delta = min(e[u], self.graphe.reste[u][v])
                    self.graphe.flot[u][v] += delta
                    self.graphe.flot[v][u] -= delta
                    self.graphe.reste[u][v] -= delta
                    self.graphe.reste[v][u] += delta
                    e[u] -= delta
                    e[v] += delta
                    print(f"Poussée de {delta} de v{u+1} vers v{v+1}")
                    if v not in (s, t) and e[v] > 0 and v not in active:
                        active.append(v)
                    if e[u] == 0:
                        break
                    pushed = True
            if not pushed:
                min_h = min([h[v] for v in range(n) if self.graphe.reste[u][v] > 0], default=float('inf'))
                h[u] = min_h + 1
                print(f"Réétiquetage de v{u+1} à hauteur {h[u]}")
            if e[u] == 0:
                active.pop(0)

        self.graphe.Finalflot()
        flotmax = sum(self.graphe.flot[s][i] for i in range(n))
        print(f"\nFlot maximal trouvé: {flotmax}")
        return flotmax

# Fonctions wrappers pour préserver l'interface

def bfs(graphe, parent):
    return FlowProcessor(graphe).bfs(parent)

def afficher_parcours_largeur(graphe, parent):
    return FlowProcessor(graphe).afficher_parcours_largeur(parent)

def ford_fulkerson(graphe):
    return FlowProcessor(graphe).ford_fulkerson()

def push_relabel(graphe):
    return FlowProcessor(graphe).push_relabel()
