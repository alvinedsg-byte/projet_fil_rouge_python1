# Point d'entrée de l'application de gestion des étudiants
# Saisie des informations de l'étudiant
matricule = input("Entrez votre matricule : ")
nom = input("Entrez votre nom : ")
prenom = input("Entrez votre prénom : ")
age = int(input("Entrez votre âge : "))
filiere = input("Entrez votre filière : ")
#verification de l'âge de l'étudiant
if age >= 16:
    print("Âge valide.")
else:
    print("Erreur : l'étudiant doit avoir au moins 16 ans.")
# vérification du matricule
matricule_existant = "ETU001"  # Exemple de matricule déjà existant
if matricule == matricule_existant: #Compare deux valeurs: le resultat est vrai si elles sont égales(identiques), sinon faux
    print("Erreur : ce matricule est déjà utilisé.")
else:
    print("Matricule valide.")
#Enregistrement de l'étudiant si toutes les conditions sont remplies
if age < 16:
    print("Erreur : l'étudiant doit avoir au moins 16 ans.")
elif matricule == matricule_existant: #veut dire sinon si (le matricule est déjà utilisé)
    print("Erreur : ce matricule existe déjà.")
#Resume formaté
else:
    print("Étudiant enregistré avec succès.")
    print() # Ligne vide pour séparer les sections à l'affichage
    print("=" * 40) # repete 40 fois le caractère "=" pour créer une ligne de séparation
    print("   RÉSUMÉ DE L'ÉTUDIANT") #le titre du résumé
    print("=" * 40)
    print(f"Matricule : {matricule}") # crée une chaîne de caractères formatée avec le matricule de l'étudiant
    print(f"Nom       : {nom.upper()}") # convertit le nom en majuscules
    print(f"Prénom    : {prenom.capitalize()}") # met la première lettre du prénom en majuscule et le reste en minuscules   
    print(f"Âge       : {age} ans") # crée une chaîne de caractères formatée avec l'âge de l'étudiant
    print(f"Filière   : {filiere}") #crée une chaîne de caractères formatée avec la filière de l'étudiant
    print("=" * 40)
