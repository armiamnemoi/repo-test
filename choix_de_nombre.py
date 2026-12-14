import random

while True:
    secret = random.randint(1, 100)
    essais_max = 7
    gagne = False

    print("\n=== Choix du nombre ===")
    print("J'ai choisi un nombre entre 1 et 100. Vous avez 7 essais !")

    for essai in range(1, essais_max + 1):
        while True:
            saisie = input(f"Essai {essai}/{essais_max} — Proposez un nombre : ").strip()
            if saisie.isdigit():
                proposition = int(saisie)
                break
            print("Entrée invalide : veuillez saisir uniquement un nombre entier positif.")

        if proposition < secret:
            print("plus grand")
        elif proposition > secret:
            print("plus petit")
        else:
            print("gagné")
            gagne = True
            break

    if not gagne:
        print(f"Perdu ! Le nombre secret était {secret}.")

    while True:
        rejouer = input("Voulez-vous rejouer ? (o/n) : ").strip().lower()
        if rejouer in ("o", "oui", "n", "non"):
            break
        print("Répondez par 'o' ou 'n'.")

    if rejouer in ("n", "non"):
        print("Merci d'avoir joué, à bientôt !")
        break