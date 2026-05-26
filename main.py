# app.py
# Exam Preparation Strategy Generator
# Run with: streamlit run app.py

import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Exam Preparation Strategy Generator",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Exam Preparation Strategy Generator")

st.write("Generate a personalized study plan for your exams.")



student_name = st.text_input("Enter Student Name")

exam_name = st.text_input("Enter Exam Name")

days_left = st.number_input(
    "Days Left for Exam",
    min_value=1,
    max_value=365,
    value=30
)

study_hours = st.number_input(
    "Daily Study Hours",
    min_value=1,
    max_value=24,
    value=4
)

subjects = st.text_area(
    "Enter Subjects (comma separated)",
    placeholder="Maths, Physics, Chemistry"
)

difficulty = st.selectbox(
    "Difficulty Level",
    ["Easy", "Medium", "Hard"]
)



def generate_strategy(days, hours, subject_list, level):

    strategy = []

    total_subjects = len(subject_list)

    if total_subjects == 0:
        return ["Please enter subjects."]

    hours_per_subject = round(hours / total_subjects, 1)

    # Difficulty based revision
    if level == "Easy":
        revision_days = 3
    elif level == "Medium":
        revision_days = 5
    else:
        revision_days = 7

    strategy.append(f"Study {hours} hours daily.")
    strategy.append(f"Spend around {hours_per_subject} hours per subject.")
    strategy.append(f"Keep last {revision_days} days only for revision.")
    strategy.append("Practice previous year question papers.")
    strategy.append("Take short notes while studying.")
    strategy.append("Revise weak subjects every weekend.")
    strategy.append("Sleep at least 7 hours daily.")
    strategy.append("Take 10 minute breaks after every study session.")

    return strategy



if st.button("Generate Study Plan"):

    subject_list = [s.strip() for s in subjects.split(",") if s.strip()]

    plan = generate_strategy(
        days_left,
        study_hours,
        subject_list,
        difficulty
    )

    st.success("Study Plan Generated Successfully!")

    st.subheader("📅 Preparation Details")

    st.write(f"👤 Student Name: {student_name}")
    st.write(f"📝 Exam Name: {exam_name}")
    st.write(f"📆 Days Left: {days_left}")
    st.write(f"⏰ Study Hours Per Day: {study_hours}")
    st.write(f"📚 Subjects: {', '.join(subject_list)}")
    st.write(f"🔥 Difficulty Level: {difficulty}")

    st.subheader("✅ Recommended Strategy")

    for i, item in enumerate(plan, start=1):
        st.write(f"{i}. {item}")

    st.subheader("📖 Daily Timetable Suggestion")

    for subject in subject_list:
        st.write(f"• Study {subject} for {round(study_hours/len(subject_list),1)} hours")

    st.balloons()



st.markdown("---")
st.caption("Created using Python and Streamlit")
