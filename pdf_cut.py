import streamlit as st
from pypdf import PdfReader, PdfWriter
import io

st.title("PDF Page Extractor")
st.write("Upload a PDF, select pages, and download the result.")

# 1. File Uploader
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file:
    reader = PdfReader(uploaded_file)
    total_pages = len(reader.pages)
    st.info(f"This PDF has {total_pages} pages.")

    # 2. Page Selection
    page_selection = st.text_input(
        "Enter page numbers to extract (comma separated, e.g., 1, 3, 5):",
        value="1"
    )

    if st.button("Process PDF"):
        try:
            # Parse input string into a list of integers
            page_numbers = [int(p.strip()) for p in page_selection.split(",") if p.strip()]
            
            writer = PdfWriter()
            for num in page_numbers:
                if 1 <= num <= total_pages:
                    writer.add_page(reader.pages[num - 1])
                else:
                    st.warning(f"Page {num} is out of range and was skipped.")

            # 3. Create Downloadable File in Memory
            output_pdf = io.BytesIO()
            writer.write(output_pdf)
            output_pdf.seek(0)

            # 4. Download Button
            st.success("Extraction complete!")
            st.download_button(
                label="Download Extracted PDF",
                data=output_pdf,
                file_name="extracted_pages.pdf",
                mime="application/pdf"
            )
            
        except ValueError:
            st.error("Please enter valid numbers separated by commas.")