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
from mini_jeux import enigme_logique
from enquete import interroger
from mini_jeux import mots_cles
from sauvegarde import sauvegarder
from indices import afficher_cartes
from indices import analyser
from mini_jeux import incoherence
from indices import afficher_scores
from mini_jeux import horaires
from sauvegarde import effacer

from utils import remplacer_rapport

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

def _relever_indice(detective, code, verite):
    indices = choisir_indices(verite["type_affaire"])
    if code in indices:
        if code not in detective["indices_trouves"]:
            detective["indices_trouves"].append(code)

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
    print("« Détective {}, il faut venir immédiatement ! Cette nuit, la Galerie ".format(detective["nom"]))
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
    input("Appuyez sur Entrée pour continuer...")
    noter_au_journal("Quatre bijoux ont été volés au Louvre, je dois démasquer le coupable...")
    detective["chapitre"] = 2


def _chapitre2(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("==============================================================")
    print("")
    time.sleep(2)
    print("La scène est bouclée, rubalises déployées.")
    time.sleep(2)
    print("Vous examinez les vitrines :")
    time.sleep(1)
    print("Les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes.")
    time.sleep(2)
    print("Le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    time.sleep(2)
    _relever_indice(detective, "I01", verite)
    print("[+ Indice I01 ajouté à votre dossier]")
    print("")
    time.sleep(1)
    print("Seule une personne connaissant le code de maintenance a pu agir ainsi.")
    time.sleep(2)
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour")
    time.sleep(2)
    print("consulter les enregistrements de la nuit. »")
    time.sleep(2)

    print("")
    print("--- ÉNIGME LOGIQUE ---")
    print("")

    reussi = enigme_logique(detective)

    time.sleep(2)
    if reussi:
        print("La salle des caméras est ouverte.")
    else:
        print("Vous forcez la porte tant bien que mal...")
    time.sleep(2)
    print("Les images sont copiées ; leur analyse")
    time.sleep(2)
    print("demandera quelques heures (elle sera disponible au chapitre 4).")
    time.sleep(2)

    noter_au_journal("Chapitre 2 terminé : inspection de la scène et accès aux caméras.")
    time.sleep(2)
    print("")
    input("Appuyez sur Entrée pour continuer...")

    detective["chapitre"] = 3


def debuter_enquete(detective):
    reprise = False

    print("Recherche d'une sauvegarde...")
    time.sleep(1)
    if verifier():
        print("Une sauvegarde a été trouvée !")
        time.sleep(1)
        yes_no= input("Reprendre ? (y/n)").strip().lower()
        while yes_no not in ("y", "n"):
            yes_no = input("Reprendre ? (y/n)").strip().lower()

        if yes_no == "y" :
            detective, contexte, verite = charger()
            reprise = True
            _afficher_etat(detective, verite)

    if not reprise:
        verite = _generer_partie()
        contexte = {"interroges": []}

    while detective["chapitre"] <= 5:
        if detective["chapitre"] == 1:
            _chapitre1(detective, contexte, verite)
        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, verite)
        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, verite)
        elif detective["chapitre"] == 4:
            _chapitre4(detective, contexte, verite)
        elif detective["chapitre"] == 5:
            _chapitre5(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)


    _chapitre6(detective, contexte, verite)
    effacer()








