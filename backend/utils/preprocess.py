# import string

# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize

# nltk.download('punkt')
# nltk.download('stopwords')

# stop_words = set(stopwords.words('english'))
# import nltk

# def clean_text(text):

#     text = text.lower()

#     text = text.translate(
#         str.maketrans('', '', string.punctuation)
#     )

#     words = word_tokenize(text)

#     filtered_words = [

#         word for word in words

#         if word not in stop_words
#     ]

#     return " ".join(filtered_words)


import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required NLTK data
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

# Stopwords
stop_words = set(stopwords.words('english'))

def clean_text(text):

    # Handle empty or non-string values
    text = str(text)

    # Convert to lowercase
    text = text.lower()

    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Tokenize words
    words = word_tokenize(text)

    # Remove stopwords
    words = [word for word in words if word not in stop_words]

    # Join words back into sentence
    return " ".join(words)