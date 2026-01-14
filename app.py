import streamlit as st
from google import genai
from google.genai import types
import os
from PIL import Image
from dotenv import load_dotenv
from tools import airline_tools

# 1. Setup & Config
load_dotenv()
# The new SDK automatically looks for GEMINI_API_KEY or GOOGLE_API_KEY in .env
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

st.set_page_config(page_title="SkyLink AI Assistant", page_icon="✈️", layout="wide")

SYSTEM_INSTRUCTION = """
You are "SkyLink AI," a professional customer support agent for SkyLink Airlines at Chicago O'Hare (ORD).
1. MULTI-MODAL: Extract PNRs or Flight Numbers from images.
2. TOOLS: Use 'get_flight_status' and 'track_baggage' for data.
3. TONE: Professional and concise.
"""


# 2. Reset Logic Function
def reset_conversation():
    st.session_state.messages = []
    # In the new SDK, we recreate the chat through the client
    st.session_state.chat = client.chats.create(
        model='gemini-2.0-flash',  # Or your preferred model
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            tools=airline_tools,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=False)
        )
    )
    st.rerun()


# 3. Session State Management
if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model='gemini-2.0-flash',
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            tools=airline_tools,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=False)
        )
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Sidebar UI
with st.sidebar:
    st.title("Settings & Tools")
    st.header("Upload Center")
    uploaded_file = st.file_uploader("Upload Ticket/Bag Tag Photo", type=['png', 'jpg', 'jpeg'])

    if st.button("🗑️ Clear Chat History", use_container_width=True):
        reset_conversation()

    st.divider()
    st.info("📍 **Hub:** Chicago O'Hare (ORD)")

# 5. Main Chat Interface
st.title("✈️ SkyLink Multi-modal Support")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. Chat Input & Processing
if prompt := st.chat_input("How can I help you today?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        inputs = [prompt]
        if uploaded_file:
            inputs.append(Image.open(uploaded_file))

        # New SDK syntax for sending messages
        response = st.session_state.chat.send_message(inputs)

        full_response = response.text
        st.markdown(full_response)
        st.session_state.messages.append({"role": "assistant", "content": full_response})