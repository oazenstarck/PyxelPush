def fruits_saison(type, saison):
    if type == 'fruits':
        if saison == 'hiver':
            print('orange, mandarine et kiwi')
        elif saison == 'été':
            print('Poire, fraise et cassis')
        else:
            print('Saison invalide')
    elif type == 'légume':
        if saison == 'hiver':
            print('carotte, topinambour, endive')
        elif saison == 'été':
            print('artichaut, aubergine, navet')
        else:
            print('Saison invalide')
    else:
        print('Type invalide')

fruits_saison('fruits', 'hiver')
fruits_saison('fruits', 'été')
fruits_saison('légume', 'hiver')
fruits_saison('légume', 'été')
fruits_saison('légume', 'dadad')
fruits_saison('dadada', 'été')