import random
from personnages import VISITEURS
from personnages import EMPLOYES
from personnages import CODES
from utils import ecrire_json
import time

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
    ecrire_json(verite,"verite_partie")
    return verite

def _afficher_etat(detective,verite):
    print("Bon retour parmi nous, {}".format(detective["nom"]))
    time.sleep(0.7)
    print("\n")
    print("--- État de l'enquête — Chapitre {} ---".format(detective["chapitre"]))
    time.sleep(1)
    print("\n")
    print("Score du détective : {}".format(detective["score"]))
    time.sleep(0.7)
    print("Suspects identifiés ({}/7) : {}".format(len(detective["suspects_identifies"]),detective["suspects_identifies"]))
    time.sleep(0.7)
    print("Indices trouvés ({}/7) :{}".format(len(detective["indices_trouves"]),detective["indices_trouves"]))
    time.sleep(0.7)

def repondre(question):
    reponse = ""
    if "bonjour" in question:
        reponse == "Bonjour !"
    if "bonsoir" in question:
        reponse == "Bonsoir !"
    if "ca va" in question:
        reponse == reponse + " ça va et toi ?"
    if "oui" in question:
        reponse == reponse + "oui!!!!"
    if "non" in question:
        reponse == reponse + "non!!!!"
    if "ou" in question:
        reponse = reponse + " hmmm... ça ou bien ça... je ne sais pas vraiment"
    if reponse == "":
        reponse = "Je ne sais pas vraiment... demande à Claude"


while 2==2:
    print(repondre(input("Pose une question a Gemini -->")))