from personnages import VISITEURS, EMPLOYES

def trouver_personne(code):
        for personnage in VISITEURS:
            if code == personnage[0]:

                return "visiteur", personnage[1], personnage[2]


        for personnage in EMPLOYES:
            if code == personnage[0]:
                return "employe", personnage[1], personnage[2]

        return None, None, None



