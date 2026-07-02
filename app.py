import os
import json

DATA_DIR = "data"
KARVANDS_JSON_FILE_NAME = "karvands.json"
REPORT_JSON_FILE_NAME = "report.json"
ID = 0
INDENT_CHARACTER = "  "

INITIAL_DATA = {
            "bootcamp": {
                "title": "Karvand Python",
                "year": 2026
            },
            "karvands": []
}

def create_data_dir() -> None:
    """
    Create data dir if it doesn't exist
    """
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def check_json_file_exists(dir_name: str, file_name: str) -> bool:
    """
    Check if the JSON file exists    
    """
    return os.path.exists(os.path.join(dir_name, file_name))

def create_json_file(data: dict, dir_name: str, file_name: str) -> None:
    """
    Create JSON file if it doesn't exist
    """
    if not check_json_file_exists(dir_name, file_name):
        with open(os.path.join(dir_name, file_name), "w") as f:
            json.dump(data, f, indent=4)

def update_json_file(data: dict, dir_name: str, file_name: str) -> None:
    """
    Update info in json file
    """
    if check_json_file_exists(dir_name, file_name):
        with open(os.path.join(dir_name, file_name), "w") as f:
            json.dump(data, f, indent=4)

def read_json_file(dir_name: str, file_name: str) -> dict:
    """
    Read json file if it exists
    """
    if check_json_file_exists(dir_name, file_name):
        with open(os.path.join(DATA_DIR, KARVANDS_JSON_FILE_NAME), "r") as f:
            return json.load(f)
    return INITIAL_DATA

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

def display_all_karvands(karvands: list[dict]) -> None:
    num_indents = 1
    indents = INDENT_CHARACTER * num_indents
    display_info = "{\n"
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

def search_karvand_by_id(karvands: list[dict], id: int) -> dict:
    """
    Search karvand by id
    """
    for karvand in karvands:
        karvand_id = karvand.get('id')
        if karvand_id is not None:
            if karvand_id == id:
                return karvand
    return dict()

def search_karvand_by_skill(karvands: list[dict], skill_name: str) ->list[dict]:
    """
    Search karvand by skill
    """
    karvands_with_given_skill = list()
    for karvand in karvands:
        skills = karvand.get("skills")
        if isinstance(skills, list):
            for skill in skills:
                sn = skill.get("name")
                if (sn is not None) and (sn == skill_name):
                    karvands_with_given_skill.append(karvand)
    return karvands_with_given_skill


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

def edit_karvand_name(karvand: dict) -> dict:
    karvand_name = karvand.get("name")
    karvand_name = get_valid_string_input(f"Karvand name is {karvand_name}\n"
                                          "If you want to change add new name or enter [q] to skip\n"
                                          "# ")
    if karvand_name != "q":
        karvand["name"] = karvand_name
    return karvand

def edit_karvand_gmail(karvand: dict) -> dict:
    karvand_gmail = karvand.get("email")
    karvand_gmail = get_valid_gmail(f"Karvand gmail is {karvand_gmail}"
                                          "If you want to change add new gmail or enter [q] to skip\n"
                                          "# ")
    if karvand_gmail != "q":
        karvand["email"] = karvand_gmail
    return karvand

def edit_karvand_city(karvand: dict) -> dict:
    karvand_city = karvand.get("city")
    karvand_city = get_valid_string_input(f"Karvand city is {karvand_city}\n"
                                          "If you want to change add new city or enter [q] to skip\n"
                                          "# ")
    if karvand_city != "q":
        karvand["city"] = karvand_city
    return karvand

def edit_karvand_education(karvand: dict) -> dict:
    karvand_education = karvand.get("education")
    karvand_edu_degree = karvand_education.get("degree")
    karvand_edu_degree = get_valid_string_input(f"Karvand education degree is {karvand_edu_degree}\n"
                                          "If you want to change add new education degree or enter [q] to skip\n"
                                          "# ")
    if karvand_edu_degree != "q":
        karvand_education["degree"] = karvand_education
    karvand_edu_field = karvand_education.get("field")
    karvand_edu_field = get_valid_string_input(f"Karvand education field is {karvand_edu_field}\n"
                                          "If you want to change add new education field or enter [q] to skip\n"
                                          "# ")
    if karvand_edu_field != "q":
        karvand_education["field"] = karvand_edu_field
    return karvand

def edit_skill(skill: dict, key: str, value_type) -> dict:
    value = skill.get(key)
    msg = f"Karvand skill {key} is {value}\n"\
          f"Enter [e] if you want to edit\n"\
          "or enter [q] to skip\n"\
          "# "
    command = get_valid_string_input(msg)
    if command == "q":
        return skill
    
    msg = "Enter new value to edit\n# "
    if isinstance(value, str):
        value = get_valid_string_input(msg)
    elif isinstance(value, int):
        value = get_valid_int_input(msg)
    skill[key] = value
    return skill
    


