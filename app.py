import streamlit as st
from analyzer import extract_text_from_pdf, analyze_resume

# Page configuration
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 AI-Powered Resume Analyzer & Job Matcher")
st.write("Upload your resume (PDF) and paste a job description to see how well you match!")

# Two-column layout for clean UI
col1, col2 = st.columns(2)

with col1:git 
    uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

with col2:
    job_description = st.text_area("Paste the Job Description here", height=200, placeholder="e.g., Looking for a Python developer with experience in SQL, Git, and Machine Learning...")

# Analyze button
if st.button("Analyze Match", type="primary"):
    if uploaded_file is not None and job_description.strip() != "":
        with st.spinner("Analyzing your resume..."):
            # 1. Extract text from PDF
            resume_text = extract_text_from_pdf(uploaded_file)
            
            # 2. Run our analyzer logic
            results = analyze_resume(resume_text, job_description)
            score = results["score"]
            matching = results["matching_skills"]
            missing = results["missing_skills"]
            
            st.divider()
            st.subheader(f"📊 Overall Match Score: {score}%")
            st.progress(int(min(score, 100)))
            
            if score >= 70:
                st.success("Great match! Your resume aligns well with this job description.")
            elif score >= 40:
                st.warning("Decent match, but adding a few missing keywords could boost your chances.")
            else:
                st.error("Low match. Consider tailoring your resume specifically for this role.")
            
            # Show matching vs missing skills side by side
            res_col1, res_col2 = st.columns(2)
            
            with res_col1:
                st.subheader("✅ Matching Skills")
                if matching:
                    for skill in matching:
                        st.markdown(f"- **{skill.title()}**")
                else:
                    st.write("No direct skill matches found from the database.")
                    
            with res_col2:
                st.subheader("⚠️ Missing Skills to Consider")
                if missing:
                    for skill in missing:
                        st.markdown(f"- **{skill.title()}**")
                else:
                    st.write("Awesome! You have all the key skills listed in the job description.")
    else:
        st.warning("Please upload a PDF resume AND paste a job description first.")