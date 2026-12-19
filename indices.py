from personnages import VISITEURS
from personnages import CODES
from utils import trier
from utils import charger_fichier

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        indices = ["I01", "I07", "I09", "I10"]
    else:
        indices = ["I01", "I02", "I03", "I04", "I05", "I06","I07"]
        if type_affaire == "mise_en_scene":
            indices.append("I08")
    return indices

def _cibles(role, verite):
    implique = []
    innocente = []
    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if verite["type_affaire"] == "voleur_complice":
            implique.append(verite["complice"])
        else:
            if verite["type_affaire"] != "faux_vol":
                implique.append(verite["coupable_principal"])

    if role == "empreinte_gants" or role == "chronologie_trou" :
        if verite["type_affaire"] != "faux_vol":
            implique.append(verite["coupable_principal"])

    if role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            implique.append(verite["innocente"])
        else:
            if verite["type_affaire"] != "faux_vol":
                implique.append(verite["coupable_principal"])

    if role == "mise_en_scene":
        if verite["type_affaire"] == "mise_en_scene":
            implique.append(verite["innocente"])

    if role == "alibi_solide":
        for elt in VISITEURS:
            if elt[0] != verite["coupable_principal"] and elt[0] != verite["innocente"]:
                innocente.append(elt[0])

    if role == "faux_vol":
        for elt in VISITEURS:
            innocente.append(elt[0])

    return implique, innocente

def cartes_trouvees(detective, verite):
    cartes_trv = []
    cartes_indices = charger_fichier("indices")
    for elt in detective["indices_trouves"] :
        for carte in cartes_indices:
            if carte["id"] == elt:
                implique, innocente = _cibles(carte["role"], verite)
                carte["implique"] = implique
                carte["innocente"] = innocente
                cartes_trv.append(carte)

    return cartes_trv

def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]

    for elt in cartes_trouvees(detective, verite):
        for personne_impliquee in elt["implique"]:
            scores[personne_impliquee] = scores[personne_impliquee]+15
        for personne_innocentee in elt["innocente"]:
            scores[personne_innocentee] = scores[personne_innocentee]-20

    for score in scores:
        if scores[score] > 100:
            scores[score] = 100
        if scores[score] < 0:
            scores[score] = 0

    hypotheses = []
    for personne in scores:
        if scores[personne] >= 70:
            hypotheses.append(CODES[personne] + " est très suspect il faut concentrer les recherches sur lui.")

        if (scores[personne] >= 45) and (scores[personne] < 70):
            hypotheses.append(CODES[personne] + " est  suspect il faut l'interroger en priorité.")

        if scores[personne] <= 10:
            hypotheses.append(CODES[personne] + " est quasiment innocenté, ce n'est sûrement pas lui.")

    detective["hypotheses"] = hypotheses
    return scores

def afficher_cartes(detective, verite):
    for elt in cartes_trouvees(detective, verite):
        print(elt["titre"])
        print(elt["texte"])
        print()
def afficher_scores(scores):
    triee = trier(scores)
    print("--- Scores de suspicion ---")

    for elt in triee:
        print(CODES[elt[0]], elt[1])



