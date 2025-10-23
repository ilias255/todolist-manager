import source  # j’importe mon fichier source.py qui contient toutes mes fonctions

def menu():
    # j’affiche le menu principal avec toutes les options disponibles
    print("TO DO LIST MANAGER")
    print("1. Voir la liste des tâches")
    print("2. Ajouter une tâche")
    print("3. Supprimer une tâche")
    print("4. Changer l'état d'une tâche")
    print("5. Quitter")
    print("")  # juste une ligne vide pour aérer un peu


def main():
    # au lancement du programme, je charge les tâches déjà existantes depuis le fichier
    taches = source.charger_taches()

    # je fais une boucle infinie pour que le programme tourne tant que je ne quitte pas
    while True:
        # j’affiche le menu à chaque tour
        menu()
 
        # je récupère le choix de l’utilisateur
        choix = input("Choisis une option : ")

        # selon le choix, j’appelle la bonne fonction
        if choix == "1":
            source.afficher_taches(taches)
        elif choix == "2":
            source.ajouter_tache(taches)
        elif choix == "3":
            source.supprimer_tache(taches)
        elif choix == "4":
            source.changer_etat_tache(taches)
        elif choix == "5":
            # si je choisis 5, je quitte la boucle donc le programme se ferme
            print("Fermeture du programme")
            break
        else:
            # si j’écris autre chose qu’un chiffre entre 1 et 5
            print("Choix invalide, réessaie.\n")

# ici je vérifie que le fichier est lancé directement (et pas importé ailleurs)
# si oui, j’appelle ma fonction main() pour démarrer le programme
if __name__ == "__main__":
    main()
