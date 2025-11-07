import os, pandas as pd
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from collections import Counter

DATA = os.path.join('..','data','youtube_merged.csv')
OUT = os.path.join('..','data','youtube_keywords.csv')

def preprocess_text(s):
    return str(s).lower()

if __name__ == '__main__':
    try:
        nltk.data.find('tokenizers/punkt')
    except:
        nltk.download('punkt')
    df = pd.read_csv(DATA)
    df['title_clean'] = df['title'].astype(str).apply(preprocess_text)
    # extract common words (simple)
    vectorizer = TfidfVectorizer(stop_words='english', max_features=200)
    X = vectorizer.fit_transform(df['title_clean'].fillna(''))
    keywords = vectorizer.get_feature_names_out()
    kw_counts = Counter()
    for t in df['title_clean']:
        for w in t.split():
            kw_counts[w]+=1
    top = kw_counts.most_common(100)
    pd.DataFrame(top, columns=['word','count']).to_csv(OUT, index=False)
    print('Saved keywords to', OUT)
