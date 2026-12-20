import os
import streamlit as st
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY") or st.secrets["GROQ_API_KEY"])

TECH_ROLES = [
    "Python Developer",
    "Java Developer",
    "Full Stack Developer",
    "Frontend Developer",
    "Backend Developer",
    "Software Engineer",
    "Data Analyst",
    "Business Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "AI Engineer",
    "Data Engineer",
    "DevOps Engineer",
    "Cloud Engineer",
    "QA / Test Engineer",
    "Cybersecurity Analyst",
    "Power BI Developer",
    "SQL Developer",
    "Android Developer",
]

NON_TECH_ROLES = [
    "HR Executive",
    "Recruiter",
    "Sales Executive",
    "Marketing Executive",
    "Digital Marketing Specialist",
    "Customer Support Executive",
    "Operations Executive",
    "Project Manager",
    "Product Manager",
    "Content Writer",
    "Accountant",
    "Finance Analyst",
    "Business Development Executive",
    "Administrative Assistant",
]

st.title("AI Interview Coach")

role_type = st.radio("Role type", ["Technical", "Non-technical"], horizontal=True)

if role_type == "Technical":
    role = st.selectbox("Job role", TECH_ROLES)
else:
    role = st.selectbox("Job role", NON_TECH_ROLES)

difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
experience = st.selectbox(
    "Experience", ["0-1 years (Fresher)", "2-3 years", "4-5 years"]
)
num = st.slider("Number of questions", 1, 10, 5)

if st.button("Generate questions"):
    if role_type == "Technical":
        focus = "Ask technical questions on coding, concepts, tools, and problem solving."
    else:
        focus = "Ask non-technical questions on communication, situations, behaviour, and role knowledge."

    prompt = (
        f"Give {num} {difficulty} level interview questions with short sample answers "
        f"for a {role} with {experience} experience. {focus}"
    )

    with st.spinner("Generating..."):
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
        )
    st.write(response.choices[0].message.content)