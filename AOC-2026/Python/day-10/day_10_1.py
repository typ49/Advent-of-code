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
    return [
        (r, c)
        for r, ligne in enumerate(grille)
        for c, ch in enumerate(ligne)
        if ch == symbole
    ]


def bfs_distances(grille, depart):
    """Calcule la distance minimale depuis `depart` vers toutes les cases accessibles."""
    hauteur = len(grille)
    dist = {depart: 0}
    file = deque([depart])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while file:
        r, c = file.popleft()
        d = dist[(r, c)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < hauteur and 0 <= nc < len(grille[nr]):
                pos = (nr, nc)
                if grille[nr][nc] != "#" and pos not in dist:
                    dist[pos] = d + 1
                    file.append(pos)

    return dist


def affectation_minimale(matrice_couts):
    """
    Affecte chaque ligne (robot i) à une colonne distincte (abri j)
    pour minimiser la somme des coûts.
    `matrice_couts` a dimension R x A avec R <= A.
    """
    nb_robots = len(matrice_couts)
    if nb_robots == 0:
        return 0
    nb_abris = len(matrice_couts[0])
    if nb_abris < nb_robots:
        return None

    INF = 10**15
    # dp[masque] = coût minimal pour affecter les `k` premiers robots
    # aux abris représentés par les bits à 1 de `masque`
    dp = {0: 0}

    for i in range(nb_robots):
        suivant = {}
        for masque, cout_actuel in dp.items():
            for j in range(nb_abris):
                bit = 1 << j
                if not (masque & bit):
                    cout_ij = matrice_couts[i][j]
                    if cout_ij >= INF:
                        continue
                    nouveau_masque = masque | bit
                    nouveau_cout = cout_actuel + cout_ij
                    if nouveau_cout < suivant.get(nouveau_masque, INF):
                        suivant[nouveau_masque] = nouveau_cout
        if not suivant:
            return None
        dp = suivant

    return min(dp.values())


def min_instructions_region(grille):
    """Calcule le coût minimal d'affectation des robots ('@') aux abris ('S')."""
    robots = trouver_positions(grille, "@")
    abris = trouver_positions(grille, "S")

    if not robots:
        return 0
    if len(abris) < len(robots):
        return None

    INF = 10**15
    matrice_couts = []

    for r_pos in robots:
        cartes = bfs_distances(grille, r_pos)
        ligne = [cartes.get(s_pos, INF) for s_pos in abris]
        matrice_couts.append(ligne)

    resultat = affectation_minimale(matrice_couts)
    return None if resultat is None or resultat >= INF else resultat


def resoudre_lignes(lignes):
    """Retourne le coût minimal calculé pour chaque région."""
    resultats = []
    for index, grille in enumerate(charger_regions(lignes), start=1):
        cout = min_instructions_region(grille)
        resultats.append((index, cout))
    return resultats


if __name__ == "__main__":
    filepath = "AOC-2026/Python/day-10/input.txt"
    with open(filepath, "r", encoding="utf-8") as file:
        data = file.readlines()

    min_par_region = []
    for index, cout in resoudre_lignes(data):
        if cout is None:
            print(f"Région {index} : aucune affectation valide.")
        else:
            print(f"Région {index} : {cout} instructions.")
            min_par_region.append(cout)

    produit = 1
    for val in min_par_region:
        produit *= val

    print(f"Produit final : {produit}")