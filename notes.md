stemming
stopword
lemmatization

Text Representation
One hot encoding

one hot encoding : can't capture semantic meaning 
eg. run , ran , apple --> same euclideon distance
                      --> no semantic capture

TF-IDF calcu;ations...

Bag of words

CBOW

n-grams

word2vec 
    - use
    - advantage
    - disadvantage

word cloud

Bias in embedding

Tokenization vs Vectorization

'''
NLTK - Preprocessing:

# ============================================================
# NLP PREPROCESSING (USING NLTK ONLY)
# Focus: ONLY preprocessing steps (no ML / classification)
# ============================================================

nltk_preprocessing = {

    # --------------------------------------------------------
    # 1. TOKENIZATION
    # --------------------------------------------------------
    "tokenization": [
        ("word_tokenize(text)",
         "Split text into words/tokens",
         "Better than split(), handles punctuation"),

        ("sent_tokenize(text)",
         "Split text into sentences",
         "Useful for document-level processing"),
    ],

    # --------------------------------------------------------
    # 2. STOPWORD REMOVAL
    # --------------------------------------------------------
    "stopwords": [
        ("stopwords.words('english')",
         "List of common words (the, is, and, etc.)",
         "Removes non-informative words"),
    ],

    # --------------------------------------------------------
    # 3. STEMMING
    # --------------------------------------------------------
    "stemming": [
        ("PorterStemmer().stem(word)",
         "Reduce word to root form (running → run)",
         "Fast but not always linguistically correct"),

        ("LancasterStemmer().stem(word)",
         "More aggressive stemming",
         "May distort words more"),
    ],

    # --------------------------------------------------------
    # 4. LEMMATIZATION
    # --------------------------------------------------------
    "lemmatization": [
        ("WordNetLemmatizer().lemmatize(word)",
         "Convert word to dictionary form",
         "More accurate than stemming"),

        ("lemmatize(word, pos='v')",
         "Use POS for better results",
         "Improves correctness"),
    ],

    # --------------------------------------------------------
    # 5. PART-OF-SPEECH (POS) TAGGING
    # --------------------------------------------------------
    "pos_tagging": [
        ("pos_tag(tokens)",
         "Assign grammar tags (noun, verb, etc.)",
         "Useful for advanced preprocessing"),
    ],

    # --------------------------------------------------------
    # 6. NAMED ENTITY RECOGNITION (BASIC)
    # --------------------------------------------------------
    "ner_chunking": [
        ("ne_chunk(pos_tag(tokens))",
         "Identify entities (Person, Org, Location)",
         "Used in information extraction"),
    ],

    # --------------------------------------------------------
    # 7. TEXT NORMALIZATION HELPERS
    # --------------------------------------------------------
    "normalization_helpers": [
        ("FreqDist(tokens)",
         "Count word frequency",
         "Useful for filtering rare/common words"),

        ("ngrams(tokens, n)",
         "Generate n-grams (pairs, triples)",
         "Useful for context-based processing"),
    ]
}


# ============================================================
# BASIC PIPELINE EXAMPLE (COMBINED)
# ============================================================

import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

text = "NLP is amazing and fun to learn!"

# Step 1: Tokenization
tokens = word_tokenize(text)

# Step 2: Lowercase (Python step, not NLTK but usually combined)
tokens = [w.lower() for w in tokens]

# Step 3: Stopword removal
filtered = [w for w in tokens if w not in stopwords.words('english')]

# Step 4: Stemming
stemmer = PorterStemmer()
stemmed = [stemmer.stem(w) for w in filtered]

print("Tokens:", tokens)
print("After Stopword Removal:", filtered)
print("After Stemming:", stemmed)


# ============================================================
# KEY INSIGHT
# ============================================================

# Python preprocessing → cleaning (lowercase, regex, etc.)
# NLTK preprocessing → linguistic processing (tokens, roots, structure)
'''