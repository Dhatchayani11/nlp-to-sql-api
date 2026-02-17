# 🚀 Groq AI Text-to-SQL

An AI-powered application that converts natural language questions into SQL queries and executes them on a SQLite database.

Built using **Groq LLM + Streamlit + SQLite**.

---

## 🧠 Overview

This application allows users to:

- Ask questions in plain English
- Automatically generate SQL queries using a Groq LLM
- Validate SQL queries for safety
- Execute the query on a local SQLite database
- Display results in a clean web interface

### Example

**Input**
Show top 2 highest salary employees

**System Flow**

1. Generate SQL using Groq
2. Validate SQL (SELECT only)
3. Execute query on SQLite
4. Display results in table format

---

## 🛠 Tech Stack

- Python
- Streamlit
- Groq API (LLM)
- SQLite
- python-dotenv

---

## 🔐 Features

- Natural Language → SQL conversion
- Secure SQL validation (SELECT-only enforcement)
- SQLite database execution
- Clean Streamlit UI
- Deterministic query generation (temperature = 0)
- Error handling

---

## ⚙️ Setup & Run

### 1️⃣ Create Virtual Environment

python -m venv venv
venv\Scripts\activate

---

### 2️⃣ Install Dependencies

pip install streamlit groq python-dotenv

---

### 3️⃣ Add Groq API Key

Create a `.env` file in the root directory:

GROQ_API_KEY=your_api_key_here

---

### 4️⃣ Run Application

streamlit run app.py

Open browser:

http://localhost:8501

---

## 🧪 Sample Questions

- Show all employees
- Show highest salary employee
- Show employees in Engineering
- What is the average salary?
- Show top 2 highest salary employees

---

## 🔒 Security Layer

The system blocks dangerous queries such as:

- DELETE
- UPDATE
- INSERT
- DROP
- ALTER

Only SELECT queries are allowed.

---

## 🎯 Learning Outcomes

- Prompt engineering for SQL generation
- AI integration with databases
- SQL validation techniques
- Handling unpredictable LLM outputs
- Building AI web applications with Streamlit

📜 License

This project is for educational and portfolio purposes.
