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

@case("10000 records with 5 texts and 5 numbers", features=['feature_extraction.DictVectorizer'], tolerance=1e-12)
def DictVectorizer():
    r = np.random.RandomState(0); kinds = r.randint(1000, size=100_000); amounts = r.uniform(size=100_000)
    x = [{f'field{j}': f'kind{kinds[i * 10 + j]}' if j < 5 else amounts[i * 10 + j] + 1.0 for j in range(10)} for i in range(10_000)]
    return lambda: feature_extraction.DictVectorizer().fit_transform(x).data

@case("10000 records with 5 texts and 5 numbers", features=['feature_extraction.FeatureHasher'], tolerance=1e-12)
def FeatureHasher():
    r = np.random.RandomState(0); kinds = r.randint(1000, size=100_000); amounts = r.uniform(size=100_000)
    x = [{f'field{j}': f'kind{kinds[i * 10 + j]}' if j < 5 else amounts[i * 10 + j] + 1.0 for j in range(10)} for i in range(10_000)]
    return lambda: feature_extraction.FeatureHasher().transform(x).data

@case("2000 texts of 200 words, 20000 different ones", features=['feature_extraction.text.HashingVectorizer'], tolerance=1e-12)
def HashingVectorizer():
    x = texts(2000, 200)
    return lambda: feature_extraction.text.HashingVectorizer().transform(x).data

@case("Patches of 8 by 8 out of 200 by 200 pixels", features=['feature_extraction.image.extract_patches_2d'], tolerance=1e-12)
def extract_patches_2d():
    x = np.random.RandomState(0).uniform(size=(200, 200))
    return lambda: feature_extraction.image.extract_patches_2d(x, (8, 8))

@case("Patches of 8 by 8 back into 200 by 200 pixels", features=['feature_extraction.image.reconstruct_from_patches_2d'], tolerance=1e-12)
def reconstruct_from_patches_2d():
    x = np.random.RandomState(0).uniform(size=(200, 200))
    p = feature_extraction.image.extract_patches_2d(x, (8, 8))
    return lambda: feature_extraction.image.reconstruct_from_patches_2d(p, (200, 200))

@case("Patches of 8 by 8 out of 20 images of 60 by 60 pixels", features=['feature_extraction.image.PatchExtractor'], tolerance=1e-12)
def PatchExtractor():
    x = np.random.RandomState(0).uniform(size=(20, 60, 60))
    return lambda: feature_extraction.image.PatchExtractor(patch_size=(8, 8)).transform(x)

@case("200 by 200 pixels", features=['feature_extraction.image.img_to_graph'], tolerance=1e-12)
def img_to_graph():
    x = np.random.RandomState(0).uniform(size=(200, 200))
    return lambda: feature_extraction.image.img_to_graph(x).tocsr().sorted_indices().data

@case("200 by 200 points", features=['feature_extraction.image.grid_to_graph'], tolerance=1e-12)
def grid_to_graph():
    pass
    return lambda: feature_extraction.image.grid_to_graph(200, 200).tocsr().sorted_indices().data
