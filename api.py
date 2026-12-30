import requests


def convertir(montant, source="EUR", cible="USD"):
    url = "https://api.frankfurter.dev/v1/latest"
    params = {"amount": montant, "from": source, "to": cible}

    try:
        reponse = requests.get(url, params=params, timeout=08)
    except requests.exceptions.RequestException:
        print("Pas de connexion.")
        return None

    if reponse.status_code != 200:
        print("Erreur:", reponse.status_code)
        return None

    try:
        data = reponse.json()
    except ValueError:
        print(" API invalide.")
        return None

    rates = data.get("rates", {})
    if cible not in rates:
        print("Devise introuvable.")
        return None

    return {
        "montant": montant,
        "source": source,
        "cible": cible,
        "resultat": rates[cible],
    }