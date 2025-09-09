import streamlit as st
from helpers import ShowMessage, getFileName
from data_mem import team_config, orchestrate  # Keep orchestrate and team_config in data_mem.py
import asyncio
import os

st.set_page_config(
    page_title="Explore Your Dataset",
    page_icon="📊",
    layout="wide"
)

st.title("Explore your dataset!")
st.sidebar.header("Instructions")
st.sidebar.write("""
1. Upload a CSV file.
2. Ask dataset-related questions in the chat below.
3. Visual responses and images will appear in the chat history.
""")

file = st.file_uploader('Upload your CSV file', type=['csv'])

if file:
    os.makedirs("temp", exist_ok=True)
    data_path = os.path.join("temp", "data.csv")
    with open(data_path, "wb") as f:
        f.write(file.getbuffer())
    st.success('File uploaded successfully!')
    # Show basic data info
    import pandas as pd
    df = pd.read_csv(data_path)
    st.write(f"Shape: {df.shape}")
    st.dataframe(df.head())

if 'messages' not in st.session_state:
    st.session_state.messages = []

chat_container = st.container()

if st.button("Clear Chat", key="clr"):
    st.session_state.messages = []

prompt = st.chat_input("Ask a question about your dataset")

for msg in st.session_state.messages:
    ShowMessage(chat_container, msg)

if prompt:
    async def query():
        team, docker = await team_config()
        if 'team_state' in st.session_state:
            await team.load_state(st.session_state['team_state'])

        with st.spinner('Generating response...'):
            async for msg in orchestrate(team, docker, prompt):
                st.session_state.messages.append(msg)
                ShowMessage(chat_container, msg)

        st.session_state['team_state'] = await team.save_state()

    asyncio.run(query())
