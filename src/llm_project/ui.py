import requests
import streamlit as st

BACKEND_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="Tamil Chat Assistant", page_icon="💬")
st.title("💬 Tamil Chat Assistant")
st.caption("Frontend for the FastAPI backend (/chat endpoint)")

# Keep chat history in session state so it persists across reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render existing conversation
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input box (pinned to bottom by Streamlit automatically)
user_message = st.chat_input("Type your message...")

if user_message:
    # Show the user's message immediately
    st.session_state.messages.append({"role": "user", "content": user_message})
    with st.chat_message("user"):
        st.markdown(user_message)

    # Call the backend
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                res = requests.post(
                    BACKEND_URL,
                    json={"message": user_message},
                    timeout=30,
                )
                res.raise_for_status()
                answer = res.json().get("response", "")
            except requests.exceptions.ConnectionError:
                answer = "⚠️ Could not connect to the backend. Make sure it's running (uvicorn main:app --reload)."
            except requests.exceptions.RequestException as e:
                answer = f"⚠️ Request failed: {e}"

        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

# Sidebar controls
with st.sidebar:
    st.header("Settings")
    BACKEND_URL = st.text_input("Backend URL", value=BACKEND_URL)
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()