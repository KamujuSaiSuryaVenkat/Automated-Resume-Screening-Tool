"""
Text cleaning and preprocessing module
"""

import re
import logging
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk
from utils import Logger

logger = Logger.get_logger(__name__)

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')


class TextCleaner:
    """Clean and preprocess resume text"""
    
    def __init__(self):
        """Initialize the cleaner with stopwords"""
        self.stop_words = set(stopwords.words('english'))
        Logger.info("TextCleaner initialized", "CLEANER")
    
    def clean_text(self, text):
        """
        Clean text by removing special characters, extra whitespace, etc.
        
        Args:
            text (str): Raw text to clean
            
        Returns:
            str: Cleaned text
        """
        try:
            if not text:
                return ""
            
            # Convert to lowercase
            text = text.lower()
            
            # Remove URLs
            text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
            
            # Remove email addresses
            text = re.sub(r'\S+@\S+', '', text)
            
            # Remove special characters but keep spaces and hyphens
            text = re.sub(r'[^a-zA-Z0-9\s\-]', ' ', text)
            
            # Remove multiple spaces
            text = re.sub(r'\s+', ' ', text)
            
            # Strip leading and trailing whitespace
            text = text.strip()
            
            logger.debug(f"Cleaned text: {len(text)} characters")
            return text
        
        except Exception as e:
            Logger.error(f"Error cleaning text: {e}", "CLEANER")
            raise
    
    def remove_stopwords(self, text):
        """
        Remove common English stopwords from text
        
        Args:
            text (str): Text with stopwords
            
        Returns:
            str: Text without stopwords
        """
        try:
            if not text:
                return ""
            
            # Tokenize text
            words = text.split()
            
            # Remove stopwords
            filtered_words = [word for word in words if word not in self.stop_words]
            
            # Rejoin words
            cleaned_text = ' '.join(filtered_words)
            
            logger.debug(f"Removed stopwords. Remaining words: {len(filtered_words)}")
            return cleaned_text
        
        except Exception as e:
            Logger.error(f"Error removing stopwords: {e}", "CLEANER")
            raise
    
    def normalize_text(self, text):
        """
        Normalize text by combining cleaning and stopword removal
        
        Args:
            text (str): Raw text to normalize
            
        Returns:
            str: Normalized text
        """
        try:
            # Clean text
            cleaned = self.clean_text(text)
            
            # Remove stopwords
            normalized = self.remove_stopwords(cleaned)
            
            logger.debug("Text normalized successfully")
            return normalized
        
        except Exception as e:
            Logger.error(f"Error normalizing text: {e}", "CLEANER")
            raise
    
    def remove_extra_whitespace(self, text):
        """
        Remove extra whitespace and normalize spaces
        
        Args:
            text (str): Text with extra whitespace
            
        Returns:
            str: Text with normalized whitespace
        """
        try:
            text = re.sub(r'\s+', ' ', text)
            return text.strip()
        except Exception as e:
            Logger.error(f"Error removing whitespace: {e}", "CLEANER")
            raise
    
    def remove_numbers(self, text):
        """
        Remove all numbers from text
        
        Args:
            text (str): Text containing numbers
            
        Returns:
            str: Text without numbers
        """
        try:
            text = re.sub(r'\d+', '', text)
            return self.remove_extra_whitespace(text)
        except Exception as e:
            Logger.error(f"Error removing numbers: {e}", "CLEANER")
            raise
    
    def extract_keywords(self, text, top_n=20):
        """
        Extract top keywords from text
        
        Args:
            text (str): Text to extract keywords from
            top_n (int): Number of top keywords to return
            
        Returns:
            list: List of top keywords
        """
        try:
            # Clean and tokenize
            cleaned = self.clean_text(text)
            words = cleaned.split()
            
            # Remove stopwords and short words
            keywords = [w for w in words if w not in self.stop_words and len(w) > 2]
            
            # Count frequency
            from collections import Counter
            word_freq = Counter(keywords)
            
            # Get top keywords
            top_keywords = word_freq.most_common(top_n)
            
            logger.debug(f"Extracted {len(top_keywords)} keywords")
            return [keyword for keyword, freq in top_keywords]
        
        except Exception as e:
            Logger.error(f"Error extracting keywords: {e}", "CLEANER")
            raise
    
    def get_word_count(self, text):
        """
        Get word count from text
        
        Args:
            text (str): Text to count words from
            
        Returns:
            int: Number of words
        """
        try:
            words = text.split()
            return len(words)
        except Exception as e:
            Logger.error(f"Error counting words: {e}", "CLEANER")
            raise
    
    def get_unique_words(self, text):
        """
        Get unique words from text
        
        Args:
            text (str): Text to get unique words from
            
        Returns:
            set: Set of unique words
        """
        try:
            words = set(text.split())
            return words
        except Exception as e:
            Logger.error(f"Error getting unique words: {e}", "CLEANER")
            raise


if __name__ == "__main__":
    # Example usage
    cleaner = TextCleaner()
    
    sample_text = """
    John Doe
    john.doe@email.com
    http://example.com
    
    Experienced Python Developer with 5+ years of experience.
    Skills: Python, SQL, Django, REST APIs
    """
    
    cleaned = cleaner.clean_text(sample_text)
    print("Cleaned:", cleaned)
    
    normalized = cleaner.normalize_text(sample_text)
    print("Normalized:", normalized)
    
    keywords = cleaner.extract_keywords(sample_text)
    print("Keywords:", keywords)
