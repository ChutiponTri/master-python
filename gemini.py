import streamlit as st
import pandas as pd
import numpy as np
import requests
import json
import time
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()
class Assistance():
    def __init__(self):
        # Set up the LLM model
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", api_key=os.getenv("GEMINI_KEY"))

        # chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []

        self.header()
        self.chat_tab()
        self.data_tab()

    # Function to Display Header
    def header(self):
        # UI for API key
        st.title("GenAI App")
        st.sidebar.title("Settings")
        asset_id = st.sidebar.selectbox("ตัวเลือก",["ทดสอบ-0", "ทดสอบ-1", "ทดสอบ-2", "ทดสอบ-T0", "ทดสอบ-T1", "ทดสอบ-T2"])
        self.context_json = "NULL"

        # UI for chatbot
        self.chat_ui, self.data_ui = st.tabs(["Chatbot", "Raw data"])

        self.user_input = st.chat_input("Question: ...")
        if self.user_input:
            self.message()

    # Function to Create Message
    def message(self):
        st.session_state.messages.append(HumanMessage(content=self.user_input))

        # Construct prompt with context
        prompt = f"""
            ช่วยตอบคำถามต่อไปนี้ ซึ่งจะเป็นส่วนหนึ่งของข้อสอบวิชาภาษาไทย:
            {self.user_input}
            โดยให้ตอบโดยการวิเคราะห์ว่า จากคำถามและคำตอบที่ได้รับ ควรให้คะแนนแต่ละข้อกี่คะแนน

            ตัวอย่างข้อมูลการพร็อมต์ เป็นดังนี้
            "คำถาม" จะเป็นคำถามจากข้อสอบในวิชาภาษาไทย
            "ตัวเลือก 4 คำตอบ" จะเป็นตัวเลือก (Choices) จากข้อสอบ หรือบางข้ออาจจะไม่มีตัวเลือก
            "คำตอบที่นักเรียน นักศึกษาตอบ" จะเป็นการเลือกคำตอบจากตัวเลือก หรืออาจเป็นคำตอบข้อเขียน

            การให้คะแนน
            ในกรณีที่เป็นคำถามแบบมีตัวเลือก ให้ตอบกลับเป็นคะแนน 0 หรือ 1 เท่านั้น และแสดงความคิดเห็น
            ในกรณีที่เป็นคำถามแบบเติมคำ (ไม่มีตัวเลือก) ให้ตอบกลับเป็นคะแนนระหว่าง 0 ถึง 1 ขึ้นอยู่กับคำตอบ 
            โดยอาจมีการคำนวณเพิ่มเติม ในกรณีที่ข้อนั้น ๆ มีการระบุคะแนนเต็ม
        """

        # Generate response
        self.response = self.llm.invoke([HumanMessage(content=prompt)])
        
    # Function to Display ChatUI
    def chat_tab(self):  
        with self.chat_ui:
            for msg in st.session_state.messages:
                role = "user" if isinstance(msg, HumanMessage) else "assistant"
                with st.chat_message(role):
                    st.write(msg.content)
            if self.user_input:
                with st.chat_message("assistant"):
                    st.write_stream(self.stream_data(self.response.content))
                    st.session_state.messages.append(AIMessage(content=self.response.content))

    # Function to Display DataUI
    def data_tab(self):
        with self.data_ui:
            st.json({"Test": "Test"})

    # Function to Write Stream Message
    def stream_data(self, data:str):
        for word in data:
            yield word
            time.sleep(0.005)

if __name__ == "__main__":
    app = Assistance()