# Resume Match Engine (AWS Project)

## 📌 Project Overview
This project is a simple Resume Match Engine that compares a job description with a candidate's resume and calculates a match score based on required skills.

It helps recruiters quickly evaluate candidate fit and identify missing skills.

---

## 🚀 AWS Services Used
- AWS Lambda → backend logic for matching skills
- Amazon API Gateway → expose Lambda as REST API
- Amazon S3 → host the frontend webpage

---

## 🧠 How It Works
1. User enters job description and resume on the webpage
2. Frontend sends request to API Gateway
3. Lambda processes the text and extracts skills
4. System returns:
   - Match score (%)
   - Matched skills
   - Missing skills

---

## 💼 Business Use Case
Recruiters and hiring managers can use this tool to:
- Quickly screen resumes
- Identify skill gaps
- Improve hiring efficiency

---

## 🖥️ Demo
https://youtu.be/o3al7OA6nzc

---

## 📂 Project Structure
- lambda/ → backend code
- frontend/ → simple UI
- templates/ → infrastructure (optional)

---

## ⚠️ Notes
- No API keys or sensitive data are included
