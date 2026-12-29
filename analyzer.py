import re
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# A starter list of common tech & professional skills to check for.
# You can easily add more skills to this list anytime!
SKILLS_DB = [
    "python", "java", "c++", "sql", "javascript", "html", "css", "react",
    "node.js", "django", "flask", "fastapi", "streamlit", "pandas", "numpy",
    "scikit-learn", "tensorflow", "pytorch", "machine learning", "deep learning",
    "data analysis", "data visualization", "power bi", "tableau", "excel",
    "git", "github", "docker", "aws", "azure", "linux", "rest api",
    "communication", "problem solving", "teamwork", "agile"
]

def extract_text_from_pdf(pdf_file):
    """Reads an uploaded PDF file and returns all its text."""
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + " "
    return text

def clean_text(text):
    """Lowercases text and removes special characters/extra spaces."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s\+\#]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_skills(text):
    """Checks which skills from SKILLS_DB appear in the given text."""
    cleaned = clean_text(text)
    found_skills = set()
    for skill in SKILLS_DB:
        # Use word boundaries so 'java' doesn't accidentally match 'javascript'
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, cleaned):
            found_skills.add(skill)
    return found_skills

def calculate_match_score(resume_text, job_description):
    """Calculates how similar the resume is to the job description (0 to 100%)."""
    documents = [clean_text(resume_text), clean_text(job_description)]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(documents)
    
    # Cosine similarity returns a matrix; [0][1] is the similarity between doc 0 and doc 1
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(similarity * 100, 2)

def analyze_resume(resume_text, job_description):
    """Main function that brings everything together."""
    score = calculate_match_score(resume_text, job_description)
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)
    
    matching_skills = sorted(list(resume_skills.intersection(jd_skills)))
    missing_skills = sorted(list(jd_skills - resume_skills))
    
    return {
        "score": score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills
    }