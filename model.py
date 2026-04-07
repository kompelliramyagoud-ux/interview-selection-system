import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.linear_model import LogisticRegression

vectorizer = TfidfVectorizer(stop_words='english')

X_train = np.array([
    [0.2,1,0],
    [0.4,2,1],
    [0.6,3,2],
    [0.8,4,3],
    [0.9,5,4]
])
y_train = np.array([0,0,0,1,1])

prob_model = LogisticRegression()
prob_model.fit(X_train, y_train)

def calculate(resume_text, jd_text, skill_match, experience):

    docs = [resume_text, jd_text]
    tfidf = vectorizer.fit_transform(docs)

    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]

    features = [[similarity, skill_match, experience]]

    probability = prob_model.predict_proba(features)[0][1]

    return round(similarity*100,2), round(probability*100,2)