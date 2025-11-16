import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_URL = "http://localhost:8000"
st.title("Student score dashboard")

# Fetching the student data
res = requests.get(f"{API_URL}/students").json()
students = res["data"]
df = pd.DataFrame(students)
st.subheader("Student Scores")
st.dataframe(df)

# Calculated averages fetching
avg_res = requests.get(f"{API_URL}/students/average").json()
avg_df = pd.DataFrame(avg_res["averages"])
st.subheader("Average Scores")
st.dataframe(avg_df)

# Barchart visuvalization in streamlit where you can add the students also
st.subheader("Score Visualization")
plt.figure(figsize=(8, 5))
plt.bar(avg_df["name"], avg_df["average"])
st.pyplot(plt)
st.subheader("Add New Student")

with st.form("add_student_form"):
    name = st.text_input("Name")
    math = st.number_input("Math Score", min_value=0, max_value=100)
    science = st.number_input("Science Score", min_value=0, max_value=100)
    english = st.number_input("English Score", min_value=0, max_value=100)
    submitted = st.form_submit_button("Add Student")
    if submitted:
        new_student = {"name": name,"math": math,"science": science,"english": english
        }
        res = requests.post(f"{API_URL}/students", json=new_student)
        if res.status_code == 200:
            st.success("Student added successfully!")
        else:
            st.error("Failed to add student error")