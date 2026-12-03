import os
from utils import charger_fichier

def verifier():
    chemin = "data/sauvegarde.json"
    if os.path.exists(chemin):
        f = charger_fichier(chemin)
        if f["detective"] != None:
            if f["contexte"] != None:
                if f["verite"] != None:
                    return True
        return False

    else:
        return False

def charger():
    chemin = "data/sauvegarde.json"
    f = charger_fichier(chemin)
    return (f["detective"],f["contexte"],f["verite"])
