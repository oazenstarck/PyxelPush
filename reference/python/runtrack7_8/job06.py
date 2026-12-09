def notation(note):
    nv_liste = []
    for i in note:
        if (i + 1) % 5 == 0:
            nv_liste.append(i + 1)
        elif (i + 2) % 5 == 0:
            nv_liste.append(i + 2)
        else:
            nv_liste.append(i)
    print(nv_liste)
notation([83, 82])