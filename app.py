import streamlit as st
from pypdf import PdfReader
from retrieval import search_pages

st.set_page_config(page_title="StudyPilot AI", page_icon="📚")
st.title("📚 StudyPilot AI")
language = st.selectbox("Language", ["English", "Hinglish"])
pdf = st.file_uploader("Upload study material", type="pdf")

if pdf is not None:
    try:
        reader = PdfReader(pdf)
        pages = [page.extract_text() or "" for page in reader.pages]
        st.success(f"PDF loaded: {len(pages)} pages")
        question = st.text_input("Ask about your PDF")

        if question:
            results = search_pages(pages, question)
            if not results:
                st.warning("No matching text found.")
            for page, score, text in results:
                with st.expander(f"Page {page} | Match: {score:.2f}"):
                    st.text(text)
    except Exception as error:
        st.error(str(error))