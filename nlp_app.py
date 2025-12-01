import streamlit as st
from textblob import TextBlob
import re
import nltk
from nltk.stem.wordnet import WordNetLemmatizer

# Download necessary NLTK data (required for Streamlit Cloud)
try:
    nltk.data.find('corpora/wordnet')
    nltk.data.find('corpora/omw-1.4')
except LookupError:
    nltk.download('wordnet')
    nltk.download('omw-1.4')

def run_nlp_app():
    st.title("Sentiment Analysis NLP App")
    st.subheader("Enter text to analyze its sentiment")

    # Get user input
    raw_text = st.text_area("Enter Text Here", "Type something...")

    # Logic when button is clicked
    if st.button("Analyze"):
        # 1. Cleaning the text
        text = raw_text
        # Keeping only Text and digits
        text = re.sub(r"[^A-Za-z0-9]", " ", text)
        # Removes Whitespaces (and specific case 's)
        text = re.sub(r"\'s", " ", text)
        # Removing Links if any
        text = re.sub(r"http\S+", " link ", text)
        # Removes Punctuations and Numbers
        text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)
        
        # Splitting Text (required for lemmatization loop)
        text_list = text.split()
        
        # 2. Lemmatization
        lemmatizer = WordNetLemmatizer()
        # [FILLED BLANK]: lemmatize(word)
        lemmatized_words = [lemmatizer.lemmatize(word) for word in text_list]
        # [FILLED BLANK]: join the list back into a string
        clean_text = " ".join(lemmatized_words)
        
        # 3. Sentiment Analysis
        blob = TextBlob(clean_text)
        result = blob.sentiment.polarity
        
        # 4. Display Results
        # [FILLED BLANKS]: Logic for thresholds
        if result > 0:
            custom_emoji = ':blush:'
            st.success('Happy : {}'.format(custom_emoji))
        elif result < 0:
            custom_emoji = ':disappointed:'
            st.warning('Sad : {}'.format(custom_emoji))
        else:
            custom_emoji = ':confused:'
            st.info('Confused : {}'.format(custom_emoji))
            
        st.success("Polarity Score is: {}".format(result))

if __name__ == '__main__':
    run_nlp_app()