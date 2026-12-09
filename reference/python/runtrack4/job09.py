def moyenne(note1, note2, note3):
    moyenne_etudiant = (note1 + note2 + note3) / 3
    if moyenne_etudiant >= 15 and moyenne_etudiant <= 20:
        print('Très bon élève')
    elif moyenne_etudiant >= 11 and moyenne_etudiant <= 14:
        print('Bon élève')
    elif moyenne_etudiant >= 8 and moyenne_etudiant <= 10:
        print('Elève moyen')
    elif moyenne_etudiant >= 0 and moyenne_etudiant <= 7:
        print('Elève devant faire des efforts')
    else:
        print('Moyenne non valide')

moyenne(17, 16, 18)
moyenne(11, 12, 14)
moyenne(8, 9, 10)
moyenne(2, 4, 6)
moyenne(21, 22, 24)