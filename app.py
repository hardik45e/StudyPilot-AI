import streamlit as st

st.set_page_config(page_title="StudyPilot AI", page_icon="📚")
st.title("📚 StudyPilot AI")
st.write("Your personal study assistant")

language = st.selectbox("Choose language", ["English", "Hinglish"])
pdf = st.file_uploader("Upload your study material", type="pdf")

if pdf is not None:
    st.success(f"Uploaded: {pdf.name}")