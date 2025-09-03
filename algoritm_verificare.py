import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score
from sklearn.naive_bayes import MultinomialNB


class SpamDetector:
    def __init__(self, file):
        #Bag of Words
        self.data = pd.read_csv(file)
        self.vectorizer = CountVectorizer()
        self.model = MultinomialNB()
        self.train_model(self.data)


    def train_model(self, data):
        X = self.vectorizer.fit_transform(data["text"])

        y = data["spam"]

        # Train Naive Bayes
        self.model.fit(X, y)

    def predict(self, text):

        text_vector = self.vectorizer.transform([text])
        prediction = self.model.predict(text_vector)
        return prediction[0] == 1

    def get_top_spam_words(self, n):
        # Cele mai comune cuvinte spam
        spam_emails = self.data[self.data["spam"] == 1]["text"]
        non_spam_emails = self.data[self.data["spam"] == 0]["text"]

        # facem vector de valorile spam si cele care nu sunt spam
        spam_counts = self.vectorizer.transform(spam_emails).sum(axis=0).A1
        non_spam_counts = self.vectorizer.transform(non_spam_emails).sum(axis=0).A1

        words = self.vectorizer.get_feature_names_out()
        word_freq = list(zip(words, spam_counts, non_spam_counts))

        # facem diferenta dintre frecventa spam si ne spam
        word_freq = [(word, spam_count, non_spam_count, spam_count - non_spam_count)
                     for word, spam_count, non_spam_count in word_freq]

        #sortare
        word_freq.sort(key=lambda x: x[3], reverse=True)

        return word_freq[:n]

    def model_accuracy(self):
        # evalueaza accuracy
        X = self.vectorizer.transform(self.data["text"])
        y = self.data["spam"]


        y_pred = self.model.predict(X)

        return accuracy_score(y, y_pred)

spam_detector = SpamDetector("emails.csv")
debug=SpamDetector("debug.csv")

def spam(text):
    return spam_detector.predict(text)

