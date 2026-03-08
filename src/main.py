from fonctions import tirer_un_trait, lire_mots_aleatoires, choisir_mot_secret, verifier_proposition
from affichage import afficher_bienvenue, afficher_resultat
from colorama import Fore, Style

def main():
    mots_aleatoires = lire_mots_aleatoires('lexique.csv') #Lecture des mots aléatoires à partir du fichier CSV "lexique.csv" et stockage dans une variable.
    mot_secret = choisir_mot_secret(mots_aleatoires) #Sélection d'un mot secret parmi les mots aléatoires.
    essais_restants = 6 #Initialisation des essais à 6.
    afficher_bienvenue() #Appel de la fonction (affichage_bienvenue) pour afficher un message de bienvenue ainsi que les règles du jeu.

    print("(!) Info : Le mot secret contient", len(mot_secret), "lettres.") #Information sur la longueur du mot secret à l'utilisateur.
    while essais_restants > 0: # Boucle principale du jeu, qui continue tant que l'utilisateur n'atteint pas '0 essai' (le jeu s'arrêtera).
        print(f"Il vous reste {essais_restants} essais.") #Information du nombre d'essais restants à l'utilisateur. 
        proposition = input(f"Proposez un mot à {len(mot_secret)} lettres commençant par '{mot_secret[0]}': ").lower() #
        print(proposition)
        tirer_un_trait()

        result = verifier_proposition(proposition, mot_secret, essais_restants, mots_aleatoires)

        # Si le résultat est True, l'utilisateur a correctement deviné le mot, la boucle se termine.
        if result is True:  
            break
        # Si le résultat est False, la proposition était incorrecte, mais la boucle continue.
        elif result is False: 
            continue

        afficher_resultat(proposition, mot_secret)
        essais_restants -= 1

    if essais_restants == 0:
        print("Perdu ! Le mot secret était:", mot_secret)
        tirer_un_trait()



main() #Appel de la fonction principale pour commencer le jeu.