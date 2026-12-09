def deplacer_joueur(etat, dx, dy):
   #position du joueur
    x, y = etat["joueur"]

    #direction du joueur
    nx = x + dx
    ny = y + dy

    #verif murs
    if (nx, ny) in etat["murs"]:
        return  #bloqué

  #verif caisses
    if (nx, ny) in etat["caisses"]:
        #case derrierre la caisse
        cx = nx + dx
        cy = ny + dy

        #pas pousser apres les murs ou caisses
        if (cx, cy) in etat["murs"] or (cx, cy) in etat["caisses"]:
            return  #bloque

        # deplacer la caisse
        etat["caisses"].remove((nx, ny))
        etat["caisses"].append((cx, cy))

    #deplacement valide
    etat["joueur"] = (nx, ny)
    etat["coups"] = etat["coups"] + 1


def verifier_victoire(etat):
    """
    Vérifie si toutes les cibles ont une caisse dessus.
    Renvoie True si le niveau est gagné, sinon False.
    """
    for cible in etat["cibles"]:
        if cible not in etat["caisses"]:
            return False  # Il reste au moins une cible vide

    return True  # Toutes les cibles sont couvertes !