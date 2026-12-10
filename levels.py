import pyxel

nb_niveaux = 3

niveau_actuel = 1
grille = []       
joueur = [0, 0]   
caisses = []      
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
    if niveau_actuel < nb_niveaux:
        charger_niveau(niveau_actuel + 1)
    else:
        jeu_termine = True


def update_niveau():
    if pyxel.btnp(pyxel.KEY_R):
        reset_niveau()
    elif not jeu_termine and niveau_reussi():
        niveau_suivant()
