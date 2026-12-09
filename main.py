import pyxel

nb_grille = 19
colonne = 10
ligne = 9

pyxel.init(colonne * nb_grille, ligne * nb_grille)

x = 0
y = 0

def update():
    global x, y

    if pyxel.btnp(pyxel.KEY_RIGHT) and x < colonne - 1:
        x += 1

    if pyxel.btnp(pyxel.KEY_LEFT) and x > 0:
        x -= 1

    if pyxel.btnp(pyxel.KEY_UP) and y > 0:
        y -= 1

    if pyxel.btnp(pyxel.KEY_DOWN) and y < ligne - 1:
        y += 1

def draw():
    pyxel.cls(0)

    for i in range(colonne):
        for j in range(ligne):
            pyxel.rectb(i * nb_grille, j * nb_grille, nb_grille, nb_grille, 5)

    px = x * nb_grille + 8
    py = y * nb_grille + 8

    pyxel.circ(px, py, 2, 2)


pyxel.run(update, draw)