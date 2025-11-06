
import streamlit as st

st.set_page_config(page_title="Voice GitHub Assistant Demo")

st.title("🎤 Hello from Streamlit!")
st.write("This Streamlit app was automatically deployed using your voice-driven GitHub assistant 🚀")

name = st.text_input("Enter your name:")
if name:
    st.success(f"Welcome, {name} 👋")
