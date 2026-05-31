import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# 사이드바: 환경변수 폴백과 사용자 입력 허용
with st.sidebar:
    env_key = os.getenv("OPENAI_API_KEY")
    # 세션에 저장된 키가 있으면 그 값을 기본으로, 없으면 환경변수를 기본값으로 사용
    default_key = st.session_state.get("openai_api_key", env_key or "")
    openai_api_key_input = st.text_input("OpenAI API Key", value=default_key, type="password", key="chatbot_api_key")
    if openai_api_key_input:
        st.session_state["openai_api_key"] = openai_api_key_input

    st.markdown("[Get an OpenAI API key](https://platform.openai.com/account/api-keys)")
    st.markdown("[View the source code](https://github.com/streamlit/llm-examples/blob/main/Chatbot.py)")
    st.markdown("[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/streamlit/llm-examples?quickstart=1)")

st.title("💬 Chatbot")

# 세션 메시지 초기화
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "How can I help you?"}]

# 대화 기록 출력
for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).write(msg["content"])

# 사용자 입력 처리
if prompt := st.chat_input():
    # 우선 세션에 저장된 키, 없으면 환경변수 사용
    openai_api_key = st.session_state.get("openai_api_key") or os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        st.info("Please add your OpenAI API key in the sidebar to continue.")
        st.stop()

    client = OpenAI(api_key=openai_api_key)
    st.session_state["messages"].append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    response = client.chat.completions.create(model="gpt-4o", messages=st.session_state["messages"]) 
    msg = response.choices[0].message.content

    st.session_state["messages"].append({"role": "assistant", "content": msg})
    st.chat_message("assistant").write(msg)