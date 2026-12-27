import re
import json 

def load_skill_database(file_path):
    with open(file_path ,"r") as file:
        skill_database = json.load(file)

    return skill_database   


def extract_skills(resume_text, skill_database):
    if not isinstance(resume_text, str):
     return []
    skills = []

    for category in skill_database.values():
        for skill in category:
            pattern = r"(?<![A-Za-z0-9_])" + re.escape(skill) + r"(?![A-Za-z0-9_+#])"

            if re.search(pattern, resume_text, re.IGNORECASE):
             skills.append(skill)

    return skills