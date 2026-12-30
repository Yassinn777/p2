import json

FICHIER = "data.json"


def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, OSError):
        print("Attention : fichier data.json illisible, demarrage avec une liste vide.")
        return []


def sauvegarder(elements):
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(elements, f, ensure_ascii=False, indent=2)
    except OSError:
        print("Erreur :( ") 