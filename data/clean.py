import json
from pathlib import Path

JSON_PATH = Path("drawings.json")
DRAWINGS_DIR = Path("../images/drawings")

PLACEHOLDER_FIELDS = {
    "local_path": "",
    "author_display_name": "",
    "pfp": "./images/pfp/1295492240634020001.png",
    "created_at": "",
    "contest_id": "",
    "contest_title": "",
}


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

    updated_count = 0
    cleaned_data = []

    for item in data:
        filename = item.get("filename", "")
        if filename.lower() not in existing_files:
            updated_item = {**item, **PLACEHOLDER_FIELDS}
            cleaned_data.append(updated_item)
            updated_count += 1
        else:
            cleaned_data.append(item)

    # Sauvegarde automatique d'une copie de sécurité avant d'écraser drawings.json
    backup_path = JSON_PATH.with_suffix(".json.bak")
    with backup_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    with JSON_PATH.open("w", encoding="utf-8") as f:
        json.dump(cleaned_data, f, ensure_ascii=False, indent=2)

    print(
        f"Terminé : {updated_count} entrée(s) neutralisée(s), "
        f"{len(cleaned_data) - updated_count} inchangée(s) sur {len(cleaned_data)} au total."
    )
    print(f"Sauvegarde créée : {backup_path}")


if __name__ == "__main__":
    main()