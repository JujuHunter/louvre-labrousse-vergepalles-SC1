import json

def chemin(nom):
    return "data/"+nom+".json"

def charger_fichier(nom):
    f = open(chemin(nom),"r", encoding="utf-8")
    contenu = json.load(f)
    f.close()
    return contenu

test = charger_fichier("employes")
print(test[1])