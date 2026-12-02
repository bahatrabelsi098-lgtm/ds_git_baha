# BIBLIOTHEQUE INTELLIGENTE

# 1. DONNEES DE DEMONSTRATION

livres = [
    {
        "id": 1,
        "titre": "Python",
        "auteur": "Ahmed",
        "categorie": "Informatique",
        "annee": 2024,
        "total": 3
    },
    {
        "id": 2,
        "titre": "Java",
        "auteur": "Ali",
        "categorie": "Informatique",
        "annee": 2023,
        "total": 2
    },
    {
        "id": 3,
        "titre": "Math",
        "auteur": "Sami",
        "categorie": "Science",
        "annee": 2022,
        "total": 2
    }
]


# 2. AJOUTER UN LIVRE

def ajouter_livre():

    id_livre = int(input("ID du livre : "))

    for livre in livres:
        if livre["id"] == id_livre:
            print("ID deja utilise !")
            return

    titre = input("Titre : ")
    auteur = input("Auteur : ")
    categorie = input("Categorie : ")
    annee = int(input("Annee : "))
    total = int(input("Nombre d'exemplaires : "))

    if total < 0:
        print("Quantite invalide")
        return

    nouveau_livre = {
        "id": id_livre,
        "titre": titre,
        "auteur": auteur,
        "categorie": categorie,
        "annee": annee,
        "total": total
    }

    livres.append(nouveau_livre)

    print("Livre ajoute avec succes !")


# 3. AFFICHER LES LIVRES

def afficher_livres():

    if len(livres) == 0:
        print("Aucun livre disponible")
        return

    print("\n===== LISTE DES LIVRES =====")

    for livre in livres:
        print("------------------------")
        print("ID :", livre["id"])
        print("Titre :", livre["titre"])
        print("Auteur :", livre["auteur"])
        print("Categorie :", livre["categorie"])
        print("Annee :", livre["annee"])
        print("Exemplaires :", livre["total"])


# 4. RECHERCHER UN LIVRE

def rechercher():

    valeur = input("Recherche : ").lower()

    trouve = False

    for livre in livres:

        if (valeur in livre["titre"].lower()
            or valeur in livre["auteur"].lower()
            or valeur == livre["categorie"].lower()
            or valeur == str(livre["id"])):

            print("------------------------")
            print("ID :", livre["id"])
            print("Titre :", livre["titre"])
            print("Auteur :", livre["auteur"])
            print("Categorie :", livre["categorie"])
            print("Annee :", livre["annee"])
            print("Exemplaires :", livre["total"])

            trouve = True

    if trouve == False:
        print("Aucun resultat trouve")


# 5. QUITTER

def quitter():

    print("Au revoir !")


# 6. MENU PRINCIPAL

while True:

    print("\n================================")
    print("    BIBLIOTHEQUE INTELLIGENTE")
    print("================================")

    print("1. Ajouter un livre")
    print("2. Afficher les livres")
    print("3. Rechercher un livre")
    print("0. Quitter")

    choix = input("\nVotre choix : ")

    if choix == "1":
        ajouter_livre()

    elif choix == "2":
        afficher_livres()

    elif choix == "3":
        rechercher()

    elif choix == "0":
        quitter()
        break

    else:
        print("Choix invalide")