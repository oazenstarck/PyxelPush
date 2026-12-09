def m_parcourus(nb_marches, hauteur_marches):
    distance = ((((nb_marches * hauteur_marches) * 2) * 5) * 7)
    print('Pour', nb_marches, 'marches de', hauteur_marches, 'cm, le gardien parcourt', distance/100, 'm par semaine.')

m_parcourus(60, 15)