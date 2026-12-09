longueur1 = float(input('Entre une longueur 1 : '))
longueur2 = float(input('Entre une longueur 2 : '))
longueur3 = float(input('Entre une longueur 3 : '))

if (longueur1 + longueur2 > longueur3) and (longueur1 + longueur3 > longueur2) and (longueur2 + longueur3 > longueur1):
    longueurs = [longueur1, longueur2, longueur3]
    longueurs_tries = sorted(longueurs)
    if longueur1 == longueur2 == longueur3:
            print('Le triangle est équilatéral.')    
    elif longueur1 == longueur2 or longueur2 == longueur3 or longueur1 == longueur3:
        print('Le triangle est isocèle.')     
    elif (longueurs_tries[2] ** 2) == ((longueurs_tries[1]**2) + (longueurs_tries[0]**2)):
        print('Le triangle est rectangle.')
    else:
        print('Le triangle est quelconque.')
else:
    print('Le triangle est impossible a construire.')