def _chapitre3(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("==============================================================")
    print("Sept visiteurs étaient présents au musée durant la nuit :")
    print("")
    for personnage in VISITEURS:
        print(f"{personnage[0]} — {personnage[1]}  ({personnage[2]})")
    print("")
    print("Cinq employés étaient de service :")
    print("")

    for personnage in EMPLOYES:
        print(f"{personnage[0]} — {personnage[1]}  ({personnage[2]})")

    saisie = ""
    print("Saisir un code pour interroger une personne.")
    print("Saisir AIDE pour réafficher les codes.")
    print("Saisir SUITE pour poursuivre l'enquête.")
    while saisie != "SUITE":
        saisie = input("Saisie: ").upper().strip()
        if saisie == "AIDE" :
            for cle in CODES:
                print(f"{cle} : {CODES[cle]}")

        elif saisie in CODES:
            interroger(detective, saisie, verite, contexte)

        elif saisie != "SUITE" :
            print("Veuillez saisir un code valide ou entrez le mot suite")

    print("")
    print("Avant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.")
    time.sleep(2)
    print("")
    _relever_indice(detective, "I03", verite)
    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre est malheureusement inexploitable")
    _relever_indice(detective, "I05", verite)
    noter_au_journal("Chapitre 3 terminé — Interrogatoires effectués et registre de nuit examiné.")
    entrer()
    detective["chapitre"] = 4


def _chapitre4(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 4 — ANALYSE DES INDICES")
    print("==============================================================\n")
    print("Le laboratoire et le service vidéo rendent leurs conclusions :")

    _relever_indice(detective, "I02", verite)
    _relever_indice(detective, "I06", verite)
    _relever_indice(detective, "I08", verite)
    afficher_cartes(detective, verite)
    print("Un détail vous chiffonne dans le dossier. Examinez les incohérences.")
    incoherence(detective, verite)
    scores = analyser(detective, verite)
    afficher_scores(scores)
    noter_au_journal("Chapitre 4 terminé — Analyse des indices et calcul des scores de suspicion.")
    entrer()
    detective["chapitre"] = 5

def _chapitre5(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 5 — RECONSTITUTION CHRONOLOGIQUE")
    print("==============================================================\n")
    print("Les journaux techniques de la nuit sont enfin exploitables.")
    print("Reconstituez le déroulé des faits pour comprendre la mécanique du vol.\n")

    if horaires(detective):
        _relever_indice(detective, "I07", verite)
        _relever_indice(detective, "I09", verite)
    afficher_cartes(detective, verite)
    noter_au_journal("Chapitre 5 terminé — Les derniers éléments de l'enquête ont été examinés. L'heure est venue de présenter mes conclusions au procureur.")
    entrer()
    detective["chapitre"] = 6
def _chapitre6(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 6 — ACCUSATION FINALE")
    print("==============================================================\n")
    _relever_indice(detective, "I10", verite)
    scores = analyser(detective, verite)
    afficher_scores(scores)
    codes_visiteurs = []
    for element in VISITEURS:
        print(f"{element[0]} : {element[1]}")
        codes_visiteurs.append(element[0])
    print("Le procureur attend votre décision. Qui est le coupable ?")
    guess_coupable = input("Saisissez le code du visiteur (V01 à V07) ou 'aucun' :").upper().strip()
    while guess_coupable not in codes_visiteurs and guess_coupable != "AUCUN":
        print("Saisissez un code valide")
        guess_coupable = input("Saisissez le code du visiteur (V01 à V07) ou 'aucun' :").upper().strip()
    if guess_coupable == "AUCUN":
        guess_coupable = None
        guess_complice = None
    else:
        codes_employes = []
        for element in EMPLOYES:
            print(f"{element[0]} : {element[1]}")
            codes_employes.append(element[0])
        print("Pensez-vous que le coupable ait bénéficié de la complicité d'un employé ?")
        guess_complice = input("Saisissez son code (E01 à E05) ou 'aucun' :").upper().strip()
        while guess_complice not in codes_employes and guess_complice != "AUCUN":
            print("Saisissez un code valide")
            guess_complice = input("Saisissez son code (E01 à E05) ou 'aucun' :").upper().strip()
        if guess_complice == "AUCUN":
            guess_complice = None

    _conclure(detective, contexte, verite, guess_coupable, guess_complice)
def _conclure(detective, contexte, verite, code_accuse, code_complice):
    if verite["type_affaire"] == "faux_vol":
        faux_vol = True
        if code_accuse == None :
            denouement = "affaire_resolue"
        else:
            denouement = "erreur_judiciaire"
    else:
        faux_vol = False
        if code_accuse != None:
            if code_accuse == verite["coupable_principal"]:
                if code_complice == verite["complice"]:
                    denouement = "affaire_resolue"
                elif code_complice != verite["complice"] and verite["complice"] != None:
                    denouement = "coupable_trouve_complice_manquant"
                elif code_complice != verite["complice"] and verite["complice"] == None:
                    denouement = "erreur_judiciaire"
            else:
                denouement = "erreur_judiciaire"
        else:
            denouement = "affaire_non_resolue"

    print("==============================================================")
    print("VERDICT")
    print("==============================================================\n")


    if denouement == "affaire_resolue" and faux_vol == False:
        detective["score"] += 60
        print("Vos déductions étaient exactes, Détective. Les preuves sont irréfutables et les aveux ne tardent pas à tomber. Les Joyaux de la Couronne retrouveront bientôt leur place dans la Galerie d'Apollon. Le Louvre vous doit une fière chandelle.")
    elif denouement == "affaire_resolue" and faux_vol == True:
        detective["score"] += 60
        print("Votre intuition ne vous a pas trompé. Aucun bijou n'a quitté le musée cette nuit-là. Derrière cette mystérieuse disparition se cachait un vol fictif. Votre perspicacité aura évité une terrible erreur judiciaire.")


    elif denouement == "erreur_judiciaire":
        detective["score"] += 10
        print("Le procureur donne suite à votre accusation. Pourtant, quelques jours plus tard, de nouvelles preuves viennent bouleverser vos conclusions. Une personne innocente a été injustement accusée. Cette erreur laissera une trace indélébile dans votre carrière, Détective.")
    elif denouement == "coupable_trouve_complice_manquant":
        detective["score"] += 30
        print("Le coupable est sous les verrous, mais quelque chose vous échappe encore. Dans l'ombre, son véritable complice court toujours. Alors que vous refermez le dossier, une question demeure… Avez-vous réellement découvert toute la vérité ?")
    else:
        detective["score"] += 5
        print("Faute de preuves suffisantes, le parquet décide de classer l'affaire sans suite. Les mois passent et les vitrines de la Galerie d'Apollon restent désespérément vides. Quelque part, le véritable coupable savoure encore le succès de son audacieux larcin.")
    nom_coupable_principal = "Aucun"
    nom_complice = "Aucun"
    print(f"Type d'affaire : {verite['type_affaire']}")
    if verite["coupable_principal"] != None:
        nom_coupable_principal = CODES[verite["coupable_principal"]]
        print(f"Coupable réel: {nom_coupable_principal}")
    if verite["complice"] != None:
        nom_complice = CODES[verite["complice"]]
        print(f"Complice réel: {nom_complice}")

    print(f"Score final du détective : {detective['score']}")
    rapport = "================================================\n"
    rapport += "          RAPPORT FINAL D'ENQUÊTE\n"
    rapport += "================================================\n\n"

    rapport += f"Nom du détective : {detective['nom']}\n"
    rapport += f"Type d'affaire : {verite['type_affaire']}\n"
    rapport += f"Coupable réel : {nom_coupable_principal}\n"
    rapport += f"Complice réel : {nom_complice}\n\n"
    rapport += f"Code de l'accusé : {code_accuse}\n"
    rapport += f"Code du complice : {code_complice}\n"
    rapport += f"Dénouement : {denouement}\n"
    rapport += f"Score final du détective : {detective['score']}\n\n"
    remplacer_rapport(rapport)
    noter_au_journal(f"Fin de l'enquête — Dénouement : {denouement} — Score final : {detective['score']} points.")

    print("Rapport final enregistré dans data/rapport_final.txt")
    print("Journal de bord enregistré dans data/journal_enquete.txt\n")
    print("==============================================================")
    print("                     FIN DE L'ENQUÊTE")
    print("==============================================================\n")

    print(f"Merci d'avoir enquêté, Détective {detective['nom']}\n")
    print("« Au Louvre, chaque œuvre a son histoire.")
    print("Certaines cachent encore bien des secrets... »")