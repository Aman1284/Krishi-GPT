import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


import streamlit as st
from components.chat_ui import show_chat_interface
from components.voice_input import record_voice
from components.data_display import display_outputs
from core.pipeline import run_pipeline


# ───────────────────────────────
# Page Config
# ───────────────────────────────
st.set_page_config(page_title="KrishiGPT - Agri Advisor", layout="wide")

st.markdown("""
    <style>
        .main {
            background-color: #323832;
        }
        .block-container {
            padding-top: 2rem;
        }
    </style>
""", unsafe_allow_html=True)

# ───────────────────────────────
# Sidebar - Language + Input Mode
# ───────────────────────────────
st.sidebar.header("🌐 Settings")

language = st.sidebar.selectbox("Choose Language", ["Hindi", "English", "Tamil", "Bengali"])
input_mode = st.sidebar.radio("Input Type", ["📝 Text", "🎤 Voice"])

st.sidebar.markdown("---")
st.sidebar.markdown("🧠 Powered by Agentic AI")

# ───────────────────────────────
# Header
# ───────────────────────────────
st.title("🌾 KrishiGPT: Your Farming Assistant")
st.caption("Ask me anything about crops, weather, mandi, pests, irrigation, loans...")

# ───────────────────────────────
# Input Box or Voice
# ───────────────────────────────
query = ""

if input_mode == "📝 Text":
    query = st.text_input("📥 Type your question here:", placeholder="e.g., क्या मुझे गेहूं में पानी देना चाहिए?")
else:
    st.info("🎤 Press record and speak your question")
    query = record_voice(language=language)

# ───────────────────────────────
# Query Handling and Agent Response
# ───────────────────────────────
if st.button("🔍 Get Advice") and query:
    with st.spinner("🤖 Thinking..."):
        response = run_pipeline(query, language)

    # Display chat interaction
    show_chat_interface(query, response["text"])

    # Show structured outputs
    display_outputs(response)
