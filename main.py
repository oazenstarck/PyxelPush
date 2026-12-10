import pyxel
from levels import lire_niveau, nb_niveaux
from game import deplacer_joueur, verifier_victoire

nb_grille = 19
colonne = 10
ligne = 9
hauteur_menu = 19

pyxel.init(colonne * nb_grille, ligne * nb_grille + hauteur_menu)

niveau_actuel = 1
jeu_termine = False


def charger_etat(numero):
    global niveau_actuel, jeu_termine

    grille, joueur, caisses = lire_niveau(numero)
    murs = []
    cibles = []

    for y in range(len(grille)):
        for x in range(len(grille[y])):
            if grille[y][x] == '#':
                murs.append((x, y))
            elif grille[y][x] == '.':
                cibles.append((x, y))

    niveau_actuel = numero
    jeu_termine = False

    return {
        "joueur": (joueur[0], joueur[1]),
        "murs": murs,
        "caisses": [(caisse[0], caisse[1]) for caisse in caisses],
        "cibles": cibles,
        "coups": 0
    }


etat = charger_etat(niveau_actuel)


def update():
    global etat, niveau_actuel, jeu_termine

    if pyxel.btnp(pyxel.KEY_R):
        if jeu_termine:
            etat = charger_etat(1)
        else:
            etat = charger_etat(niveau_actuel)
        return

    if jeu_termine:
        return

    if pyxel.btnp(pyxel.KEY_RIGHT):
        deplacer_joueur(etat, 1, 0)

    if pyxel.btnp(pyxel.KEY_LEFT):
        deplacer_joueur(etat, -1, 0)

    if pyxel.btnp(pyxel.KEY_UP):
        deplacer_joueur(etat, 0, -1)

    if pyxel.btnp(pyxel.KEY_DOWN):
        deplacer_joueur(etat, 0, 1)

    if verifier_victoire(etat):
        if niveau_actuel < nb_niveaux:
            etat = charger_etat(niveau_actuel + 1)
        else:
            jeu_termine = True


def draw():
    pyxel.cls(0)

    for y in range(ligne):
        for x in range(colonne):
            px = x * nb_grille
            py = y * nb_grille

            if (x, y) in etat["murs"]:
                pyxel.rect(px, py, nb_grille, nb_grille, 5)
            else:
                pyxel.rectb(px, py, nb_grille, nb_grille, 5)

            if (x, y) in etat["cibles"]:
                pyxel.circ(px + 9, py + 9, 3, 10)

    for caisse in etat["caisses"]:
        px = caisse[0] * nb_grille + 4
        py = caisse[1] * nb_grille + 4
        pyxel.rect(px, py, 11, 11, 9)
        pyxel.rectb(px, py, 11, 11, 10)

    px = etat["joueur"][0] * nb_grille + 9
    py = etat["joueur"][1] * nb_grille + 9

    pyxel.circ(px, py, 6, 2)

    pyxel.rect(0, ligne * nb_grille, colonne * nb_grille, hauteur_menu, 0)
    pyxel.text(4, ligne * nb_grille + 3,
               "Niveau " + str(niveau_actuel) + "/" + str(nb_niveaux) +
               "  Coups : " + str(etat["coups"]), 7)
    pyxel.text(4, ligne * nb_grille + 11,
               "Fleches : bouger  R : recommencer", 6)

    if jeu_termine:
        pyxel.rect(51, 76, 88, 19, 0)
        pyxel.rectb(51, 76, 88, 19, 10)
        pyxel.text(68, 83, "Jeu termine !", 10)


pyxel.run(update, draw)
