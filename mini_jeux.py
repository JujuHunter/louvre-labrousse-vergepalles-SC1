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
            print(f"{-i+3} tentatives restantes.")
            print(enigme["indice"])
    detective["score"] -= 10
    return(False)










