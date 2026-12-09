def supp_doublons(L):
    nv_liste = []
    for nombre in L:
        if nombre not in nv_liste:
            nv_liste.append(nombre)
    print(nv_liste)

supp_doublons([10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40])