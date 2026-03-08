import csv
import random

def tirer_un_trait():
    print("----------------------------")


def lire_mots_aleatoires(fichier):
    mots_aleatoires = []
    with open(fichier, newline='') as csvfile:
        lecteur_csv = csv.reader(csvfile)
        for ligne in lecteur_csv:
            mots = ligne[0].split()
            mots_aleatoires.append(mots)
    return mots_aleatoires

def choisir_mot_secret(mots_aleatoires):
    return random.choice(mots_aleatoires)[0]

def verifier_proposition(proposition, mot_secret, essais_restants, mots_aleatoires):
    if proposition == "cheatcode":
        print(mot_secret)
        return False  

    if proposition[0] != mot_secret[0]:
        print("Erreur: Le mot proposé ne commence pas par la bonne lettre.")
        return False  

    if len(proposition) != len(mot_secret):
        print(f"Erreur: Le mot proposé doit être de {len(mot_secret)} lettres.")
        return False  

    if proposition == mot_secret:
        print("Vous avez trouvé le mot secret en", 7 - essais_restants, "essai(s) !")
        return True  
    
    if proposition not in [mot[0] for mot in mots_aleatoires]:
        print("Ce mot n'est pas dans le dictionnaire.")
        return False

    return None  

