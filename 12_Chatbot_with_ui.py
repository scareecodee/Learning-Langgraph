### streamlit frontent

import streamlit as st

from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

load_dotenv()
groq_api_key=os.getenv("GROQ_API_KEY")

model=ChatGroq(model="qwen/qwen3.8-27b",api_key=groq_api_key)

### In Streamlit, st.chat_message() is used to display individual messages in a chat interface

st.title("My Chatbot")

if "message_history" not in st.session_state:
    st.session_state["message_history"]=[]

# loading the conversation history
for interaction in st.session_state['message_history']:
    with st.chat_message(interaction['role']):
        st.text(interaction['message'])

# user input
input=st.chat_input(
        placeholder="Say something",
)

# user message 
if input:
    # add the user message to history
    st.session_state["message_history"].append({
        "role":"user",
        "message":input
    })
    # showing current user message 
    with st.chat_message(name="user"):
        st.write(input)

    
    resp=model.invoke(input)

    #showing current ai message
    with st.chat_message(name="ai"):
        st.write(resp.content)

    # add ai reply to history
    st.session_state["message_history"].append({
        "role":"ai",
        "message":resp.content
    })