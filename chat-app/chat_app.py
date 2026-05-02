import streamlit as st

st.set_page_config(page_title="Chat App", page_icon="💬", layout="centered")

st.markdown("""
<style>
body {
    background-color: #0E1117;
}
.stApp {
    background-color: #0E1117;
}
h1 {
    color: white;
    text-align: center;
}
.stChatMessage {
    border-radius: 12px;
    padding: 10px;
}
.stChatMessage[data-testid="stChatMessage-user"] {
    background-color: #1f2937;
}
.stChatMessage[data-testid="stChatMessage-assistant"] {
    background-color: #111827;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>💬 ChatGPT-like App</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Mock Chat — No AI, No API</p>", unsafe_allow_html=True)

def get_response(user_input):
    message = user_input.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you today?"
    elif "price" in message:
        return "Our courses start from 50$."
    elif "python" in message:
        return "Python is a powerful and beginner-friendly programming language."
    elif "streamlit" in message:
        return "Streamlit helps you build web apps using Python easily."
    elif "project" in message:
        return "This is a ChatGPT-like app built using Streamlit with mock responses."
    elif "help" in message:
        return "You can ask me about Python, Streamlit, or this project."
    elif "bye" in message:
        return "Goodbye! Have a great day 😊"
    else:
        return "This is a mock response generated locally."

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello 👋 I am your smart assistant. Ask me anything!"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    response = get_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)