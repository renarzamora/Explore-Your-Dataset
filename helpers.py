import streamlit as st
import re
import os

def ShowMessage(container, msg):
    with container:
        if msg.startswith('Developer'):
            with st.chat_message('ai', avatar='assets/developer.png'):
                st.markdown(msg)
        elif msg.startswith("CodeExecutor"):
            with st.chat_message('Executor', avatar="assets/devops.png"):
                st.markdown(msg)
        elif msg.startswith('Stop reason'):
            with st.chat_message('user'):
                st.markdown(msg)
        if filename := getFileName(msg):
            st.image(os.path.join('temp', filename), caption=filename)

def getFileName(msg: str) -> str | None:
    match = re.search(r'GENERATED:([^\s]+\.png)', msg)
    return match.group(1) if match else None
