import re


class KeywordExtractor:

    STOPWORDS = {
        "the",
        "is",
        "a",
        "an",
        "to",
        "of",
        "and",
        "i",
        "me",
        "my",
        "it",
        "for",
        "on",
        "at",
        "in",
        "with",
    }

    @classmethod
    def extract(cls, text):

        words = re.findall(r"\w+", text.lower())

        return [
            word
            for word in words
            if word not in cls.STOPWORDS
            and len(word) > 2
        ]