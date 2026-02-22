from cryptography.fernet import Fernet
import os
import json

dossier = os.path.dirname(__file__)
chemin_coffre = os.path.join(dossier, "coffre.json")
chemin_cle = os.path.join(dossier, "key.txt")
    
if os.path.exists(chemin_cle):
    fichier = open(chemin_cle, "rb")
    key = fichier.read()
    fichier.close()
    print("Clé de base trouvée !")
else:
    key = Fernet.generate_key()
    fichier = open(chemin_cle, "wb")
    fichier.write(key)
    fichier.close()
    print("Nouvelle clé générée")
    
f = Fernet(key)

if os.path.exists(chemin_coffre):
    registre = open(chemin_coffre, "r")
    coffre_mdp = json.load(registre)
    registre.close()
else : 
    coffre_mdp = {}

secret = "060907"
acces = input("Quel est le code d'accès ? ")

while acces != secret:
    acces = input("Mauvais code, rééssayez : ")



while True : 
    choix = input("Voulez vous (1) Ajouter un mot de passe ou (2) Voir les mots de passes ? (q pour quitter) : ")
    if choix == "1":
        nom_site = input("Quel est le nom du site ? ")
        mdp_site = input("Ecrivez votre mot de passe : ")
        mdp_site = mdp_site.encode()
        mdp_site = f.encrypt(mdp_site)
        mdp_chiffre_texte = mdp_site.decode()
        coffre_mdp[nom_site] = mdp_chiffre_texte
        registre = open(chemin_coffre, "w")
        json.dump(coffre_mdp, registre)
        registre.close()
    elif choix == "2":
        for nom_site, mdp_site in coffre_mdp.items():
            mdp_site = mdp_site.encode()
            mdp_site = f.decrypt(mdp_site)
            mdp_site = mdp_site.decode()
            print(f"Le site {nom_site} a pour mot de passe : {mdp_site}")
    elif choix == "q":
        break