import re

skills_db = ["python","sql","machine learning","aws","docker","flask","react"]

def extract_skills(text):
    found = []
    for skill in skills_db:
        if skill in text.lower():
            found.append(skill)
    return found

def extract_experience(text):
    years = re.findall(r'(\d+)\s+years', text.lower())
    return int(years[0]) if years else 0