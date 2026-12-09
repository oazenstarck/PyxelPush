def time_to_text(nombre):
    if type(nombre) == int:
        print(nombre//60, 'heures', 'et', nombre%60, 'minutes.')
    else:
        print('Erreur : nombre non entier')

time_to_text(120)
time_to_text(160)
time_to_text(8.5)