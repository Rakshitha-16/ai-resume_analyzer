from transformers import pipeline
import fitz  # PyMuPDF
print("🔥 LOADING UTILS FROM:", __file__)
# ✅ Load model once
model = pipeline("text-generation", model="gpt2")
SKILLS_DB = [
    "python", "django", "flask", "sql", "mysql",
    "mongodb", "javascript", "react", "node",
    "aws", "docker", "kubernetes", "git",
    "rest api", "machine learning", "data analysis"
]


# ✅ PDF extractor (TOP LEVEL — VERY IMPORTANT)
def extract_text_from_pdf(pdf_file):
    text = ""
    pdf_document = fitz.open(stream=pdf_file.read(), filetype="pdf")

    for page in pdf_document:
        text += page.get_text()

    return text

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))   
        
def match_skills(resume_skills, job_desc):
    if not job_desc:
        return resume_skills, []

    job_desc = job_desc.lower()
    job_skills = [skill for skill in SKILLS_DB if skill in job_desc]

    matched = [skill for skill in resume_skills if skill in job_skills]
    missing = [skill for skill in job_skills if skill not in resume_skills]

    return matched, missing   

def calculate_score(matched, missing):
    if not matched and not missing:
        return 50  # neutral

    total = len(matched) + len(missing)
    score = int((len(matched) / total) * 100)

    return score

# ✅ Resume analyzer
def analyze_resume(resume_text, job_desc=None):
    try:
        # 🔹 AI analysis
        prompt = f"Analyze this resume:\n{resume_text}"
        result = model(prompt, max_length=200)
        ai_output = result[0]["generated_text"]

        # 🔹 Skill extraction
        resume_skills = extract_skills(resume_text)

        # 🔹 Matching
        matched, missing = match_skills(resume_skills, job_desc)

        # 🔹 Score
        score = calculate_score(matched, missing)

        # 🔹 Suggestions
        suggestions = []
        if missing:
            suggestions.append(f"Add skills: {', '.join(missing)}")
        if score < 60:
            suggestions.append("Improve resume content and add more relevant projects")

        return {
            "score": score,
            "matched_skills": matched,
            "missing_skills": missing,
            "suggestions": suggestions,
            "analysis": ai_output
        }

    except Exception as e:
        return {"error": str(e)}