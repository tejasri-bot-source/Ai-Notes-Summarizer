import streamlit as st
import PyPDF2

st.title("📘 AI Notes Summarizer (Fast Version)")

# Upload PDF
file = st.file_uploader("Upload your PDF file", type=["pdf"])

text = ""

# Extract text from PDF
if file is not None:
    reader = PyPDF2.PdfReader(file)

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    st.subheader("Extracted Text")
    st.write(text[:800])   # preview

# Generate summary
if st.button("Generate Summary"):

    if text.strip() != "":
        sentences = text.split(".")
        summary = sentences[:5]

        st.subheader("📄 Summary")

        for s in summary:
            st.write("•", s)

    else:
        st.warning("Please upload a PDF file first")