import os
import time
from utils import charger_fichier
from utils import ecrire_json

def verifier():
    chemin = "data/sauvegarde.json"
    if os.path.exists(chemin):
        f = open(chemin, "r", encoding="utf-8")
        contenu = f.read()
        f.close()
        if contenu.strip() == "" or contenu.strip() == "null":
            return False
        f = charger_fichier("sauvegarde")
        if "detective" not in f or "contexte" not in f or "verite" not in f:
            return False
        if f["detective"] != None:
            if f["contexte"] != None:
                if f["verite"] != None:
                    return True
    return False



def charger():
    chemin = "data/sauvegarde.json"
    f = charger_fichier("sauvegarde")
    return (f["detective"],f["contexte"],f["verite"])

def sauvegarder(detective,contexte,verite):
    d = {}
    d["detective"] = detective
    d["contexte"] = contexte
    d["verite"] = verite
    date_heure = time.strftime("%d/%m/%Y %H:%M:%S")
    d["sauvegarde_le"] = date_heure
    ecrire_json(d, "sauvegarde")

def effacer():
    d = {}
    d["detective"] = None
    d["contexte"] = None
    d["verite"] = None
    d["sauvegarde_le"] = None
    ecrire_json(d, "sauvegarde")
