import os
import json

DATA_DIR = "data"
JSON_FILE_NAME = "karvands.json"

def create_data_dir() -> None:
    """
    Create data dir if it doesn't exist
    """
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def check_json_file_exists() -> bool:
    """
    Check if the JSON file exists    
    """
    return os.path.exists(os.path.join(DATA_DIR, JSON_FILE_NAME))

def create_json_file() -> None:
    """
    Create JSON file if it doesn't exist
    """
    if not check_json_file_exists():
        data = {
            "bootcamp": {
                "title": "Karvand Python",
                "year": 2026
            },
            "karvands": []
        }
        with open(os.path.join(DATA_DIR, JSON_FILE_NAME), "w") as f:
            json.dump(data, f, indent=4)


if __name__ == "__main__":
    create_data_dir()
    create_json_file()