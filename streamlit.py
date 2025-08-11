# streamlit_app.py
import streamlit as st
from bot.smart_chatbot import run_your_bot


st.set_page_config(page_title="Smart Chatbot", layout="centered")
st.title("Idea Gen Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# render history
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])


# input -> reply 
prompt = st.chat_input("Type your message...", key="chat_input_main")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = run_your_bot(prompt)
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})