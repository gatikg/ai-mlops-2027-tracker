"""Compare keyword, vector and hybrid retrieval on a small labelled set.

The "vector" search is TF-IDF + SVD (latent semantic analysis), a stand-in for a
real embedding model so this runs offline. Swap embed() for a real one later.
"""
import math
import re
from collections import Counter

import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer

DOCS = {
    "refund": "Refund policy. Customers can return items within 30 days and get their money back to the original card.",
    "damaged": "Damaged goods. If a parcel arrives broken, send a photo and we ship a replacement at no charge.",
    "shipping": "Delivery times. Standard shipping takes 3 to 5 working days. Express arrives the next day.",
    "intl": "International delivery. Shipping abroad takes 10 to 15 working days and customs duty may apply.",
    "password": "Account access. To reset a forgotten password, use the sign in page and follow the email link.",
    "twofa": "Two factor login. Protect your account by adding a phone code when you sign in.",
    "inv1": "Invoice INV-20391. Issued to Asha Traders for 40 desk lamps. Status paid.",
    "inv2": "Invoice INV-20392. Issued to Blue Kite Studio for 12 chairs. Status overdue.",
    "cancel": "Cancel an order. Orders can be cancelled free of charge until they leave the warehouse.",
    "warranty": "Warranty. Electronics are covered for two years against manufacturing faults.",
    "giftcard": "Gift cards. Gift cards never expire and cannot be exchanged for cash.",
    "privacy": "Privacy. We store customer data in India and delete it on request within 30 days.",
}

# question -> ids of the passages that answer it (a "golden set")
GOLDEN = [
    ("What is the status of INV-20391?", {"inv1"}),
    ("INV-20392 paid or overdue", {"inv2"}),
    ("How do I get my money back?", {"refund"}),
    ("My parcel arrived broken", {"damaged"}),
    ("I forgot my password", {"password"}),
    ("How long does shipping abroad take?", {"intl"}),
    ("Can I cancel before it leaves the warehouse?", {"cancel"}),
    ("Do gift cards expire?", {"giftcard"}),
    ("How do I protect my login?", {"twofa"}),
    ("Are electronics covered for faults?", {"warranty"}),
    ("delete my customer data", {"privacy"}),
    ("express next day delivery", {"shipping"}),
    # Reworded: few or no words shared with the passage. This is how people really ask.
    ("The lamp I got is smashed", {"damaged"}),
    ("Can I send this back if I dislike it?", {"refund"}),
    ("I'm locked out of my profile", {"password"}),
    ("How soon will a parcel reach Germany?", {"intl"}),
    ("My laptop stopped working after a year", {"warranty"}),
    ("I changed my mind and nothing was posted yet", {"cancel"}),
]
REWORDED = 6  # the last six questions above

IDS = list(DOCS)
TEXTS = [DOCS[i] for i in IDS]


def tokens(text):
    return re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", text.lower())


class BM25:
    def __init__(self, texts, k1=1.5, b=0.75):
        self.docs = [Counter(tokens(t)) for t in texts]
        self.lengths = [sum(d.values()) for d in self.docs]
        self.avg = sum(self.lengths) / len(self.lengths)
        self.k1, self.b, self.n = k1, b, len(texts)
        self.df = Counter(w for d in self.docs for w in d)

    def scores(self, query):
        out = np.zeros(self.n)
        for w in tokens(query):
            if w not in self.df:
                continue
            idf = math.log(1 + (self.n - self.df[w] + 0.5) / (self.df[w] + 0.5))
            for i, d in enumerate(self.docs):
                tf = d[w]
                norm = tf + self.k1 * (1 - self.b + self.b * self.lengths[i] / self.avg)
                out[i] += idf * tf * (self.k1 + 1) / norm
        return out


bm25 = BM25(TEXTS)
_tfidf = TfidfVectorizer(stop_words="english")  # default tokeniser splits ids, as weak embeddings do
_svd = TruncatedSVD(n_components=8, random_state=0)
_doc_vecs = _svd.fit_transform(_tfidf.fit_transform(TEXTS))
_doc_vecs /= np.linalg.norm(_doc_vecs, axis=1, keepdims=True) + 1e-9


def embed(text):
    v = _svd.transform(_tfidf.transform([text]))[0]
    return v / (np.linalg.norm(v) + 1e-9)


def rank_keyword(q):
    return [IDS[i] for i in np.argsort(-bm25.scores(q), kind="stable")]


def rank_vector(q):
    return [IDS[i] for i in np.argsort(-(_doc_vecs @ embed(q)), kind="stable")]


def rank_hybrid(q, k=60):
    """Reciprocal rank fusion: uses positions, so score scales don't matter."""
    score = Counter()
    for ranking in (rank_keyword(q), rank_vector(q)):
        for pos, doc in enumerate(ranking, start=1):
            score[doc] += 1 / (k + pos)
    return [d for d, _ in score.most_common()]


def evaluate(rank, k, questions):
    recall, rr = [], []
    for q, relevant in questions:
        ranking = rank(q)
        recall.append(len(relevant & set(ranking[:k])) / len(relevant))
        first = next(i for i, d in enumerate(ranking, 1) if d in relevant)
        rr.append(1 / first)
    return float(np.mean(recall)), float(np.mean(rr))


if __name__ == "__main__":
    methods = [("keyword", rank_keyword), ("vector", rank_vector), ("hybrid", rank_hybrid)]
    for title, qs in [("Same words as the documents", GOLDEN[:-REWORDED]), ("Reworded", GOLDEN[-REWORDED:])]:
        print(f"{title} ({len(qs)} questions)")
        print(f"  {'method':<10}{'recall@1':>10}{'recall@3':>10}{'MRR':>8}")
        for name, fn in methods:
            r1, mrr = evaluate(fn, 1, qs)
            r3, _ = evaluate(fn, 3, qs)
            print(f"  {name:<10}{r1:>10.2f}{r3:>10.2f}{mrr:>8.2f}")
        print()
    print("All three struggle with reworded questions: this offline stand-in has never seen that")
    print("'smashed' means 'broken'. A real embedding model has, which is exercise 1.")
    print("One average would hide that gap. Split your golden set by question type.")

    print("\nMisses at rank 1 (always read these, the average hides them):")
    for name, fn in methods:
        for q, rel in GOLDEN:
            top = fn(q)[0]
            if top not in rel:
                print(f"  {name:<8} {q!r} -> {top}, wanted {sorted(rel)}")

# Exercises
# 1. Replace embed() with a real embedding model. How much do the reworded questions improve?
# 2. Add 10 reworded questions of your own.
# 3. Add three questions with NO answer in the documents. How would you detect them?
# 4. Add a "team" field to each document and filter by the user's team before ranking.
