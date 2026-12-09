L = [1, 2, 3, 4, 5]

tampon  = L[0]
L[0] = L[-1]
L[-1] = tampon

print(L)