def load_quests(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()

    except FileNotFoundError:
        return []

    tableau = []

    for ligne in content.splitlines():
        if ligne != '':
            tableau.append(ligne)
        
    return tableau



def save_quests(quests, path):
    with open(path, 'w', encoding="utf-8") as file:
        for quest in quests:
            file.writelines(quest + "\n")
    
quests1 = load_quests("quests.txt")
quests1.append("Open the chest")

save_quests(quests1, "quests.txt")