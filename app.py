import streamlit as st

st.title("Student performanace prediction")
st.write("Welcome to my first AI/ML project!")

name = st.text_input("Enter student name")
study_hours = st.number_input("Daily study hours",min_value=0.0, max_value=100.0)

if st.button("Submit")
   st.success(f"Student:{name}")
   st.write(f"name hours:{study_hours}")
