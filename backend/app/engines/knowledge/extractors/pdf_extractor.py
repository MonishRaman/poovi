import fitz


class PDFExtractor:

    @staticmethod
    def extract(path):

        document = fitz.open(path)

        text = ""

        for page in document:
            text += page.get_text()

        return text