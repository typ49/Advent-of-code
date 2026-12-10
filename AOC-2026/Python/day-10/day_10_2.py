import heapq
from collections import deque


def charger_regions(lignes):
    """Découpe une liste de lignes en régions séparées par des lignes vides."""
    regions = []
    courante = []

    for ligne in lignes:
        nettoyee = ligne.rstrip("\r\n")
        if nettoyee.strip() == "":
            if courante:
                regions.append(courante)
                courante = []
        else:
            courante.append(nettoyee)

    if courante:
        regions.append(courante)

    return regions


def trouver_positions(grille, symbole):
    """Retourne les coordonnées (ligne, colonne) d'un symbole."""
    return tuple(
        (r, c)
        for r, ligne in enumerate(grille)
        for c, ch in enumerate(ligne)
        if ch == symbole
    )


def distances_vers_abris_plus_proches(grille, abris):
    """
    BFS multi-sources depuis tous les abris 'S' (en ignorant '#').
    Retourne un dictionnaire {(r, c): distance_min_vers_un_S}.
    """
    hauteur = len(grille)
    largeur = len(grille[0])
    dist = {}
    file = deque()

    for pos in abris:
        dist[pos] = 0
        file.append(pos)

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while file:
        r, c = file.popleft()
        d = dist[(r, c)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            pos = (nr, nc)
            if 0 <= nr < hauteur and 0 <= nc < largeur:
                if grille[nr][nc] != "#" and pos not in dist:
                    dist[pos] = d + 1
                    file.append(pos)

    return dist


def appliquer_broadcast(grille, positions, dr, dc):
    """
    Applique une instruction (dr, dc) à tous les robots simultanément.
    Un robot avance si la case cible est dans la grille, non '#' et non occupée.
    """
    hauteur = len(grille)
    largeur = len(grille[0])
    occupees_initiales = set(positions)
    cibles_prises = set()
    nouvelles = []

    for r, c in positions:
        nr, nc = r + dr, c + dc
        cible = (nr, nc)
        if (
            0 <= nr < hauteur
            and 0 <= nc < largeur
            and grille[nr][nc] != "#"
            and cible not in occupees_initiales
            and cible not in cibles_prises
        ):
            nouvelles.append(cible)
            cibles_prises.add(cible)
        else:
            nouvelles.append((r, c))

    return tuple(nouvelles)


def min_instructions_broadcast_astar(grille):
    """
    Calcule le nombre minimal d'instructions en mode broadcast via A*
    pour que tous les robots ('@') soient simultanément sur des abris ('S').
    """
    depart = trouver_positions(grille, "@")
    abris = set(trouver_positions(grille, "S"))
    nb_robots = len(depart)

    if nb_robots == 0:
        return 0
    if len(abris) < nb_robots:
        return None

    dist_abri = distances_vers_abris_plus_proches(grille, abris)

    # Si un robot de départ ne peut atteindre aucun abri même sans collision
    for pos in depart:
        if pos not in dist_abri:
            return None

    def heuristique(positions):
        return max(dist_abri[p] for p in positions)

    def tous_sur_abri(positions):
        return len(set(positions)) == nb_robots and all(p in abris for p in positions)

    if tous_sur_abri(depart):
        return 0

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    meilleur_g = {depart: 0}
    tas = [(heuristique(depart), 0, depart)]

    while tas:
        _, g, etat = heapq.heappop(tas)

        if g > meilleur_g.get(etat, float("inf")):
            continue

        if tous_sur_abri(etat):
            return g

        ng = g + 1
        for dr, dc in directions:
            suivant = appliquer_broadcast(grille, etat, dr, dc)
            if suivant == etat:
                continue

            h = heuristique(suivant)
            if h == 0 and not tous_sur_abri(suivant):
                # Deux robots sur le même abri : il faudra au moins 2 mouvements
                # pour qu'un se décale et revienne
                h = 2

            if ng < meilleur_g.get(suivant, float("inf")):
                meilleur_g[suivant] = ng
                heapq.heappush(tas, (ng + h, ng, suivant))

    return None


def resoudre_lignes(lignes):
    """Retourne le minimum d'instructions en mode broadcast pour chaque région."""
    resultats = []
    for index, grille in enumerate(charger_regions(lignes), start=1):
        cout = min_instructions_broadcast_astar(grille)
        resultats.append((index, cout))
    return resultats


if __name__ == "__main__":
    filepath = "AOC-2026/Python/day-10/input.txt"
    with open(filepath, "r", encoding="utf-8") as file:
        data = file.readlines()

    min_par_region = []
    for index, cout in resoudre_lignes(data):
        if cout is None:
            print(f"Région {index} : aucune solution valide.")
        else:
            print(f"Région {index} : {cout} instructions minimum.")
            min_par_region.append(cout)

    produit = 1
    for val in min_par_region:
        produit *= val

    print(f"Produit final : {produit}")