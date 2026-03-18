skills = ["python", "sql", "excel", "tableau", "aws"]

def extract_skills(text):
    text = text.lower()
    found = []

    for skill in skills:
        if skill in text:
            found.append(skill)

    return found


def match_score(jd, resume):

    jd_skills = extract_skills(jd)
    resume_skills = extract_skills(resume)

    matched = list(set(jd_skills) & set(resume_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    if len(jd_skills) == 0:
        score = 0
    else:
        score = len(matched) / len(jd_skills) * 100

    return {
        "score": round(score,2),
        "matched_skills": matched,
        "missing_skills": missing
    }


# test example
if __name__ == "__main__":

    jd = "Looking for Data Analyst with SQL Python Tableau"
    resume = "Python SQL Excel"

    result = match_score(jd, resume)

    print(result)