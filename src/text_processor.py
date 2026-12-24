import re
from functools import lru_cache

import nltk
from nltk.corpus import stopwords
from pypdf import PdfReader
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


@lru_cache(maxsize=1)
def english_stopwords():
    try:
        try:
            return frozenset(stopwords.words("english"))
        except LookupError:
            nltk.download("stopwords", quiet=True, raise_on_error=True)
            return frozenset(stopwords.words("english"))
    except (LookupError, OSError, ValueError):
        return ENGLISH_STOP_WORDS


def clean_text(text):
    excluded = english_stopwords()
    return " ".join(word for word in re.findall(r"[a-z]+", text.lower())
                    if word not in excluded)


def extract_text(file):
    try:
        file.seek(0)
        reader = PdfReader(file)
        return "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    except Exception as exc:
        # Malformed PDF streams can raise exceptions outside pypdf's hierarchy.
        raise ValueError("Cannot read this PDF. Upload an unlocked, valid PDF.") from exc
