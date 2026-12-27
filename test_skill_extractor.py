from modules.skill_extractor import load_skill_database, extract_skills
from modules.pdf_parser import extract_text_from_pdf
skill_database = load_skill_database("data/skills_database.json")

resume_text = extract_text_from_pdf("sample_resume.pdf")

detected_skills= extract_skills(resume_text , skill_database)

print(detected_skills)