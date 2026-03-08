from fonctions import tirer_un_trait, lire_mots_aleatoires, choisir_mot_secret, verifier_proposition
from colorama import Fore, Style

import random
import csv 

def afficher_bienvenue():
    joueur = input("Entrez votre nom : ")
    print("Bienvenue dans le jeu SUTOM", joueur, "!")
    regle = input("Voulez-vous connaitre les règles ? Tapez 'oui' ou 'non' pour passer directement au jeu !\n")
    if regle.lower() == "oui":
        tirer_un_trait()
        print("Règle :\nVous devenez deviner un mot secret en 6 tentatives maximum.\nLe mot secret a une longueur de 6 à 9 lettres, et la première lettre vous est donnée comme indice dès le départ.\nLes lettres proposées seront indiquées en rouge si elles sont correctes et bien placées,\nen jaune si elles sont correctes mais mal placées, et en bleu si la lettre n'est pas dans le mot.\nLes noms propres ne sont pas acceptés.")
        print("Commençons !")    
        tirer_un_trait()
    else:
        print("Vous avez 6 essais pour deviner le mot secret.\nBonne chance !")
        tirer_un_trait()




# Fonction modifier afin d'ameliorer les doublons.

def afficher_resultat(proposition, mot_secret):
    lettres_placees = ['_'] * len(mot_secret)  
    lettres_presentes = []  
    lettres_absentes = []  


    # Dico qui compte le nb d'occurence de chaque lettre dans le mot secret.
    # Ca permet de savoir combien de fois chaque lettre doit être trouvée dans les propositions pour qu'on la considere utiliser.
    mot_secret_comptage = {}  # Dico
    for lettre in mot_secret: # si lettre dans mot secret 
        if lettre in mot_secret_comptage: # si lettre dans dico ?
            mot_secret_comptage[lettre] += 1 # alors +1 au comptage
        else:
            mot_secret_comptage[lettre] = 1 # sinon ajouter valeur 1 au dico.


    # parcour chaque lettre de la proposition
    for i in range(len(proposition)):
        lettre = proposition[i]
        if lettre == mot_secret[i]:  #verifie si une lettre est a la meme position qu'une lettre du mot secret .
            lettres_placees[i] = lettre  # considerer comme bien_placer
            mot_secret_comptage[lettre] -= 1  # decompte du dico pour dire que cette occurence a bien été utiliser.


    # identifie les lettres mal placées ou abs.
    for i in range(len(proposition)):
        lettre = proposition[i]
        if lettre != mot_secret[i]:  # verifier si lettre est mal placer
            if lettre in mot_secret and mot_secret_comptage[lettre] > 0: # verifie si lettre dans mot secret et occ non utiliser dans comptage
                lettres_presentes.append(lettre)  # Ajouter à lettres mal placées.
                mot_secret_comptage[lettre] -= 1  # décompte
            elif lettre not in lettres_absentes:  # eviter les doublons dans les lettres abs
                lettres_absentes.append(lettre) # sinon ajouter a la liste des lettres abs.


    print("Résultat de votre proposition:")
    print(Fore.RED +"Rouge :", ''.join(lettres_placees))
    print( Fore.YELLOW +"Jaune :", ''.join(lettres_presentes))
    print( Fore.BLUE +"Bleu :", ''.join(lettres_absentes))
    print(Style.RESET_ALL + "--------------------------------------")

