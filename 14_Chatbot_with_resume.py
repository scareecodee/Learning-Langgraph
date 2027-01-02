import uuid
import streamlit as st
from langchain_core.messages import HumanMessage
from ChatbotBackend import chatbot

def create_thread_id():
    return str(uuid.uuid4())

def new_chat():
    thread_id = create_thread_id()
    st.session_state["message_history"][thread_id] = []
    st.session_state["thread_ids"].append(thread_id)
    st.session_state["current_thread_id"] = thread_id

def get_current_thread():
    if st.session_state["current_thread_id"]:
        return st.session_state["current_thread_id"]
    initial_thread = create_thread_id()
    st.session_state["message_history"][initial_thread] = []
    st.session_state["thread_ids"].append(initial_thread)
    st.session_state["current_thread_id"] = initial_thread
    return initial_thread

st.sidebar.title("Chat kro")
st.sidebar.button(label="New Chat", on_click=new_chat)
st.sidebar.divider()
st.sidebar.header("my conversations")
st.title("My Chatbot")

st.session_state.setdefault("message_history", {})
st.session_state.setdefault("thread_ids", [])
st.session_state.setdefault("current_thread_id", None)

get_current_thread()   # ensure a thread exists before rendering the sidebar list

for tid in st.session_state["thread_ids"]:
    history = st.session_state["message_history"].get(tid, [])
    if history:
        first_msg = history[0]["message"]
        # first entry is always the user's opening message in your flow
        preview = (first_msg[:30] + "…") if len(first_msg) > 30 else first_msg
    else:
        preview = "(new chat)"

    label = ("▸ " if tid == st.session_state["current_thread_id"] else "") + preview
    if st.sidebar.button(label, key=f"thread-{tid}"):
        st.session_state["current_thread_id"] = tid

current_thread = get_current_thread()

for interaction in st.session_state["message_history"][current_thread]:
    with st.chat_message(interaction["role"]):
        st.text(interaction["message"])

user_input = st.chat_input(placeholder="Say something")

if user_input:
    st.session_state["message_history"][current_thread].append({
        "role": "user",
        "message": user_input,
    })
    with st.chat_message(name="user"):
        st.write(user_input)

    with st.chat_message(name="ai"):
        ai_message = st.write_stream(
            message_chunk.content
            for message_chunk, metadata in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config={"configurable": {"thread_id": current_thread}},
                stream_mode="messages",
            )
        )

    st.session_state["message_history"][current_thread].append({
        "role": "ai",
        "message": ai_message,
    })