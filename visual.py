import pandas as pd
import streamlit as st

df = pd.read_excel("written/written_2.xlsx")
for col in ["Rubric", "Instruction", "Answer"]:
    df[col] = df[col].apply(lambda x: x.replace("\\n", "\n") if isinstance(x, str) else x)

index = st.number_input("ข้อ", min_value=2, max_value=len(df) + 1)
button = st.button("Refresh")
df1 = df.iloc[index - 2, :]
score = df1["Score"]
keyword, rubric = df1["Rubric"].split("เกณฑ์คะแนนเป็นดังนี้")

st.subheader(f"คำถามข้อที่ {index} :")
st.text(df1["Instruction"])
st.text(df1["Question"])

st.subheader("Keyword:")
st.write(keyword.replace("คีย์เวิร์ดเป็นดังนี้", ""))

st.subheader("Rubric:")
st.write(rubric)

st.subheader("ตัวอย่างคำตอบ:")
st.write(df1["Answer"])

st.subheader(f"คะแนน: {score} / 3.0")

st.text_input("คำสั่ง")
st.text_input("คำถาม")
st.text_area("เกณฑ์", placeholder="คีย์เวิร์ด:.....\nการให้คะแนน:......")
