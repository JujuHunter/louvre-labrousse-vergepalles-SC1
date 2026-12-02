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

def ecrire_json(donnees, nom):
    f = open(chemin(nom),"w", encoding="utf-8")
    json.dump(donnees, f, ensure_ascii=False, indent=4)
    f.close()

def noter_au_journal(message):
    f = open("data/journal_enquete.txt","a", encoding="utf-8")
    f.write(message)
    f.close()

def remplacer_rapport(contenu):
    f = open("data/rapport_final.txt","w", encoding="utf-8")
    f.write(contenu)
    f.close()