import time
from jeu import debuter_enquete

def titre():
    print(r"""
LE MYSTÈRE DU
  _                                
 | |                               
 | |     ___  _   ___   ___ __ ___ 
 | |    / _ \| | | \ \ / / '__/ _ |
 | |___| (_) | |_| |\ V /| | |  __/
 |______\___/ \__,_| \_/ |_|  \___|
 V.0.0
 Par Romain et Jules""")
    time.sleep(1)
    print("--- PARIS - MARS ---")
    time.sleep(2)
    print("Quatre bijoux majeurs ont disparu de la Galerie d'Apollon du Louvre : ")
    time.sleep(2)
    print("• le Collier de la Reine ")
    time.sleep(0.5)
    print("• le Diadème impérial ")
    time.sleep(0.5)
    print("• la Broche des Bourbon ")
    time.sleep(0.5)
    print("• le Bracelet de l'Impératrice")
    time.sleep(2)
    print("Un appel du musée vous confie la mission de résoudre l’affaire.")
    time.sleep(2)
    print("À vous de jouer, Détective ! ")
    time.sleep(2)



def main():
    titre()
    nom = ""
    while nom == "":
        nom = input("Entrez votre nom pour commencer l’enquête --> ").strip()
    detective = {
        "nom": nom,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }

    debuter_enquete(detective)

main()