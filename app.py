import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
st.set_page_config(page_title="Gemini Chatbot", page_icon="💬")
st.title("🤖 사용자 지정 직업 가이드 챗봇")

# 사이드바: 시스템 프롬프트 입력
with st.sidebar:
    st.header("🧰 직업(시스템 프롬프트)")
    default_role = "예시: 너는 파이썬 개발자야. 코딩 질문에 친절하게 대답해."
    system_prompt = st.text_area("직접 적어주세요", value=default_role, height=120)
    temperature = st.slider("창의성", 0.0, 1.5, 0.7, 0.1)

# 대화 상태
if "messages" not in st.session_state:
    st.session_state.messages = []

# 대화 렌더
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# 입력창
user_input = st.chat_input("메시지를 입력하세요…")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_input,
            config=types.GenerateContentConfig(
                temperature=temperature,
                system_instruction=system_prompt,  # 사용자가 적은 '직업'을 시스템 프롬프트로
            ),
        )
        answer = getattr(resp, "text", "") or "(빈 응답)"
    except Exception as e:
        answer = f"오류: {e}"

    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)
