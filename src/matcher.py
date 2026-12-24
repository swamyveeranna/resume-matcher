from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def analyze_match(resume, job):
    """Return percentage, matched terms and missing terms for cleaned text."""
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), token_pattern=r"(?u)\b\w+\b")
    if not (resume.strip() or job.strip()):
        return 0.0, [], []
    matrix = vectorizer.fit_transform([resume, job])
    score = cosine_similarity(matrix[0], matrix[1])[0, 0]
    names = vectorizer.get_feature_names_out()
    weights = matrix[1].tocoo()
    ranked = sorted(zip(weights.col, weights.data), key=lambda pair: (-pair[1], pair[0]))
    present = set(matrix[0].indices)
    matched, missing = [], []
    for index, _ in ranked[:15]:
        (matched if index in present else missing).append(names[index])
    return round(float(score) * 100, 2), matched, missing
