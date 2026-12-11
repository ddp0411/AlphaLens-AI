from pypdf import PdfReader


def extract_text_from_pdf(path):
    return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
