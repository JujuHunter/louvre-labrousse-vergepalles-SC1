import os
import time
from utils import charger_fichier
from utils import ecrire_json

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

def sauvegarder(detective,contexte,verite):
    d = {}
    d["detective"] = detective
    d["contexte"] = contexte
    d["verite"] = verite
    date_heure = time.strftime("%d/%m/%Y %H:%M:%S")
    d["date"] = date_heure
    ecrire_json(d, "sauvegarde")

def effacer():
    d = {}
    d["detective"] = None
    d["contexte"] = None
    d["verite"] = None
    d["date"] = None
    ecrire_json(d, "sauvegarde")
