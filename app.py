import streamlit as st
from groq__api import generate_sql_query
from prompts import create_prompt
from database import save_history

st.set_page_config(
    page_title="AI SQL Query Generator",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI SQL Query Generator")
st.subheader("Generate MySQL Queries using Groq AI")

prompt_type = st.selectbox(
    "Select Prompt Type",
    ["Zero Shot", "One Shot", "Few Shot"]
)

user_question = st.text_area(
    "Enter your SQL Requirement",
    placeholder="Example: Show the top 5 employees with the highest salary."
)

if st.button("Generate SQL Query"):

    if not user_question.strip():
        st.warning("Please enter your question.")

    else:
        prompt = create_prompt(prompt_type, user_question)

        with st.spinner("Generating SQL..."):
            generated_sql = generate_sql_query(prompt)

            save_history(user_question, generated_sql)

        st.success("SQL Query Generated Successfully!")

        st.subheader("Generated SQL Query")
        st.code(generated_sql, language="sql")