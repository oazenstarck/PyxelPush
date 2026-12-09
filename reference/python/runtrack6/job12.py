def tri(L):
    nv_liste = []
    for j in range(len(L)):
        max, index = 0, 0
        for i in range(len(L)):
            if L[i] > max:
                max, index = L[i], i
        nv_liste.insert(0, L.pop(index))
    print(nv_liste)

liste = [94, 564, 123, 78, 2, 546, 65]
tri(liste)