def edit_karvand_skills(karvand: dict) -> dict:
    skills: list[dict]
    skills = karvand.get("skills")
    new_skills = []
    for skill in skills:
        skill_name = skill.get("name")
        command = get_valid_string_input(f"Enter [d] if you want delete {skill_name}\n"
                                         "or enter any other key to continue editting\n# ")
        if command == "d":
            continue
        skill = edit_skill(skill, "name", str)
        skill = edit_skill(skill, "level", str)
        skill = edit_skill(skill, "score", int)
        new_skills.append(skill)
    karvand["skills"] = new_skills
    return karvand



def edit_karvand(karvand: dict) -> None:
    karvand = edit_karvand_name(karvand)
    karvand = edit_karvand_gmail(karvand)
    karvand = edit_karvand_city(karvand)
    karvand = edit_karvand_education(karvand)
    karvand = edit_karvand_skills(karvand)

def get_all_skills(karvands: list[dict]) -> dict:
    """
    Return a dictionary of all skills and number of Karvands who has them
    """
    skill_dict = dict()

    for karvand in karvands:
        karvand: dict[str, object]
        for skill in karvand.get("skills"):
            if skill["name"] in skill_dict:
                skill_dict[skill["name"]]["count"] += 1
                skill_dict[skill["name"]]["score"] += skill["score"]
            else:
                skill_dict[skill["name"]] = {"count": 1, "score": skill["score"] }
    return skill_dict


def get_city_names(karvands: list[dict]) -> set:
    cities = set()
    for karvand in karvands:
        city = karvand.get("city")
        if city is not None:
            cities.add(city)    
    return cities

def create_report(karvands: list[dict]) -> str:
    """
    Print a report of dataset
    """
    all_skills = get_all_skills(karvands)
    cities = get_city_names(karvands)
    report_dict = {}
    report_dict["total_karvands"] = len(karvands)
    report_dict["total_skills"] = len(all_skills)
    report_dict["city"] = list()
    report_dict["unqiue_skills"] = list()
    report = "{\n"
    report += f"{INDENT_CHARACTER}\"total_karvands\": {len(karvands)},\n"
    report += f"{INDENT_CHARACTER}\"total_skills\": {len(all_skills)}\n"
    for skill, count_score in all_skills.items():
        report_dict[f"average_{skill}_score"] = count_score['score'] / count_score['count']
        report += f"{INDENT_CHARACTER}\"average_{skill}_score\": {count_score['score'] / count_score['count']}\n"
    report += f"{INDENT_CHARACTER}\"cities\": ["
    for city in cities:
        report_dict["city"].append(city)
        report += f"\"{city}\","
    report = report[:-1] 
    report += "],\n"
    report += f"{INDENT_CHARACTER}\"unqiue_skills\": ["
    for skill in all_skills.keys():
        report_dict["unqiue_skills"].append(skill)
        report += f"\"{skill}\","
    report = report[:-1]
    report += "]\n}"
    
    with open(os.path.join(DATA_DIR, REPORT_JSON_FILE_NAME), "w") as f:
            json.dump(report_dict, f, indent=4)

    return report

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    

def main() -> None:
    create_data_dir()
    create_json_file(INITIAL_DATA, DATA_DIR, KARVANDS_JSON_FILE_NAME)
    karvands_info = read_json_file(DATA_DIR, KARVANDS_JSON_FILE_NAME)
    get_max_id(karvands_info)

    while True:
        print("Enter [q] every time you want to exit\n\n")
        command = get_valid_string_input(
            "Enter [a] to add new 'Karvand'\n"
            "Enter [se] to search a 'Karvand'\n"
            "Enter [d] to display all 'Karvands' info\n"
            "Enter [e] to edit 'Karvand' info\n"
            "Enter [re] to create report'\n"
            "Enter [q] to  quit\n"
            "#: ")
        if command == "a":
            karvands_info_new = get_karvand_info()
            if len(karvands_info_new) > 0:
                karvands_info["karvands"].append(karvands_info_new)
            update_json_file(karvands_info, DATA_DIR, KARVANDS_JSON_FILE_NAME)
        elif command == "d":
            display_all_karvands(karvands_info['karvands'])
        elif command == "se":
            command = get_valid_string_input(
                            "Enter [id] to search 'Karvand' by id\n"
                            "Enter [sk] to search 'Karvand' by skill\n"
                            "# ")
            if command == "id":
                user_id = get_valid_int_input("Enter 'Karvand's id\n# ")
                karvand = search_karvand_by_id(karvands_info["karvands"], user_id)
                if len(karvand) == 0:
                    print(f"No karvand found by id={id}")
                else:
                    display_all_karvands([karvand])
            elif command == "sk":
                skill_name = get_valid_string_input("Enter 'Karvand's skill name\n# ")
                karvands_list = search_karvand_by_skill(karvands_info["karvands"], skill_name)
                if len(karvands_list) == 0:
                    print(f"No karvand found by skill={skill_name}")
                else:
                    display_all_karvands(karvands_list)
        elif command == "e":
            karvand_id = get_valid_int_input("Enter id of 'Karvand'\n# ")
            karvand = search_karvand_by_id(karvands_info["karvands"], karvand_id)
            if len(karvand):
                karvand = edit_karvand(karvand)
        elif command == "re":
            print(create_report(karvands_info["karvands"]))
        elif command == "q":
            break
        
        input("Enter any key to continue... ")
        clear_screen()
        

    

if __name__ == "__main__":
    main()