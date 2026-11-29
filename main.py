def ajouter_tache(taches, prochain_numero):
    titre = input("Titre de la tâche : ").strip()

    while titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        titre = input("Titre de la tâche : ").strip()

    taches.append({"numero": prochain_numero, "titre": titre, "terminee": False})
    print("Tâche ajoutée avec succès.")
    return prochain_numero + 1


def afficher_tache(tache):
    statut = "Terminée" if tache["terminee"] else "En cours"
    print(str(tache["numero"]) + " - " + tache["titre"] + " [" + statut + "]")


def afficher_taches(taches):
    if len(taches) == 0:
        print("La liste des tâches est vide.")
    else:
        print("\n--- LISTE DES TÂCHES ---")
        for tache in taches:
            afficher_tache(tache)


def obtenir_tache_par_numero(taches):
    if len(taches) == 0:
        print("Aucune tâche à gérer.")
        return None

    numero_saisi = input("Numéro de la tâche : ").strip()
    try:
        numero = int(numero_saisi)
    except ValueError:
        print("Erreur : veuillez saisir un numéro valide.")
        return None

    for tache in taches:
        if tache["numero"] == numero:
            return tache

    print("Aucune tâche ne possède ce numéro.")
    return None


def modifier_tache(taches):
    tache = obtenir_tache_par_numero(taches)
    if tache is None:
        return

    nouveau_titre = input("Nouveau titre : ").strip()
    while nouveau_titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        nouveau_titre = input("Nouveau titre : ").strip()

    tache["titre"] = nouveau_titre
    print("Tâche modifiée avec succès.")


def supprimer_tache(taches):
    tache = obtenir_tache_par_numero(taches)
    if tache is None:
        return

    taches.remove(tache)
    print("Tâche supprimée avec succès.")


def marquer_tache_terminee(taches):
    tache = obtenir_tache_par_numero(taches)
    if tache is None:
        return

    tache["terminee"] = True
    print("Tâche marquée comme terminée.")


def rechercher_tache(taches):
    mot_cle = input("Mot-clé à rechercher : ").strip()
    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
        return

    resultats = []
    for tache in taches:
        if mot_cle.lower() in tache["titre"].lower():
            resultats.append(tache)

    if len(resultats) == 0:
        print("Aucune tâche ne correspond à votre recherche.")
    else:
        print("\n--- RÉSULTATS DE LA RECHERCHE ---")
        for tache in resultats:
            afficher_tache(tache)


def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")


def main():
    taches = []
    prochain_numero = 1
    choix = ""

    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            prochain_numero = ajouter_tache(taches, prochain_numero)
        elif choix == "2":
            afficher_taches(taches)
        elif choix == "3":
            rechercher_tache(taches)
        elif choix == "4":
            modifier_tache(taches)
        elif choix == "5":
            supprimer_tache(taches)
        elif choix == "6":
            marquer_tache_terminee(taches)
        elif choix == "0":
            print("nombre total de tâches enregistrées : ", len(taches))
            print("fermeture du programme . Au revoir ! ")
        else:
            print("Erreur : option invalide. Veuillez choisir une option du menu.")


if __name__ == "__main__":
    main()

