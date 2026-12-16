from personnages import VISITEURS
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
            if elt != verite["coupable_principal"] and elt != verite["innocente"]:
                innocente.append(elt)

    if role == "faux_vol":
        for elt in VISITEURS:
            innocente.append(elt)

    return implique, innocente

def cartes_trouvees(detective, verite):
    cartes_trv = []
    cartes_indices = charger_fichier("indices")
    for elt in detective["indices_trouves"] :
        carte = cartes_indices[elt]
        implique, innocente = _cibles(cartes_indices[elt]["role"], verite)
        carte["implique"] = implique
        carte["innocente"] = innocente
        cartes_trv.append(carte)

    return cartes_trv

def analyser(detective, verite):
    scores = verite["scores_de_base"]
    for elt in cartes_trouvees(detective, verite):
        for personne_impliquee in elt["implique"]:
            scores[personne_impliquee] = scores[personne_impliquee]+15
        for personne_innocentee in elt["innocente"]:
            scores[personne_innocentee] = scores[personne_innocentee]-20

    hypotheses = []
    for personne in VISITEURS:
        if scores[personne["code"]] >= 70:
            hypotheses.append(personne["nom"] + " est très suspect il faut concentrer les recherches sur lui.")

        if (scores[personne["code"]] >= 45) and (scores[personne["code"]] < 70):
            hypotheses.append(personne["nom"] + " est  suspect il faut l'interroger en priorité.")

        if scores[personne["code"]] <= 10:
            hypotheses.append(personne["nom"] + " est quasiment innocenté, ce n'est sûrement pas lui.")

    detective["hypotheses"] = hypotheses
    return scores

def afficher_cartes(detective, verite):
    for elt in cartes_trouvees(detective, verite):
        print(elt)

def afficher_scores(scores):
    for i in range(len(scores)):
        max = 0
        i = ""
        for elt in VISITEURS:
            if scores[elt[0]] > max:
                max = scores[elt[0]]
                i = elt[0]


        scores[elt[0]] = 0



