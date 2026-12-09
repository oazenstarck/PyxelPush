import pyxel

# Symboles utilisés dans les fichiers du dossier levels/ :
#   #  mur
#   -  sol
#   .  cible
#   @  joueur
#   $  caisse
#   *  caisse posée sur une cible
#   +  joueur debout sur une cible
#
# Utilisation dans main.py :
#   import levels
#   levels.charger_niveau(1)
#   puis lire levels.grille, levels.joueur et levels.caisses
#   (ne pas faire "from levels import joueur", sinon le reset ne marche pas)

NB_NIVEAUX = 3

niveau_actuel = 1
grille = []       # liste de lignes, chaque case vaut '#', '-' ou '.'
joueur = [0, 0]   # position [x, y] du joueur
caisses = []      # liste des positions [x, y] des caisses
jeu_termine = False


def lire_niveau(numero):
    fichier = open('levels/niveau' + str(numero) + '.txt', 'r')
    lignes = fichier.readlines()
    fichier.close()

    nv_grille = []
    nv_joueur = [0, 0]
    nv_caisses = []

    y = 0
    for ligne in lignes:
        ligne = ligne.rstrip('\n')
        if ligne != '':
            nv_ligne = []
            x = 0
            for case in ligne:
                if case == '#':
                    nv_ligne.append('#')
                elif case == '.':
                    nv_ligne.append('.')
                elif case == '@':
                    nv_joueur = [x, y]
                    nv_ligne.append('-')
                elif case == '+':
                    nv_joueur = [x, y]
                    nv_ligne.append('.')
                elif case == '$':
                    nv_caisses.append([x, y])
                    nv_ligne.append('-')
                elif case == '*':
                    nv_caisses.append([x, y])
                    nv_ligne.append('.')
                else:
                    nv_ligne.append('-')
                x += 1
            nv_grille.append(nv_ligne)
            y += 1

    return nv_grille, nv_joueur, nv_caisses


def charger_niveau(numero):
    global niveau_actuel, grille, joueur, caisses, jeu_termine
    niveau_actuel = numero
    grille, joueur, caisses = lire_niveau(numero)
    jeu_termine = False


def reset_niveau():
    charger_niveau(niveau_actuel)


def niveau_reussi():
    for caisse in caisses:
        x = caisse[0]
        y = caisse[1]
        if grille[y][x] != '.':
            return False
    return True


def niveau_suivant():
    global jeu_termine
    if niveau_actuel < NB_NIVEAUX:
        charger_niveau(niveau_actuel + 1)
    else:
        jeu_termine = True


def update_niveau():
    if pyxel.btnp(pyxel.KEY_R):
        reset_niveau()
    elif not jeu_termine and niveau_reussi():
        niveau_suivant()
