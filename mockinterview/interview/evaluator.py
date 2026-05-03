from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_score(user_answer, ideal_answer):
    
    # Step 1: Put both answers in list
    texts = [user_answer, ideal_answer]

    # Step 2: Convert text to numbers
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(texts)

    # Step 3: Compare similarity
    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]

    # Step 4: Convert to score (0–10)
    score = similarity * 10

    return round(score, 2)