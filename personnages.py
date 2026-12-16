from utils import charger_fichier
def _lire_personnages(nom_fichier):
    fichier = charger_fichier(nom_fichier)
    personnages = []

    for personnage in fichier:
        l = (personnage["code"], personnage["nom"], personnage["role"])
        personnages.append(l)
    return tuple(personnages)


VISITEURS = _lire_personnages("visiteurs")
EMPLOYES = _lire_personnages("employes")

CODES = {}

for element in VISITEURS:
    CODES[element[0]] = element[1]

for element in EMPLOYES:
    CODES[element[0]] = element[1]















