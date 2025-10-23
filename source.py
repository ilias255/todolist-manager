import os  # j'importe os pour vérifier si le fichier existe ou pas

# je crée une variable avec le nom du fichier où je vais stocker toutes mes tâches
FICHIER_TACHES = "taches.txt"

def charger_taches():
    # je vérifie si le fichier taches.txt existe
    # s’il n’existe pas je le crée vide pour éviter les erreurs
    if not os.path.exists(FICHIER_TACHES):
        open(FICHIER_TACHES, "w").close()

    # j’ouvre le fichier en mode lecture pour récupérer toutes les lignes
    with open(FICHIER_TACHES, "r") as f:
        lignes = f.readlines()

    # je prépare une liste vide qui va contenir toutes les tâches
    taches = []

    # je parcours chaque ligne du fichier
    for ligne in lignes:
        # j’enlève le saut de ligne à la fin (\n) et je sépare le nom et l’état avec ";"
        parts = ligne.strip().split(";")

        # si la ligne contient bien deux infos (nom + état), je l’ajoute dans ma liste
        if len(parts) == 2:
            taches.append({"nom": parts[0], "etat": parts[1]})

    # je retourne la liste de toutes les tâches chargées
    return taches


def sauvegarder_taches(taches):
    # j’ouvre le fichier en mode écriture pour tout réécrire (je remplace l’ancien contenu)
    with open(FICHIER_TACHES, "w") as f:
        # je parcours chaque tâche pour les écrire dans le fichier
        for t in taches:
            # j’écris chaque tâche sur une ligne sous le format nom;etat
            f.write(f"{t['nom']};{t['etat']}\n")


def afficher_taches(taches):
    # si la liste est vide, j’affiche un message et je quitte la fonction
    if not taches:
        print("\nAucune tâche pour le moment.\n")
        return

    # sinon j’affiche la liste complète
    print("\n--- Liste des tâches ---")
    # j’utilise enumerate pour afficher le numéro de chaque tâche
    for i, t in enumerate(taches):
        print(f"{i + 1}. {t['nom']}  →  {t['etat']}")
    print()  # juste une ligne vide pour que ce soit plus lisible


def ajouter_tache(taches):
    # je demande à l’utilisateur le nom de la tâche qu’il veut ajouter
    nom = input("Nom de la tâche à ajouter : ")

    # je crée une nouvelle tâche avec le nom donné et un état "pas faite" par défaut
    taches.append({"nom": nom, "etat": "pas faite"})

    # je sauvegarde toutes les tâches dans le fichier pour garder la modification
    sauvegarder_taches(taches)

    # j’affiche un petit message de confirmation
    print("Tâche ajoutée avec succès !\n")


def supprimer_tache(taches):
    # j’affiche d’abord la liste pour que l’utilisateur voie ce qu’il y a
    afficher_taches(taches)

    # si la liste est vide, je sors directement
    if not taches:
        return

    try:
        # je demande le numéro de la tâche à supprimer
        choix = int(input("Numéro de la tâche à supprimer : ")) - 1

        # je vérifie que le numéro choisi est bien valide
        if 0 <= choix < len(taches):
            # je supprime la tâche choisie avec pop()
            taches.pop(choix)

            # je sauvegarde la nouvelle liste dans le fichier
            sauvegarder_taches(taches)

            print("Tâche supprimée !\n")
        else:
            print("Numéro invalide.\n")
    except ValueError:
        # si l’utilisateur écrit n’importe quoi, j’affiche une erreur
        print("Entrée invalide.\n")


def changer_etat_tache(taches):
    # j’affiche la liste des tâches pour que je voie leurs numéros
    afficher_taches(taches)

    # si la liste est vide, je quitte directement
    if not taches:
        return

    try:
        # je demande le numéro de la tâche dont je veux changer l’état
        choix = int(input("Numéro de la tâche à modifier : ")) - 1

        # je vérifie si le numéro existe bien
        if 0 <= choix < len(taches):
            print("Choisir le nouvel état :")
            print("1. pas faite")
            print("2. en cours")
            print("3. faite")

            # je récupère le choix de l’utilisateur
            etat_choix = input("→ ")

            # selon le choix, je change l’état de la tâche
            if etat_choix == "1":
                taches[choix]["etat"] = "pas faite"
            elif etat_choix == "2":
                taches[choix]["etat"] = "en cours"
            elif etat_choix == "3":
                taches[choix]["etat"] = "faite"
            else:
                print("Choix invalide.")
                return

            # je sauvegarde les modifications
            sauvegarder_taches(taches)

            print("État de la tâche mis à jour !\n")
        else:
            print("Numéro invalide.\n")

    except ValueError:
        # si la personne écrit autre chose qu’un chiffre
        print("Entrée invalide.\n")
