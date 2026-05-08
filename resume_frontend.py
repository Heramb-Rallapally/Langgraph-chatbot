import streamlit as st
from backend import workflow,retrieve_all_threads
from langchain_core.messages import HumanMessage
import uuid


# -----------------------------
# Utility Functions
# -----------------------------

def generate_thread_id():
    return str(uuid.uuid4())


def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)


def reset_chat():
    thread_id = generate_thread_id()

    st.session_state['thread_id'] = thread_id
    st.session_state['message_history'] = []

    add_thread(thread_id)


def load_chat_history(thread_id):

    CONFIG = {
        'configurable': {
            'thread_id': thread_id
        }
    }

    state = workflow.get_state(config=CONFIG)

    return state.values.get('messages', [])


# -----------------------------
# Session State Initialization
# -----------------------------

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retrieve_all_threads()


add_thread(st.session_state['thread_id'])


# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("Chatbot with Conversation History")

if st.sidebar.button("Start New Chat", key="new_chat"):
    reset_chat()

st.sidebar.header("Conversation History")


for thread_id in st.session_state['chat_threads']:

    if st.sidebar.button(thread_id, key=thread_id):

        st.session_state['thread_id'] = thread_id

        messages = load_chat_history(thread_id)

        temp_message = []

        for message in messages:

            if isinstance(message, HumanMessage):

                temp_message.append({
                    'role': 'user',
                    'content': message.content
                })

            else:

                temp_message.append({
                    'role': 'assistant',
                    'content': message.content
                })

        st.session_state['message_history'] = temp_message

        st.rerun()


# -----------------------------
# Display Chat Messages
# -----------------------------

for message in st.session_state['message_history']:

    with st.chat_message(message['role']):

        st.markdown(message['content'])


# -----------------------------
# User Input
# -----------------------------

user_input = st.chat_input("Type here...")


if user_input:

    CONFIG = {
        'configurable': {
            'thread_id': st.session_state['thread_id']
        }
    }

    # Store User Message
    st.session_state['message_history'].append({
        'role': 'user',
        'content': user_input
    })

    # Display User Message
    with st.chat_message('user'):
        st.markdown(user_input)

    # Assistant Response
    with st.chat_message('assistant'):

        ai_message = st.write_stream(
            message_chunk.content
            for message_chunk, metadata in workflow.stream(
                {
                    'messages': [
                        HumanMessage(content=user_input)
                    ]
                },
                config=CONFIG,
                stream_mode='messages'
            )
        )

    # Store Assistant Message
    st.session_state['message_history'].append({
        'role': 'assistant',
        'content': ai_message
    })