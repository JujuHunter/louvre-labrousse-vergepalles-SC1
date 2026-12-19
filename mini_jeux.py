from utils import charger_fichier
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













