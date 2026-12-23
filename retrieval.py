from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def search_pages(pages, question, top_k=3):
    if not question.strip() or not any(p.strip() for p in pages):
        return []

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(pages)
    query = vectorizer.transform([question])
    scores = cosine_similarity(query, matrix)[0]

    indices = scores.argsort()[::-1][:top_k]
    return [(i + 1, float(scores[i]), pages[i])
            for i in indices if scores[i] > 0]