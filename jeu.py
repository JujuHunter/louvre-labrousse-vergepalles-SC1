import random
from personnages import VISITEURS
from personnages import EMPLOYES
from personnages import CODES
from utils import ecrire_json
from utils import noter_au_journal
from utils import charger_fichier
from sauvegarde import verifier
from sauvegarde import charger
from indices import choisir_indices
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

    prix = 0
    for objet in charger_fichier("objets_voles"):
        prix += objet["valeur_estimee"]

    verite["type_affaire"] = type_affaire
    verite["coupable_principal"] = coupable_principal
    verite["complice"] = complice
    verite["innocente"] = innocente
    verite["scores_de_base"] = scores_de_base
    verite["vol_au_depart"] = prix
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

    suspects = []
    for code in detective["suspects_identifies"]:
        suspects.append(CODES[code])

    print("Suspects identifiés ({}/7) : {}".format(len(detective["suspects_identifies"]),suspects))
    time.sleep(0.7)

    total_indices = len(choisir_indices(verite["type_affaire"]))
    print("Indices trouvés ({}/{}) :{}".format(len(detective["indices_trouves"]),total_indices,detective["indices_trouves"]))
    time.sleep(0.7)

def _chapitre1(detective,contexte,verite):
    print("==============================================================")
    print("CHAPITRE 1 - LA DÉCOUVERTE DU VOL")
    print("==============================================================")
    time.sleep(2)
    print("")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    time.sleep(2)
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    time.sleep(2)
    print("")
    print("« Détective Warne, il faut venir immédiatement ! Cette nuit, la Galerie ")
    time.sleep(2)
    print("d'Apollon a été dérobée. Quatre pièces majeures ont disparu »")
    time.sleep(3)
    print("")
    print("Liste des pièces disparues :")
    time.sleep(2)
    print("• O001 — Collier de la Reine — vitrine V12, Galerie d'Apollon — 8 500 000 €")
    time.sleep(1.5)
    print("• O002 — Diadème impérial — vitrine V14, Galerie d'Apollon — 6 200 000 €")
    time.sleep(1.5)
    print("• O003 — Broche des Bourbon — vitrine V16, Galerie d'Apollon — 3 100 000 €")
    time.sleep(1.5)
    print("• O004 — Bracelet de l'Impératrice — vitrine V18, Galerie d'Apollon — 2 800 000 €")
    time.sleep(2)
    print("")
    print("Valeur totale estimée : 20 600 000 €")
    time.sleep(2)
    print("")
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme")
    time.sleep(2)
    print("neutralisé, et un personnel sous le choc. L'enquête commence.")
    time.sleep(2)
    print("")
    print("Appuyez sur Entrée pour continuer...")
    noter_au_journal("Quatres vitrines ont été volées au Louvre, je dois démasquer le coupable...")
    detective["chapitre"] = 2

def debuter_enquete(detective):
    print("Recherche d'une sauvegarde...")
    time.sleep(1)
    if verifier():
        print("Une sauvegarde a été trouvée !")
        time.sleep(1)
        if input("Reprendre ? (y/n)") == "y" :
            detective, contexte, verite = charger()
            nom = detective["nom"]
        else:
            verite = _generer_partie()

    #Initialiser le "contexte de l’enquête" aucune idée de ce que ça veut dire
    #Waaa le sujet a aucun sens je peux littéralement rien faire psq c'est pas clair



