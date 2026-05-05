import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize, sent_tokenize
from collections import Counter
import re

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

class KeywordExtractor:
    def __init__(self, text):
        self.text = text
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()

    def tokenize(self):
        words = word_tokenize(self.text)
        return [word.lower() for word in words if word.isalpha()]

    def remove_stopwords(self, words):
        return [word for word in words if word not in self.stop_words]

    def lemmatize(self, words):
        return [self.lemmatizer.lemmatize(word) for word in words]

    def extract_keywords(self):
        words = self.tokenize()
        words = self.remove_stopwords(words)
        words = self.lemmatize(words)
        return Counter(words)

def extract_keywords_from_text(text):
    extractor = KeywordExtractor(text)
    return extractor.extract_keywords()

text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
print(extract_keywords_from_text(text))

def extract_top_keywords(keywords, n):
    return [word for word, freq in keywords.most_common(n)]

keywords = extract_keywords_from_text(text)
top_keywords = extract_top_keywords(keywords, 10)
print(top_keywords)

def extract_keywords_from_sentence(sentence):
    extractor = KeywordExtractor(sentence)
    return extractor.extract_keywords()

sentence = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
print(extract_keywords_from_sentence(sentence))

def extract_keywords_from_sentences(sentences):
    keywords = Counter()
    for sentence in sentences:
        keywords += extract_keywords_from_sentence(sentence)
    return keywords

sentences = sent_tokenize(text)
print(extract_keywords_from_sentences(sentences))

def remove_punctuation(text):
    return re.sub(r'[^\w\s]', '', text)

text = remove_punctuation(text)
print(text)