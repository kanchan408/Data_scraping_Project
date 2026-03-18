from sklearn.feature_extraction.text import CountVectorizer

def generate_tags(text):

    vectorizer = CountVectorizer(stop_words="english")

    vectorizer.fit([text])

    return list(vectorizer.get_feature_names_out())