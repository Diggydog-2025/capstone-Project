import json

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


def lambda_handler(event, context):

    try:
        body = json.loads(event.get("body", "{}"))
    except:
        body = event

    jd = body.get("job_description", "")
    resume = body.get("resume", "")

    result = match_score(jd, resume)

    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }