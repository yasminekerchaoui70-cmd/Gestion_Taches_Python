# Application de gestion des tâches

taches = []


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()

    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        numero = len(taches) + 1
        tache = {
            "numero": numero,
            "titre": titre,
            "statut": "À faire"
        }
        taches.append(tache)
        print("Tâche ajoutée avec succès !")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche enregistrée.")
    else:
        print("\n--- LISTE DES TÂCHES ---")
        for tache in taches:
            print(str(tache["numero"]) + ". " + tache["titre"]
                  + " - " + tache["statut"])


def rechercher_tache():
    mot_cle = input("Entrez un mot-clé : ").strip().lower()
    trouve = False

    for tache in taches:
        if mot_cle in tache["titre"].lower():
            print(str(tache["numero"]) + ". " + tache["titre"]
                  + " - " + tache["statut"])
            trouve = True

    if not trouve:
        print("Aucune tâche trouvée.")


def supprimer_tache():
    if len(taches) == 0:
        print("Aucune tâche à supprimer.")
        return

    afficher_taches()

    try:
        numero = int(input("Entrez le numéro de la tâche à supprimer : "))
    except ValueError:
        print("Erreur : veuillez entrer un numéro valide.")
        return

    tache_trouvee = None
    for tache in taches:
        if tache["numero"] == numero:
            tache_trouvee = tache
            break

    if tache_trouvee is None:
        print("Erreur : numéro de tâche inexistant.")
        return

    confirmation = input(
        "Confirmer la suppression de cette tâche ? (o/n) : "
    ).strip().lower()

    if confirmation == "o":
        taches.remove(tache_trouvee)
        for index, tache in enumerate(taches, start=1):
            tache["numero"] = index
        print("Tâche supprimée avec succès !")
    else:
        print("Suppression annulée.")


def marquer_comme_terminee():
    if len(taches) == 0:
        print("Aucune tâche enregistrée.")
        return

    afficher_taches()

    try:
        numero = int(input("Entrez le numéro de la tâche terminée : "))
    except ValueError:
        print("Erreur : veuillez entrer un numéro valide.")
        return

    for tache in taches:
        if tache["numero"] == numero:
            if tache["statut"] == "Terminée":
                print("Cette tâche est déjà terminée.")
            else:
                tache["statut"] = "Terminée"
                print("Tâche marquée comme terminée avec succès !")
            return

    print("Erreur : numéro de tâche inexistant.")


# Menu principal
while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Supprimer une tâche")
    print("5. Marquer une tâche comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        supprimer_tache()
    elif choix == "5":
        marquer_comme_terminee()
    elif choix == "0":
        print("Merci d'avoir utilisé notre application !")
        break
    else:
        print("Choix invalide. Veuillez réessayer.")
