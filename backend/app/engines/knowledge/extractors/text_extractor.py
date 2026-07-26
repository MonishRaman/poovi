class TextExtractor:

    @staticmethod
    def extract(path):

        with open(
            path,
            encoding="utf-8",
        ) as f:

            return f.read()