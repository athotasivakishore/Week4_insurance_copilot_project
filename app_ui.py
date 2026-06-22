import streamlit as st
import requests
import time
import uuid

FASTAPI_URL = "http://localhost:8000"


def response_generator(text):
    for word in text.split():
        yield word + " "
        time.sleep(0.03)


st.set_page_config(
    page_title="Insurance Policy Co-Pilot",
    page_icon="🛡️"
)

st.title("🛡️ Insurance Policy Co-Pilot")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())


if st.sidebar.button("Reset Conversation"):

    try:
        requests.post(
            f"{FASTAPI_URL}/reset",
            params={
                "session_id":
                st.session_state.session_id
            }
        )
    except:
        pass

    st.session_state.messages = []
    st.rerun()


for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


user_input = st.chat_input(
    "Ask about insurance policies..."
)

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    try:

        response = requests.post(
            f"{FASTAPI_URL}/chat",
            json={
                "message": user_input,
                "session_id":
                st.session_state.session_id
            }
        )

        if response.status_code == 200:

            response_text = response.json()["response"]

        else:

            response_text = (
                f"Backend error: "
                f"{response.status_code}"
            )

    except Exception as e:

        response_text = str(e)

    with st.chat_message("assistant"):

        st.markdown(response_text)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response_text
        }
    )