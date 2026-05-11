import tempfile
import os
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader

st.title("PDF to TXT Converter")

uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

if uploaded_file is not None:
    with st.spinner("Processing PDF..."):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name

        try:
            loader = PyPDFLoader(tmp_path)
            pages = loader.load()
            text = "\n\n".join(page.page_content for page in pages)
        finally:
            os.unlink(tmp_path)

    st.success(f"Extracted {len(pages)} page(s)")
    st.text_area("Preview", text[:3000] + ("..." if len(text) > 3000 else ""), height=300)

    st.download_button(
        label="Download as TXT",
        data=text.encode("utf-8"),
        file_name=uploaded_file.name.replace(".pdf", ".txt"),
        mime="text/plain",
    )
