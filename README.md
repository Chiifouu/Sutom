# Mode d'utilisation
```python3 src/main.py```

## Exemple d'utilisation

## Etape 1:
> Entrez votre nom : **nom_à_saisir**

## Etape 2:
Bienvenue dans le jeu SUTOM **nom_à_saisir** !
Voulez-vous connaitre les règles ? Tapez 'oui' ou 'non' pour passer directement au jeu !
> *oui*, pour afficher les règles du jeu.

oui

Règle :
Vous devenez deviner un mot secret en 6 tentatives maximum.
Le mot secret a une longueur de 6 à 9 lettres, et la première lettre vous est donnée comme indice dès le départ.
Les lettres proposées seront indiquées en rouge si elles sont correctes et bien placées,
en jaune si elles sont correctes mais mal placées, et en bleu si la lettre n'est pas dans le mot.
Les noms propres ne sont pas acceptés.
Commençons !

> *non* pour passer directement au jeu.

## Etape 3:
(!) Info : Le mot secret contient 6 lettres.
Il vous reste 6 essais.
Proposez un mot à 6 lettres commençant par 'g': **proposition_à_saisir**

## Plusieurs cas : 

* Si le mot proposé n'est pas dans notre dictionnaire : 

Proposez un mot à 6 lettres commençant par 'g': groune
----------------------------
> Ce mot n'est pas dans le dictionnaire.

* Si le mot ne correspond pas à 6 lettres : 

Proposez un mot à 6 lettres commençant par 'g': gambier
Erreur: Le mot proposé doit être de 6 lettres.
Il vous reste 6 essais.

* Si le mot proposé ne commence pas avec la bonne lettre : 

Proposez un mot à 6 lettres commençant par 'm': erreur
erreur

Erreur: Le mot proposé ne commence pas par la bonne lettre.

* Si le mot respecte les contraintes précédentes, mais que le mot n'est toujours pas deviné, des indices sont disponibles : 

Proposez un mot à 8 lettres commençant par 'p': personne
personne

Résultat de votre proposition:
Rouge : p______e
Jaune : ['e', 'o']
Bleu : ['r', 's', 'n', 'n']
Il vous reste 5 essais.

* Si le mot a correctement été deviné : 

Proposez un mot à 8 lettres commençant par 'p': poubelle
poubelle

Vous avez trouvé le mot secret en 2 essai(s) ! Le mot était : poubelle

* Sinon : 

Proposez un mot à 8 lettres commençant par 'p': pantalon
Perdu ! Le mot secret était: poubelle.


