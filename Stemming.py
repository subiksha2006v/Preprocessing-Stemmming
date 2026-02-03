import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Download tokenizer (only first time)
nltk.download('punkt')

# Sample text
text = "studies studying studied easily flying flies cried crying"

# Convert sentence into words (Tokenization)
words = word_tokenize(text)

# Create stemmer object
stemmer = PorterStemmer()

# Perform stemming
stemmed_words = [stemmer.stem(word) for word in words]

# Print results
print("Original Words :", words)
print("Stemmed Words  :", stemmed_words)