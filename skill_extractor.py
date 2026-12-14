
def extract_skills(resume_text):

    skills_list = [
        "Python",
        "Java",
        "C",
        "C++",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "SQL",
        "MySQL",
        "Machine Learning",
        "Deep Learning",
        "Data Structures",
        "Spring Boot",
        "Git",
        "Pandas"
    ]

    found_skills = []

    resume_text = resume_text.lower()

    for skill in skills_list:
        if skill.lower() in resume_text:
            found_skills.append(skill)

    return found_skills
