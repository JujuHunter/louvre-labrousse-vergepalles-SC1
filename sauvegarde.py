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