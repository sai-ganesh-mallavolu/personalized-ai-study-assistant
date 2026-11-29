from docx import Document

def extract_text(doc_path):

    doc = Document(doc_path)
    text = ""

    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"

    return text
