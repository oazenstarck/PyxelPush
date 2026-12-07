import pyxel

NB_GRILLE = 19
COLONNE = 10
LIGNE = 9

pyxel.init(COLONNE * NB_GRILLE, LIGNE * NB_GRILLE)

x = 0
y = 0

def update():
    global x, y

    if pyxel.btnp(pyxel.KEY_RIGHT) and x < COLONNE - 1:
        x += 1

    if pyxel.btnp(pyxel.KEY_LEFT) and x > 0:
        x -= 1

    if pyxel.btnp(pyxel.KEY_UP) and y > 0:
        y -= 1

    if pyxel.btnp(pyxel.KEY_DOWN) and y < LIGNE - 1:
        y += 1

def draw():
    pyxel.cls(0)

    for i in range(COLONNE):
        for j in range(LIGNE):
            pyxel.rectb(i * NB_GRILLE, j * NB_GRILLE, NB_GRILLE, NB_GRILLE, 5)

    px = x * NB_GRILLE + 8
    py = y * NB_GRILLE + 8

    pyxel.circ(px, py, 2, 2)


pyxel.run(update, draw)