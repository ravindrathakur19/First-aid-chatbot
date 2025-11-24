import streamlit as st
from google import genai

# --------------- GEMINI SETUP ---------------
# Reads GEMINI_API_KEY from Streamlit secrets (we will set during deployment)
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
MODEL_NAME = "gemini-2.5-flash"


def chat_with_bot(prompt: str) -> str:
    system_instruction = (
        "You are an assistant that gives ONLY general, educational first-aid tips. "
        "You are NOT a doctor. Do not diagnose or prescribe medicine. "
        "Always tell the user to contact local emergency services or a qualified "
        "medical professional for real health problems or emergencies."
    )

    full_prompt = f"{system_instruction}\n\nUser: {prompt}\nAssistant:"

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=full_prompt,
        )
        text = (response.text or "").strip()
        if not text:
            return "Sorry, I couldn't generate a response. Please try again."
        return text
    except Exception as e:
        return f"An error occurred: {e}"


# --------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Emergency First Aid Chatbot", page_icon="🩺")

st.title("🩺 Emergency First Aid Chatbot")
st.caption("Made by **Ravindra Nath Thakur**")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Describe the problem or symptoms...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    reply = chat_with_bot(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)
