from docx import Document


class DOCXExtractor:

    @staticmethod
    def extract(path):

        doc = Document(path)

        return "\n".join(
            p.text
            for p in doc.paragraphs
        )