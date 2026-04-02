import streamlit as st
import requests

st.set_page_config(page_title="AI Chatbot", layout="centered")

st.title("🤖 AI Chatbot Agent")
st.write("Chat with Groq/OpenAI powered agent")

# UI Inputs
system_prompt = st.text_area(
    "System Prompt",
    placeholder="You are a helpful assistant..."
)

MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile", "mixtral-8x7b-32768"]
MODEL_NAMES_OPENAI = ["gpt-4o-mini"]

provider = st.radio("Provider", ["Groq", "OpenAI"])

if provider == "Groq":
    selected_model = st.selectbox("Model", MODEL_NAMES_GROQ)
else:
    selected_model = st.selectbox("Model", MODEL_NAMES_OPENAI)

allow_search = st.checkbox("Enable Web Search")

user_query = st.text_area("Your Question")

API_URL = "http://127.0.0.1:9999/chat"

if st.button("Ask"):
    if not user_query.strip():
        st.warning("Please enter a question")
    else:
        payload = {
            "model_name": selected_model,
            "model_provider": provider,
            "system_prompt": system_prompt,
            "messages": [user_query],
            "allow_search": allow_search
        }

        try:
            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                data = response.json()

                if "error" in data:
                    st.error(data["error"])
                else:
                    st.subheader("Response")
                    st.write(data["response"])
            else:
                st.error("Backend error")

        except Exception as e:
            st.error(f"Connection error: {e}")