"""Streamlit chat UI for Bring Books to Life.

Run:  streamlit run app.py
Needs GROQ_API_KEY in the environment / .env (free Groq key).
"""
import os

import streamlit as st

from agent import BookChat
from personas import PERSONAS, DEFAULT

st.set_page_config(page_title="Bring Books to Life", page_icon="🎭", layout="centered")
st.title("🎭 Bring Books to Life")
st.caption("Chat with a character from a book. They stay in character, answer from the text, and remember you.")

with st.sidebar:
    key = st.selectbox("Character", list(PERSONAS), format_func=lambda k: PERSONAS[k].name,
                       index=list(PERSONAS).index(DEFAULT))
    persona = PERSONAS[key]
    uploaded = st.file_uploader(
        "Upload a source (.txt) to ground this character's answers",
        type=["txt"],
    )
    if st.button("Start / reset conversation", type="primary"):
        if uploaded:
            src = uploaded.read().decode("utf-8", "ignore")
            st.session_state.chat = BookChat(key, source_text=src)
            st.session_state.history = []
        elif not os.path.isfile(persona.source_path):
            st.error(f"Upload a source text for {persona.name} before starting this chat.")
        else:
            st.session_state.chat = BookChat(key)
            st.session_state.history = []

if "chat" not in st.session_state:
    default_persona = PERSONAS[DEFAULT]
    if os.path.isfile(default_persona.source_path):
        st.session_state.chat = BookChat(DEFAULT)
        st.session_state.history = []
    else:
        st.info(f"Upload a source text to start chatting with {default_persona.name}.")

if "chat" in st.session_state:
    for role, text in st.session_state.history:
        st.chat_message(role).write(text)

if "chat" in st.session_state and (prompt := st.chat_input(
    f"Say something to {st.session_state.chat.persona.name}…"
)):
    st.session_state.history.append(("user", prompt))
    st.chat_message("user").write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("thinking in character…"):
            reply = st.session_state.chat.say(prompt)
        st.write(reply)
    st.session_state.history.append(("assistant", reply))
