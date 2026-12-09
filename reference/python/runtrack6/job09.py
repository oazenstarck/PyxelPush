L = [8, 24, 27, 48, 2, 16, 9, 102, 7, 84, 91]

max = 0
min = L[0]
for nombre in L :
    if nombre > max:
        max = nombre
    elif min > nombre:
        min = nombre
        
print('la valeur max est :', max)
print('la valeur min est :', min)