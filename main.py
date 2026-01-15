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
# input text 
text = (" My name is Ngo Minh Quan . I am studying at University of Information Technology. I love programming in Python and JavaScript!"
    "I am 20 years old. I would describe myself as a dedicated and curious student. Outside of my academic studies, my biggest passion is my hobby: researching technology. I look forward to getting to know all of you better. Thank you!"
    "My goal is to improve myself step by step in 2026! Contact me anytime @HUFLIT #StudentLife, contact me: minhquanngo087@gmail.com :)"
)
print("Original Text:\n", text)
print("-" * 60)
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
#Punctuation Removal 
punctuation_table = str.maketrans('', '', string.punctuation)
punctuation_free_tokens = [token.translate(punctuation_table) for token in filtered_tokens if token.translate(punctuation_table)]
print("Punctuation-free Tokens:\n", punctuation_free_tokens)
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
# Text normalization
normalized_tokens = []
for token in lemmatized_tokens:
    # Remove non-alphanumeric characters
    token = token.lower() 
    token = re.sub(r'[^a-zA-Z0-9]', '', token)
    token = token.strip() 
    if token:
        normalized_tokens.append(token)
print("Normalized Tokens:\n", normalized_tokens)
print("-" * 60)

#regex to find name, aged and email
name_pattern = r'Ngo Minh Quan'
age_pattern = r'\b\d{2}\b'  # Assuming age is a two-digit number
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
names = re.findall(name_pattern, text)
ages = re.findall(age_pattern, text)
emails = re.findall(email_pattern, text)
print("Extracted Names:\n", names)
print("Extracted Ages:\n", ages)
print("Extracted Emails:\n", emails)
print("-" * 60)