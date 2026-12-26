import numpy as np
from sklearn import feature_extraction

from cases import case

def texts(rows, words):
    r = np.random.RandomState(0); letters = {}; out = []
    for _ in range(rows):
        row = []
        for u in r.uniform(size=words):
            k = int(20000.0 * (u * u * u)) + 26; word = letters.get(k, "")
            if not word:
                n = k
                while n > 0: word += chr(97 + n % 26); n //= 26
                letters[k] = word
            row.append(word)
        out.append(" ".join(row) + " ")
    return out

@case("2000 texts of 200 words, 20000 different ones", features=['feature_extraction.text.CountVectorizer'], tolerance=1e-12)
def CountVectorizer():
    x = texts(2000, 200)
    return lambda: feature_extraction.text.CountVectorizer().fit_transform(x).sum(axis=0)

@case("2000 texts of 200 words, 20000 different ones", features=['feature_extraction.text.TfidfTransformer'], tolerance=1e-12)
def TfidfTransformer():
    counts = feature_extraction.text.CountVectorizer().fit_transform(texts(2000, 200))
    return lambda: feature_extraction.text.TfidfTransformer().fit_transform(counts).data

@case("2000 texts of 200 words, 20000 different ones", features=['feature_extraction.text.TfidfVectorizer'], tolerance=1e-12)
def TfidfVectorizer():
    x = texts(2000, 200)
    return lambda: feature_extraction.text.TfidfVectorizer().fit_transform(x).sum(axis=0)
