import streamlit as st
from Parser import extract_text
from Extractor import extract_info
from Formatter import create_resume

st.title("Aceis Resume Formatter")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

if uploaded_file:
    file_path = f"uploads/{uploaded_file.name}"
    
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("Uploaded!")

    if st.button("Process Resume"):
        text = extract_text(file_path)

        st.info("Extracting information...")
        data = extract_info(text)

        st.write("Extracted Text:", text[:1000])

        output_file = create_resume(data)

        with open(output_file, "rb") as f:
            st.download_button(
                "Download Formatted Resume",
                f,
                file_name="formatted_resume.docx"
            )