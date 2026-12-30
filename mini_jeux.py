from idlelib.debugobj_r import remote_object_tree_item

from utils import charger_fichier
import random
def _charger_enigme(identifiant):
    f = charger_fichier("enigmes")
    for element in f:
        if element["id"] == identifiant:
            return element


    return{}

def _normaliser(texte):
    texte = texte.lower()
    texte = texte.strip()
    accents = "éèêëàâäîïôöùûüç"
    sans_accents = "eeeeaaaiioouuuc"
    for i in range(len(accents)):
        texte = texte.replace(accents[i], sans_accents[i])
    return texte

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print(enigme["question"])
    for i in range(3):

        guess = input(f"Tentative {i+1} ")
        if guess == enigme["reponse"]:
            detective["score"] += 10
            return(True)
        else:
            print(f"{-i+2} tentatives restantes.")
            if i !=2:
                print(enigme["indice"])
    detective["score"] -= 10
    return(False)

def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print("--- RECHERCHE DE MOTS-CLÉS ---")
    print("Contenu du registre :")
    print(enigme["texte"].replace(". ", ".\n"))
    print("Quel mot-clé revient le plus souvent ?")
    response = enigme["reponse"]
    response = _normaliser(response)
    for i in range(3):
        guess = input(f"Tentative {i+1} ")
        guess = _normaliser(guess)
        if guess == response:
            detective["score"] += 10
            return(True)
        else:
            print(f"{-i+2} tentatives restantes.")
            detective["score"] -= 2

    print(enigme["reponse"])
    return(False)

def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    for element in enigme["versions"]:
        if element["type"] == verite["type_affaire"]:
            print(element["question"])
            for cle in element["choix"]:
                print(f"{cle} : {element['choix'][cle]}")
            for i in range(3):

                guess = input(f"Tentative {i + 1} ").strip().upper()
                while guess not in element["choix"]:
                    guess = input(f"Tentative {i + 1} ").strip().upper()
                if guess == element["bonne_reponse"]:
                    detective["score"] += 10
                    return True
                else:
                    print(f"{-i + 2} tentatives restantes.")
                    detective["score"] -= 3
            bonne_reponse = element["bonne_reponse"]
            print(f"La bonne réponse était {bonne_reponse} : {element['choix'][bonne_reponse]}")


            return False

    return False
def horaires(detective):
    enigme = _charger_enigme("E04")
    evenements = enigme["evenements"]
    lettres = ["a", "b", "c", "d", "e", "f"]
    bon_ordre =[]
    indices = [0, 1, 2, 3, 4, 5]
    random.shuffle(indices)
    for i in range(len(indices)):
        for j in range(len(indices)):
            if indices[j] == i:
                bon_ordre.append(lettres[j])
    print("--- RECONSTRUCTION D'HORAIRES ---\n")
    for i in range(len(indices)):
        print(f"{lettres[i]}) {evenements[indices[i]]['evenement']}")
    reussite = False
    for i in range(3):

        guess = input("Ordre chronologique : ").lower().split()
        if guess == bon_ordre:
            detective["score"] += 10
            reussite = True
            break

        else:
            print(f"{-i+2} tentatives restantes.")
            detective["score"] -= 3
    for element in evenements:
        print(f"{element['heure']} — {element['evenement']}")
    return reussite



















