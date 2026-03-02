from PyPDF2 import PdfReader

def load_pdf_text_from_local(path: str) -> str:
    """
    Loads a local PDF file and extracts text.
    """

    reader = PdfReader(path)

    extracted_text = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            extracted_text.append(text)

    return "\n".join(extracted_text)
