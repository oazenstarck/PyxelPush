def pair_impair(nombre):
    if type(nombre) == int:
        if nombre > 0:
            if nombre % 2 == 0:
                print('Nombre pair')
            else:
                print('Nombre impair')
        else:
            print('Erreur : nombre négatif')
    else:
        print('Erreur : nombre non entier')

pair_impair(8)
pair_impair(9)
pair_impair(-8)
pair_impair(8.5)