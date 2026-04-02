import streamlit as st
from lab_agent import lab_agent
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="CSE Lab Assistant AI", page_icon="🤖", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stTextInput > div > div > input {
        border-radius: 10px;
    }
    .stButton > button {
        border-radius: 10px;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .sidebar .sidebar-content {
        background-image: linear-gradient(#2e7bcf,#2e7bcf);
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.header("🏢 CSE Lab Info")
    st.info("""
    **Lab Name:** Advanced AI & Deep Learning Lab  
    **Location:** Room 304, Block B  
    **Timings:** Mon-Fri (9:00 AM - 5:00 PM)  
    **Lab Instructor:** Dr. AI Sharma
    """)
    
    st.divider()
    
    st.header("🔐 Rules & Guardrails")
    st.warning("""
    1. **Domain Restricted:** I only answer lab-related queries.
    2. **Security:** No passwords or private IPs will be shared.
    3. **Accuracy:** Answers are based on the provided Knowledge Base.
    """)
    
    st.divider()
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# --- MAIN INTERFACE ---
st.title("🤖 CSE Lab Assistant AI")
st.subheader("Your 24/7 Guide to Advanced AI & Deep Learning Lab")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Ask me something about the lab..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get response from AI Agent
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = lab_agent(prompt)
            st.markdown(response)
    
    # Add assistant message to history
    st.session_state.messages.append({"role": "assistant", "content": response})

# --- FOOTER ---
st.divider()
st.caption("Built with ❤️ for CSE Students | Powered by LangChain, FAISS & OpenAI")