import os
import json

DATA_DIR = "data"
JSON_FILE_NAME = "karvands.json"
ID = 0
INDENT_CHARACTER = "  "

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

def update_json_file(data: dict) -> None:
    """
    Update info in json file
    """
    if check_json_file_exists():
        with open(os.path.join(DATA_DIR, JSON_FILE_NAME), "w") as f:
            json.dump(data, f, indent=4)

def read_json_file() -> dict:
    """
    Read json file if it exists
    """
    if check_json_file_exists():
        with open(os.path.join(DATA_DIR, JSON_FILE_NAME), "r") as f:
            return json.load(f)

def get_max_id(json_data: dict):
    """
    Get max value of ID
    """
    global ID
    karvands_info = json_data.get("karvands")
    if karvands_info is None or len(karvands_info) == 0:
        return
    ids = [item['id'] for item in karvands_info]
    ID = max(ids)

def get_valid_string_input(msg: str) -> str:
    """
    Get string input from user
    Continue until he/she enters a valid input
    """
    while True:
        user_input = input(msg).lower().strip()
        if user_input:
            return user_input

def get_valid_int_input(msg: str) -> int:
    """"
    Get integer input from user
    Continue until he/she enters a valid number or q
    """
    while True:
        user_input = input(msg)
        if user_input == "q":
            return -1
        if user_input.isdigit():
            score = int(user_input)
            if 0 <= score <= 100:
                return score
            else:
                print("You entered a number outside the range 0-100")
        else:
            print("You entered a non-numeric value")

def check_gmail_validity(gmail: str) -> bool:
    """
    Checks whether given gmail address is valid or not
    """
    splitted_gmail = gmail.split("@")
    if len(splitted_gmail) != 2:
        return False
    if len(splitted_gmail[0]) == 0:
        return False
    return splitted_gmail[1].endswith("gmail.com")

def get_valid_gmail(msg: str) -> str:
    """
    Get gmail address  from user
    Continue until he/she enters a valid gmail address or q 
    """
    while True:
        user_input = get_valid_string_input(msg)
        if user_input == "q":
            return user_input
        if check_gmail_validity(user_input):
            return user_input

def get_karvand_education_info() -> dict:
    """
    Get education info from user
    Continue until he/she enters valid education info or q
    """
    degree = get_valid_string_input("# Enter karvand's degree or enter [q] to exit: ")
    if degree == "q":
        return {}
    field = get_valid_string_input("# Enter karvand's field or enter [q] to exit: ")
    if field == "q":
        return {}
    return {
        "degree": degree,
        "field": field
    }

def get_karvand_skill_info() ->list[dict]:
    """
    Get skills info from user
    Continue until he/she enters q
    """
    skills = []
    while True:
        skill_name = get_valid_string_input("# Enter karvand's skill name or enter [q] to exit: ")
        if skill_name == "q":
            return skills
        skill_level = get_valid_string_input("# Enter karvand's skill level or enter [q] to exit: ")
        if skill_level == "q": 
            return skills
        skill_score = get_valid_int_input("# Enter karvand's skill score or enter [q] to exit: ")
        if skill_score == -1:
            return skills
        skills.append({
            "name": skill_name,
            "level": skill_level,
            "score": skill_score
        })

def convert_dict_to_string(dictionary: dict, num_indents: int) -> str:
    indents = INDENT_CHARACTER * num_indents
    display_info = "\n" + indents + "{\n"
    for key, value in dictionary.items():
        display_info = f"{display_info}{indents}{INDENT_CHARACTER}"
        display_info += f"\"{key}\": "
        if isinstance(value, str):
            display_info += f"\"{value}\",\n"
        elif isinstance(value, int):
            display_info += f"{value},\n"
    
    display_info += indents + "},\n"
    return display_info

def convert_list_to_string(items: list[dict], num_indents: int) -> str:
    indents = INDENT_CHARACTER * num_indents
    display_info = "\n" + indents + "[\n"
    for item in items:
        display_info += convert_dict_to_string(item, num_indents + 1)
    display_info += indents + "]"
    return display_info

def display_all_karvands(data: dict) -> None:
    num_indents = 1
    indents = INDENT_CHARACTER * num_indents
    display_info = "{\n"
    karvands = data.get("karvands")
    if karvands is None:
        print("There is no data to display.\n")
        return
    for karvand in karvands:
        for key, value in karvand.items():
            display_info += f"{indents}\"{key}\": "
            if isinstance(value, str):
                display_info += f"\"{value}\",\n" 
            elif isinstance(value, int):
                display_info += f"{value},\n"
            elif isinstance(value, dict):
                display_info += convert_dict_to_string(value, num_indents + 1)
            elif isinstance(value, list):
                display_info += convert_list_to_string(value, num_indents + 1)
    display_info += "}"
    print(display_info)

    

def get_karvand_info() -> dict:
    """
    Get kavand info from user
    """
    global ID
    data = {}
    karvand_name = get_valid_string_input("# Enter karvand's full name or enter [q] to exit: ")
    if karvand_name == "q":
        return data
    karvand_email = get_valid_gmail("# Enter karvand's gmail or enter [q] to exit: ")
    if karvand_email == "q":
        return data
    karvand_city = get_valid_string_input("# Enter karvand's city name or enter [q] to exit: ")
    if karvand_city == "q":
        return data
    karvand_education_info = get_karvand_education_info()
    if len(karvand_education_info) == 0:
        return data
    karvand_skills = get_karvand_skill_info()
    if len(karvand_skills) == 0:
        return data
    
    ID += 1
    data["id"] = ID
    data["name"] = karvand_name
    data["email"] = karvand_email
    data["city"] = karvand_city
    data["education"] = karvand_education_info
    data["skills"] = karvand_skills

    return data


    

if __name__ == "__main__":
    create_data_dir()
    create_json_file()
    karvands_info = read_json_file()
    # get_max_id(karvands_info)
    # karvands_info_new = get_karvand_info()
    # karvands_info["karvands"].append(karvands_info_new)
    # update_json_file(karvands_info)
    display_all_karvands(karvands_info)
    print()