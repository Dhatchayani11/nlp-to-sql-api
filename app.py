import streamlit as st
import sqlite3
from database import init_db
from llm_service import generate_sql
from sql_validator import validate_sql

# Initialize DB
init_db()

st.title("🚀 Groq AI Text-to-SQL")

question = st.text_input("Ask your database question:")

if st.button("Generate Answer") and question:

    try:
        with st.spinner("Generating SQL..."):
            sql = generate_sql(question)

        validate_sql(sql)

        conn = sqlite3.connect("company.db")
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute(sql)
        rows = cursor.fetchall()

        result = [dict(row) for row in rows]

        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        st.subheader("Query Result")
        st.table(result)

    except Exception as e:
        st.error(str(e))
