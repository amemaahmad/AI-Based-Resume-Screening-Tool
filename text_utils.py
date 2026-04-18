import nltk
from nltk.tokenize import word_tokenize
import re

# Automatically download 'punkt' if not found
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

def clean_text(text):
    text = text.lower()  # lowercase everything
    text = re.sub(r'\s+', ' ', text)  # remove extra spaces
    text = re.sub(r'[^\w\s]', '', text)  # remove punctuation
    tokens = text.split()  # simple tokenization using split
    return ' '.join(tokens)

