# streamlit_app.py
import streamlit as st
from backend import process_pdf, query_rag

st.title("📖 Local RAG App")

# Step 1: Upload PDF
uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])
if uploaded_file is not None:
    st.success("PDF uploaded successfully!")

    # Step 2: Build DB
    with st.spinner("Processing PDF..."):
        db = process_pdf(uploaded_file)

    st.success("PDF processed and indexed!")

    # Step 3: Ask questions
    query = st.text_input("Ask a question about the document:")
    if query:
        with st.spinner("Generating answer..."):
            answer = query_rag(db, query)
        st.write("### Answer:")
        st.write(answer)
