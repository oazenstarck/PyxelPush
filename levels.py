import os

nb_niveaux = 3


def lire_niveau(numero):
    chemin = os.path.join(os.path.dirname(__file__), 'levels',
                          'niveau' + str(numero) + '.txt')
    fichier = open(chemin, 'r')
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
