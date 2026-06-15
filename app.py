import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pdf_generator import create_pdf

# Load trained model
model = joblib.load("student_model.pkl")

st.title("🎓 AI Student Annual Report Generator")

# Inputs
name = st.text_input("Student Name")

attendance = st.number_input("Attendance %", 0, 100, 90)

tamil = st.number_input("Tamil Marks", 0, 100, 80)
english = st.number_input("English Marks", 0, 100, 80)
maths = st.number_input("Maths Marks", 0, 100, 80)
science = st.number_input("Science Marks", 0, 100, 80)
social = st.number_input("Social Marks", 0, 100, 80)

if st.button("Generate Report"):

    if name.strip() == "":
        st.error("Please enter a student name")
    else:

        student = pd.DataFrame([{
            "Attendance": attendance,
            "Tamil": tamil,
            "English": english,
            "Maths": maths,
            "Science": science,
            "Social": social
        }])

        grade = model.predict(student)[0]

        average = (
            tamil + english + maths + science + social
        ) / 5

        subjects = {
            "Tamil": tamil,
            "English": english,
            "Maths": maths,
            "Science": science,
            "Social": social
        }

        strongest = max(subjects, key=subjects.get)
        weakest = min(subjects, key=subjects.get)

        report = f"""
=================================
      ANNUAL STUDENT REPORT
=================================

Student Name : {name}
Class        : VIII-A
Attendance   : {attendance}%

ACADEMIC PERFORMANCE
---------------------------------
Tamil         {tamil}
English       {english}
Maths         {maths}
Science       {science}
Social        {social}

Average Score : {average:.2f}
Predicted Grade : {grade}

Strength : {strongest}
Needs Improvement : {weakest}

Teacher Recommendation:
Continue excellent performance and
focus on improving communication skills.

=================================
"""

        st.subheader("Annual Report")
        st.text(report)

        st.success(
            f"Recommendation: Improve {weakest} while maintaining performance in {strongest}"
        )

        # Chart
        subjects_list = ["Tamil", "English", "Maths", "Science", "Social"]
        marks = [tamil, english, maths, science, social]

        fig, ax = plt.subplots()
        ax.bar(subjects_list, marks)
        ax.set_title("Subject Performance")
        ax.set_ylabel("Marks")

        st.pyplot(fig)

        # PDF
        create_pdf(name, grade, attendance)

        with open(f"{name}_report.pdf", "rb") as pdf_file:
            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_file,
                file_name=f"{name}_report.pdf",
                mime="application/pdf"
            )