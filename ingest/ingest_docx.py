from docx import Document

def load_docx(path):
    doc = Document(path)
    paragraphs = []

    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if text:
            paragraphs.append({
                "text": text,
                "para": i + 1
            })

    return paragraphs
