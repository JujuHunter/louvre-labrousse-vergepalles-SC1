import random

from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier

def trouver_personne(code):
        for personnage in VISITEURS:
            if code == personnage[0]:

                return "visiteur", personnage[1], personnage[2]


        for personnage in EMPLOYES:
            if code == personnage[0]:
                return "employe", personnage[1], personnage[2]

        return None, None, None

def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)
    if categorie != None:

        temoignages = charger_fichier("temoignages")
        for element in temoignages:
            if code == element["code"]:
                innocent = element["innocent"]
                coupable = element["coupable"]
                if code == verite["coupable_principal"] or code == verite["complice"]:
                    phrase = random.choice(coupable)
                    implique = True
                else:
                    phrase = random.choice(innocent)
                    implique = False
                break
        nerveux = implique

        etat = random.randint(1, 10)
        if etat in (1, 2, 3):
            nerveux = not nerveux

        print(f"Vous interrogez {nom}.")
        print(f"{nom} déclare : {phrase}")
        if nerveux:
            print(f"Micro-attitude: le témoin semble nerveux")
        else:
            print(f"Micro-attitude: le témoin semble calme")
        interroges = contexte["interroges"]
        if code not in interroges:
            interroges.append(code)
            detective["score"] += 5

        suspects = detective["suspects_identifies"]
        if code not in suspects and categorie == "visiteur":
            suspects.append(code)









