import streamlit as st
import PyPDF2

st.title("🤖 AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("Resume uploaded successfully!")

    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    resume_text = ""

    for page in pdf_reader.pages:
        resume_text += page.extract_text() or ""

    st.write("File Name:", uploaded_file.name)

    st.subheader("Resume Text")
    st.write(resume_text)

    st.subheader("Analysis Result")

    score = 0

if "python" in resume_text.lower():
    score += 20
if "java" in resume_text.lower():
    score += 20
if "sql" in resume_text.lower():
    score += 20
if "project" in resume_text.lower():
    score += 20
if "internship" in resume_text.lower():
    score += 20

st.write(f"Resume Score: {score}/100")

   st.write(f"Resume Score: {score}/100")

st.write("Skills Found:")
st.write("- Python")
st.write("- Java")
st.write("- SQL")

st.write("Suggestions:")
st.write("- Add more projects")
st.write("- Mention internships")
st.write("- Improve technical skills section")

    st.write("Suggestions:")
    st.write("- Add more projects")
    st.write("- Mention internships")
    st.write("- Improve technical skills section")
    st.write("Missing Skills:")
st.write("- Data Structures")
st.write("- Machine Learning")

st.write("Resume Strengths:")
st.write("- Good technical skills")
st.write("- Clear career objective")