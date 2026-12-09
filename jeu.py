import random
from personnages import VISITEURS
from personnages import EMPLOYES
from personnages import CODES

def entrer():
    input("Appuyez sur Entrée pour continuer...")

def _generer_partie():
    verite = {}
    types_affaires = ["voleur_unique","voleur_complice","mise_en_scene","faux_vol"]
    type_affaire = random.choice(types_affaires)
    coupable_principal = None
    complice = None
    innocente = None
    if type_affaire != "faux_vol":
        coupable_principal = VISITEURS[random.randint(0,len(VISITEURS)-1)][0]
    if type_affaire == "voleur_complice":
        complice =  EMPLOYES[random.randint(0,len(EMPLOYES)-1)][0]
    if type_affaire == "mise_en_scene":
        innocente =  VISITEURS[random.randint(0,len(VISITEURS)-1)][0]
        while innocente == coupable_principal:
            innocente = VISITEURS[random.randint(0, len(VISITEURS)-1)][0]
    scores_de_base = {}
    for code in CODES:
        scores_de_base[code] = random.randint(5,30)

    verite["type_affaire"] = type_affaire
    verite["coupable_principal"] = coupable_principal
    verite["complice"] = complice
    verite["innocente"] = innocente
    verite["scores_de_base"] = scores_de_base
    verite["vol_au_depart"] = 0
    return verite



