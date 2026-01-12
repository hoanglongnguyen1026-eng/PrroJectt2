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
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Input text
text = """My name is Hoang Long, I'm from Viet Nam, my phone number is 0909871081.
I study at Ho Chi Minh City University of Foreign Languages - Information Technology.
My email is hoanglongnguyen.1026@gmail.com
My favorite activity is playing billiards and listening to music."""
print("Original Text:\n", text)
print("-" * 50)
# 1. Tokenization
tokens = word_tokenize(text)
print("Tokens:\n", tokens)
print("-" * 50)
# 2. Lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercased Tokens:\n", lower_tokens)
print("-" * 50)
#stop words
# 3. Stop Words Removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words and token not in string.punctuation]
print("Filtered Tokens (Stop Words Removed):\n", filtered_tokens)
print("-" * 50)
#punctuation removal
# 4. Punctuation Removal
punctuation_removed_tokens = [re.sub(r'[^\w\s]', '', token) for token in filtered_tokens if re.sub(r'[^\w\s]', '', token)]
print("Punctuation Removed Tokens:\n", punctuation_removed_tokens)
print("-" * 50)
# 5. Stemming
stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(token) for token in punctuation_removed_tokens]
print("Stemmed Tokens:\n", stemmed_tokens)
print("-" * 50)
# 6. Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_removed_tokens]
print("Lemmatized Tokens:\n", lemmatized_tokens)
print("-" * 50)
# Final Output
print("Final Processed Tokens:\n", lemmatized_tokens)  