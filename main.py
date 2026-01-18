
import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#input text     
text = ("My name is Dieu. I’m from Ho Chi Minh City. I’m 21 years old. My email is ndxdieu2211@gmail.com. My favorite drink is milk coffee. I love animals, especially cats. They are so adorable. My hobbies are listening to music, shopping online, and watching YouTube. I also love playing sports like basketball.")
print("Original Text:\n", text)
print("-" * 60)

# nltk.download('punkt')
# nltk.download('punkt_tab')
# nltk.download('stopwords')
# nltk.download('wordnet')
# nltk.download('omw-1.4')

# Tokenization
tokens = word_tokenize(text)
print("Tokens:\n", tokens)
print("-" * 60)

# Lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercased Tokens:\n", lower_tokens)
print("-" * 60)

# Stopword Removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words]
print("Filtered Tokens (Stopwords Removed):\n", filtered_tokens)
print("-" * 60)

# Punctuation Removal
punctuation_table = str.maketrans('', '', string.punctuation)
punctuation_free_tokens = [token.translate(punctuation_table) for token in filtered_tokens if token.translate(punctuation_table)]
print("Punctuation-Free Tokens:\n", punctuation_free_tokens)
print("-" * 60)

# Stemming
stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(token) for token in punctuation_free_tokens]
print("Stemmed Tokens:\n", stemmed_tokens)
print("-" * 60)

# Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_free_tokens]
print("Lemmatized Tokens:\n", lemmatized_tokens)
print("-" * 60)

# Text Normalization Function
def normalize_text(input_text):
    tokens = word_tokenize(input_text)
    lower_tokens = [token.lower() for token in tokens]
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [token for token in lower_tokens if token not in stop_words]
    punctuation_table = str.maketrans('', '', string.punctuation)
    punctuation_free_tokens = [token.translate(punctuation_table) for token in filtered_tokens if token.translate(punctuation_table)]
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_free_tokens]
    return lemmatized_tokens
normalized_tokens = normalize_text(text)
print("Normalized Tokens from Function:\n", normalized_tokens)
print("-" * 60)

# Regex-based Name Extraction (Simple Heuristic)
extracted_names = re.findall(r'\b[A-Z][a-z]*\b', text)
print("Extracted Names:\n", extracted_names)
print("-" * 60)

# Regex-based Email Extraction
extracted_emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
print("Extracted Emails:\n", extracted_emails)
print("-" * 60)

# Regex-based Age Extraction
extracted_ages = re.findall(r'\b\d{1,3}\s+years?\s+old\b', text)
print("Extracted Ages:\n", extracted_ages)
print("-" * 60)
                            


