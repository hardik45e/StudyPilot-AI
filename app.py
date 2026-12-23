import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="StudyPilot AI", page_icon="📚")
st.title("📚 StudyPilot AI")
st.write("Your personal study assistant")

language = st.selectbox("Choose language", ["English", "Hinglish"])
pdf = st.file_uploader("Upload your study material", type="pdf")

if pdf is not None:
    try:
        reader = PdfReader(pdf)
        pages = [page.extract_text() or "" for page in reader.pages]
        st.success(f"Read {len(pages)} pages successfully!")

        if any(page.strip() for page in pages):
            number = st.number_input("Select page", 1, len(pages), 1)
            st.text_area("Extracted text", pages[number - 1], height=300)
        else:
            st.warning("No text found. Scanned PDFs need OCR.")
    except Exception as error:
        st.error(f"Could not read PDF: {error}")