#PARTIE2 
# Partie 2 : menu interactif (provisoire)
choix = ""
while choix != "7": # tant que le choix n'est pas égal à "7", le menu continue de s'afficher
    print("=" * 40)
    print(" GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)
    choix = input("Votre choix : ")# ===== Partie 6 : notes et moyenne =====

# Q12a, b, c : saisie des 3 notes, vérifiées entre 0 et 20, dans un dictionnaire
notes = {}
for matiere in ["Python", "Mathématiques", "Anglais"]:
    note = float(input(f"Note en {matiere} (0 à 20) : "))
    while note < 0 or note > 20:
        print("Erreur : la note doit être comprise entre 0 et 20.")
        note = float(input(f"Note en {matiere} (0 à 20) : "))
    notes[matiere] = note

# Q12d : calcul de la moyenne
moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
print("Notes :", notes)
print("Moyenne :", round(moyenne, 2))
if choix == "7": # si le choix est égal à "7", le programme affiche un message d'au revoir et quitte la boucle
        print("Au revoir !")
elif choix in ["1", "2", "3", "4", "5", "6"]: # si le choix est dans la liste des options valides, le programme affiche un message indiquant que la fonctionnalité est à venir
        print("Fonctionnalité à venir.")
else:
        print("Choix invalide, réessayez.")
#Création du dictionnaire pour stocker les informations des étudiants
etudiant = {
        "matricule": matricule, #a gauche des : se trouve la clé(le nom de l'information); à droite la variable que j'ai saisiess
        "nom": nom.upper(),
        "prenom": prenom.capitalize(),
        "age": age,
        "filiere": filiere
    }
print(etudiant)
# Partie 4 : tuple des filières existantes
filieres = ("GELO", "SRT", "DevWeb") #les filières sont stockées dans un tuple, qui est une structure de données immuable (on ne peut pas modifier les éléments après leur création) au contraire d'une liste. Au premier tour f="GELO", au deuxième tour f="SRT", au troisième tour f="DevWeb"
# Affichage des filières et de leur nombre
print("Filières disponibles :") 
for f in filieres: #parcourir chaque élément du tuple filieres et l'afficher
    print("-", f)
print("Nombre de filières :", len(filieres))#len compte le nombre d'éléments dans le tuple filieres et l'affiche
# Partie 5 : liste des étudiants
# Q10 : liste vide
etudiants = []
# Q11a : ajouter plusieurs étudiants
etudiants.extend([
    {"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"},
    {"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT"},
    {"matricule": "ETU003", "nom": "BA", "prenom": "Moussa", "age": 22, "filiere": "DevWeb"},
])
# Q11b : afficher la liste complète
print("Liste des étudiants :")
for e in etudiants:
    print("-", e["matricule"], e["nom"], e["prenom"], e["age"], "ans,", e["filiere"])
# Q11c : nombre total d'étudiants
print("Nombre total d'étudiants :", len(etudiants))
# Q11d : rechercher un étudiant par matricule
recherche = input("Matricule à rechercher : ")
trouve = False
for e in etudiants:
    if e["matricule"] == recherche:
        print("Étudiant trouvé :", e)
        trouve = True
if not trouve:
    print("Aucun étudiant avec ce matricule.")
# Q11e : afficher un étudiant à partir de son indice
print("Étudiant à l'indice 0 :", etudiants[0])
# Q11f : vérifier si un étudiant appartient à la liste
test = {"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"}
print("Cet étudiant est dans la liste ?", test in etudiants)
# Q11g : trier les étudiants selon un critère
critere = "nom"  # essaie aussi "age", "matricule" ou "filiere"
etudiants_tries = sorted(etudiants, key=lambda e: e[critere]) #crée une nouvelle liste triée des étudiants en fonction du critère choisi (nom, âge, matricule ou filière) en utilisant la fonction sorted() et une fonction lambda pour accéder à la valeur du critère dans chaque dictionnaire étudiant
print("Étudiants triés par", critere, ":")
for e in etudiants_tries: #crée une boucle for pour parcourir la liste triée et afficher les informations de chaque étudiant
    print("-", e["matricule"], e["nom"], e["prenom"])
#Partie 6 : notes et moyenne
# Q12a, b, c : saisie des 3 notes, vérifiées entre 0 et 20, dans un dictionnaire
notes = {}
for matiere in ["Python", "Mathématiques", "Anglais"]:
    note = float(input(f"Note en {matiere} (0 à 20) : "))
    while note < 0 or note > 20:
        print("Erreur : la note doit être comprise entre 0 et 20.")
        note = float(input(f"Note en {matiere} (0 à 20) : "))
    notes[matiere] = note
# Q12d : calcul de la moyenne
moyenne = sum(notes.values()) / len(notes)
print("Notes :", notes)
print("Moyenne :", round(moyenne, 2))
#Partie 7 : bulletin de notes
matricule_bulletin = input("Matricule pour le bulletin : ")
trouve = False
for e in etudiants:
    if e["matricule"] == matricule_bulletin:
        trouve = True
        if "notes" not in e:
            print("Aucune note enregistrée pour cet étudiant.")
        else:
            moyenne = sum(e["notes"].values()) / len(e["notes"])
            if moyenne >= 10:
                decision = "ADMIS"
            else:
                decision = "AJOURNÉ"

            print("=" * 34)
            print("        BULLETIN DE NOTES")
            print("=" * 34)
            print("Matricule :", e["matricule"])
            print("Nom       :", e["nom"])
            print("Prénom    :", e["prenom"])
            print()
            print(f"{'Matières':<20}{'Notes':>8}")
            print("-" * 34)
            for matiere, note in e["notes"].items():
                print(f"{matiere:<20}{note:>8}")
            print("-" * 34)
            print(f"{'Moyenne générale':<20}{moyenne:>8.2f}")
            print("Décision :", decision)
            print("=" * 34)
if not trouve:
    print("Aucun étudiant avec ce matricule.")
#Partie 8 : statistiques de la classe =====
moyennes = []
admis = 0
ajournes = 0
for e in etudiants:
    if "notes" in e:
        m = sum(e["notes"].values()) / len(e["notes"])
        moyennes.append((e, m)) #crée une liste de tuples contenant chaque étudiant et sa moyenne
        if m >= 10:
            admis += 1 #compte le nombre d'étudiants admis (moyenne supérieure ou égale à 10) et l'incrémente de 1 pour chaque étudiant admis
        else:
            ajournes += 1 #compte le nombre d'étudiants ajournés (moyenne inférieure à 10) et l'incrémente de 1 pour chaque étudiant ajourné

print("=" * 34)
print("STATISTIQUES DE LA CLASSE") #crée un titre pour la section des statistiques de la classe
print("=" * 34)
print("Nombre d'étudiants :", len(etudiants)) #affiche le nombre total d'étudiants dans la liste
print("Étudiants évalués :", len(moyennes))
print("Étudiants admis :", admis)
print("Étudiants ajournés :", ajournes)

if len(moyennes) > 0: #si la liste des moyennes n'est pas vide, le programme calcule et affiche la moyenne de la classe, la meilleure moyenne, la plus faible moyenne et les étudiants ayant une moyenne supérieure ou égale à 15
    valeurs = [] #liste vide pour stocker les moyennes des étudiants
    for e, m in moyennes: #parcourir chaque étudiant et sa moyenne dans la liste des moyennes
        valeurs.append(m)
    print(f"Moyenne de la classe : {sum(valeurs) / len(valeurs):.2f}")
    print(f"Meilleure moyenne : {max(valeurs):.2f}")
    print(f"Plus faible moyenne : {min(valeurs):.2f}")
    print("Étudiants ayant une moyenne >= 15 :")
    for e, m in moyennes:
        if m >= 15:
            print(f"- {e['prenom']} {e['nom']} : {m:.2f}") #affiche le prénom, le nom et la moyenne de chaque étudiant ayant une moyenne supérieure ou égale à 15
print("=" * 34)
