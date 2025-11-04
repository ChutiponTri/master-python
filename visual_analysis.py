import streamlit as st
import pandas as pd
import sqlite3
import re

def get_db_connection():
    return sqlite3.connect("database/error_analysis.db")

def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS current (
            id INTEGER PRIMARY KEY,
            number INTEGER NOT NULL,
            mode TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def update_value(number, mode):
    conn = get_db_connection()
    conn.execute("INSERT OR REPLACE INTO current (id, number, mode) VALUES (1, ?, ?)", (number, mode))
    conn.commit()
    conn.close()

def get_value():
    conn = get_db_connection()
    cursor = conn.execute("SELECT number, mode FROM current WHERE id = 1")
    data = cursor.fetchone()
    conn.close()
    return data

create_table()

# โหลดค่าจากฐานข้อมูลแค่รอบแรก
if "number" not in st.session_state or "mode" not in st.session_state:
    value = get_value()
    st.session_state.number = value[0] if value else 1
    st.session_state.mode = value[1] if value else "Please Select File"

st.set_page_config(page_title="Eval")
st.header("Welcome to Checking", divider="rainbow")
col1, col2 = st.columns(2)
modes = ["Please Select File", "Written_with_Rubric", "Written_without_Rubric", "testset_teacher"]

choice = col1.selectbox("Excel Files", modes, index=modes.index(st.session_state.mode), key="mode")

st.html("""
    <style>
        h3 {
            margin-top: 4px !important;
            margin-bottom: 4px !important;
        }
    </style>
""")

if choice != "Please Select File":
    df = pd.read_excel(f"written/{choice.lower()}.xlsx")
    df.index += 1
    max_index = len(df)

    # Number input ควบคุมด้วย session_state
    col2.number_input("Number", 1, max_index, key="number", on_change=update_value,
                    args=(st.session_state.number, st.session_state.mode))

    # แสดงข้อมูลตาม index
    num = st.session_state.number

    instruction = df.loc[num, "Instruction"].replace("\\n", "<br />")
    question = df.loc[num, "Question"]
    rubric = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", df.loc[num, "Rubric"]) if choice in ["Written_with_Rubric", "testset_teacher"] else None
    answer = df.loc[num, "Answer"]
    score = df.loc[num, "Score"]
    explain = df.loc[num, "Explanation"]
    source = df.loc[num, "Source"]

    st.html(f"<h3>คำสั่ง:</h3><p>{instruction}</p>")
    st.html(f"<h3>คำถาม:</h3><p>{question}</p>")
    if rubric:
        rubric = rubric.replace("\\n", "<br />")
        st.html(f"<h3>เกณฑ์การให้คะแนน:</h3><p>{rubric}</p>")
    st.html(f"<h3>คำตอบของนักเรียน:</h3><p>{answer}</p>")
    st.html(f"<h3>คะแนนที่ได้: <span style='text-decoration: underline;'>{score}</span></h3>")
    st.html(f"<h3>คำอธิบาย:</h3><p>{explain}</p>")
    st.html(f"<h3>แหล่งที่มา: {source.capitalize()}</h3>")

else:
    st.write("Select an Excel File to Begin Visualization")
