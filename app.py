import streamlit as st
from agents.chatbot_agent import ChatbotAgent

st.set_page_config(page_title="CSV Analysis Chatbot", layout="centered")

st.title("🤖 CSV Analysis Chatbot")

chatbot = ChatbotAgent("output/analysis_report.json")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask something about the dataset...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})

    answer = chatbot.ask(question)

    st.session_state.messages.append({"role": "assistant", "content": answer})

    st.rerun()
