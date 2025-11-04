import streamlit as st
import openai
import time

# Configure OpenAI client to use vLLM server
openai.api_base = "https://api.aieat.or.th/v1"
openai.api_key = "dummy"  # vLLM doesn't require a real API key

def api_request(prompt):
    prompt = f"<|im_start|>system\nคุณคือผู้ช่วยตอบคำถามที่ฉลาดและซื่อสัตย์<|im_end|>\n<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n"
    try:
        # Model = '.' = OpenThaiGPT 1.5 72b
        response = openai.Completion.create(
            model=".",  # Specify the model you're using with vLLM
            prompt=prompt,
            max_tokens=512,
            temperature=0.7,
            top_p=0.8,
            top_k=40,
            stop=["<|im_end|>"]
        )
        return response.choices[0].text
    except Exception as e:
        st.error(f"Error: {e}")
        return "ขออภัย ระบบไม่สามารถตอบคำถามของคุณได้ในขณะนี้"

def stream_data(result):
    for chunk in result:
        yield chunk
        time.sleep(0.005)

st.subheader("ยินดีต้อนรับ สามารถพิมพ์คำถามได้เลย", divider="rainbow")
prompt = st.chat_input("prompt")

if "messages" not in st.session_state:
    st.session_state.messages = {}

for msg, output in st.session_state.messages.items():
    st.chat_message("user").write(msg)
    st.chat_message("assistant").write(output)

if prompt:
    result = api_request(prompt)
    st.write_stream(stream_data(result))
    st.session_state.messages[prompt] = result
