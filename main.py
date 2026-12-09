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
    print() # c
    print("=" * 40)
    print("   RÉSUMÉ DE L'ÉTUDIANT")
    print("=" * 40)
    print(f"Matricule : {matricule}")
    print(f"Nom       : {nom.upper()}")
    print(f"Prénom    : {prenom.capitalize()}")
    print(f"Âge       : {age} ans")
    print(f"Filière   : {filiere}")
    print("=" * 40)

    