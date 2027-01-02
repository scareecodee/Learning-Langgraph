from ChatbotBackend import chatbot
from langchain_core.messages import HumanMessage


import streamlit as st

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

    #showing current ai message
    with st.chat_message(name="ai"):
       ai_message= st.write_stream(
          message_chunk.content for message_chunk, metadata in chatbot.stream(
                {'messages': [HumanMessage(content=input)]},
                config= {'configurable': {'thread_id': 'thread-1'}},
                stream_mode= 'messages'
         )
        )

    # add ai reply to history
    st.session_state["message_history"].append({
        "role":"ai",
        "message":ai_message
    })
