import json
from pathlib import Path

JSON_PATH = Path("drawings.json")
DRAWINGS_DIR = Path("../images/drawings")


def main() -> None:
    if not JSON_PATH.exists():
        raise FileNotFoundError(f"Fichier introuvable : {JSON_PATH}")

    if not DRAWINGS_DIR.exists():
        raise FileNotFoundError(f"Dossier introuvable : {DRAWINGS_DIR}")

    # Récupère les noms de fichiers présents dans le dossier (insensible à la casse pour .jpg/.JPG)
    existing_files = {
        file.name.lower() for file in DRAWINGS_DIR.iterdir() if file.is_file()
    }

    with JSON_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)

    initial_count = len(data)
    cleaned_data = [
        item
        for item in data
        if item.get("filename", "").lower() in existing_files
    ]
    removed_count = initial_count - len(cleaned_data)

    # Sauvegarde automatique d'une copie de sécurité avant d'écraser drawings.json
    backup_path = JSON_PATH.with_suffix(".json.bak")
    with backup_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    with JSON_PATH.open("w", encoding="utf-8") as f:
        json.dump(cleaned_data, f, ensure_ascii=False, indent=2)

    print(f"Terminé : {removed_count} entrée(s) supprimée(s), {len(cleaned_data)} conservée(s).")
    print(f"Sauvegarde créée : {backup_path}")


if __name__ == "__main__":
    main()