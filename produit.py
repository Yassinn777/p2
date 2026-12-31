from collections import Counter
from datetime import datetime
import api
import donnees


def afficher_menu():
    print("\n... ALLEZ ! Suivi les devises ... ")
    print("1] Afficher")
    print("2] Ajouter ")
    print("3] Rechercher")
    print("4] Stats ")
    print("5] Quitter")


def main():
    elements = donnees.charger()

    while True:
        afficher_menu()
        choix = input("Choix : ").strip()

        if choix == "1":
            if not elements:
                print("Aucune conversion enregistree.")
                continue
            for e in elements:
                date_txt = e.get("date", "")
                print(f"- {e['montant']} {e['source']} -: {e['resultat']} {e['cible']} {date_txt}".strip())

        elif choix == "2":
            try:
                montant = float(input("Montant en EUR : ").strip().replace(",", "."))
                if montant <= 0:
                    print("Le montant doit etre positif.")
                    continue
            except ValueError:
                print("Saisie invalide. Entrez un nombre.")
                continue

            cible = input("Devise cible (ex: USD, GBP, JPY) : ").strip().upper()
            if not cible.isalpha() or len(cible) != 3:
                print("Code devise invalide (ex: JPY).")
                continue
            if cible == "TND":
                print("Note : le dinar tunisien (TND) n'est pas disponible,sorry2.")
                continue

            if cible == "EUR":
                print("Choisissez une devise cible differente de EUR.")
                continue

            infos = api.convertir(montant, "EUR", cible)
            if infos:
                infos["date"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                doublon = any(
                    e.get("montant") == infos["montant"] and e.get("cible") == infos["cible"]
                    for e in elements
                )
                if doublon:
                    print("Note : conversion deja presente dans l'historique (ajoutee quand meme).")
                elements.append(infos)
                donnees.sauvegarder(elements)
                print("Ajoute :", infos["resultat"], cible)

        elif choix == "3":
            mot = input("Rechercher devise (ex: USD) : ").strip().upper()
            trouves = [e for e in elements if e.get("cible") == mot]
            if not trouves:
                print("Element introuvable.")
                continue
            for e in trouves:
                date_txt = e.get("date", "")
                print(f"- {e['montant']} {e['source']} -> {e['resultat']} {e['cible']} {date_txt}".strip())

        elif choix == "4":
            if not elements:
                print("Pas encore de statistiques.")
                continue
            total_eur = sum(e.get("montant", 0) for e in elements)
            top_devise, top_count = Counter(e.get("cible", "?") for e in elements).most_common(1)[0]
            print(
                f"Total conversions : {len(elements)} | "
                f"Somme EUR : {total_eur:.2f} | "
                f"Top : {top_devise} ({top_count}x)"
            )

        elif choix == "5":
            print("BESLEMAA !")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()