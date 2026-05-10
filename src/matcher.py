"""
Resume-to-Job Description matching module
Uses TF-IDF vectorization and cosine similarity
"""

import logging
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from config import VECTORIZER_CONFIG
from utils import Logger

logger = Logger.get_logger(__name__)


class ResumeMatcher:
    """Match resumes against job descriptions using TF-IDF and cosine similarity"""
    
    def __init__(self):
        """Initialize the matcher with TF-IDF vectorizer"""
        self.vectorizer = TfidfVectorizer(**VECTORIZER_CONFIG)
        Logger.info("ResumeMatcher initialized", "MATCHER")
    
    def vectorize_documents(self, documents):
        """
        Vectorize documents using TF-IDF
        
        Mathematical Background:
        TF-IDF (Term Frequency-Inverse Document Frequency) converts text to numerical vectors.
        
        Formula:
        TF(t,d) = (Number of times term t appears in document d) / (Total terms in document d)
        IDF(t) = log(Total documents / Documents containing term t)
        TF-IDF(t,d) = TF(t,d) × IDF(t)
        
        Args:
            documents (list): List of document strings
            
        Returns:
            tuple: (TF-IDF matrix, feature names)
        """
        try:
            if not documents or not any(documents):
                raise ValueError("Empty documents list")
            
            # Fit and transform documents
            tfidf_matrix = self.vectorizer.fit_transform(documents)
            feature_names = self.vectorizer.get_feature_names_out()
            
            logger.info(f"Vectorized {len(documents)} documents")
            logger.debug(f"Created TF-IDF matrix shape: {tfidf_matrix.shape}")
            
            return tfidf_matrix, feature_names
        
        except Exception as e:
            Logger.error(f"Error vectorizing documents: {e}", "MATCHER")
            raise
    
    def compute_similarity(self, vector1, vector2):
        """
        Compute cosine similarity between two vectors
        
        Mathematical Background:
        Cosine Similarity measures the cosine of the angle between two vectors.
        
        Formula:
        similarity = (A · B) / (||A|| × ||B||)
        
        where:
        - A · B is the dot product
        - ||A|| and ||B|| are the magnitudes
        - Result ranges from 0 to 1
        
        Args:
            vector1: First vector (sparse matrix)
            vector2: Second vector (sparse matrix)
            
        Returns:
            float: Similarity score between 0 and 1
        """
        try:
            # Compute cosine similarity
            similarity = cosine_similarity(vector1, vector2)[0][0]
            
            # Ensure result is between 0 and 1
            similarity = max(0, min(1, similarity))
            
            logger.debug(f"Computed similarity: {similarity:.4f}")
            return similarity
        
        except Exception as e:
            Logger.error(f"Error computing similarity: {e}", "MATCHER")
            raise
    
    def match_resume_to_jd(self, resume_text, job_description):
        """
        Match a resume against a job description and return similarity score
        
        Args:
            resume_text (str): Resume text
            job_description (str): Job description text
            
        Returns:
            float: Similarity score (0-1)
        """
        try:
            if not resume_text or not job_description:
                raise ValueError("Resume or job description text is empty")
            
            # Vectorize both documents
            documents = [job_description, resume_text]
            tfidf_matrix, _ = self.vectorize_documents(documents)
            
            # Get vectors
            jd_vector = tfidf_matrix[0]
            resume_vector = tfidf_matrix[1]
            
            # Compute similarity
            similarity = self.compute_similarity(jd_vector, resume_vector)
            
            logger.info(f"Resume-JD similarity: {similarity:.4f}")
            return similarity
        
        except Exception as e:
            Logger.error(f"Error matching resume to JD: {e}", "MATCHER")
            raise
    
    def match_multiple_resumes_to_jd(self, resumes_dict, job_description):
        """
        Match multiple resumes against a single job description
        
        Args:
            resumes_dict (dict): Dictionary with resume names and texts
            job_description (str): Job description text
            
        Returns:
            dict: Dictionary with resume names and similarity scores
        """
        try:
            if not resumes_dict or not job_description:
                raise ValueError("Empty resumes or job description")
            
            results = {}
            
            for resume_name, resume_text in resumes_dict.items():
                try:
                    similarity = self.match_resume_to_jd(resume_text, job_description)
                    results[resume_name] = similarity
                except Exception as e:
                    Logger.warning(f"Error matching {resume_name}: {e}", "MATCHER")
                    results[resume_name] = 0.0
            
            logger.info(f"Matched {len(results)} resumes against JD")
            return results
        
        except Exception as e:
            Logger.error(f"Error in batch matching: {e}", "MATCHER")
            raise
    
    def get_top_matching_words(self, resume_text, job_description, top_n=10):
        """
        Get top matching words/terms between resume and job description
        
        Args:
            resume_text (str): Resume text
            job_description (str): Job description text
            top_n (int): Number of top matching terms to return
            
        Returns:
            list: List of top matching terms
        """
        try:
            documents = [job_description, resume_text]
            tfidf_matrix, feature_names = self.vectorize_documents(documents)
            
            # Get vectors
            jd_vector = tfidf_matrix[0]
            resume_vector = tfidf_matrix[1]
            
            # Get common terms
            jd_terms = set(np.where(jd_vector.toarray()[0] > 0)[0])
            resume_terms = set(np.where(resume_vector.toarray()[0] > 0)[0])
            
            # Get intersection (common terms)
            common_term_indices = jd_terms & resume_terms
            
            if not common_term_indices:
                return []
            
            # Get term names and sort by combined TF-IDF score
            common_terms = []
            for idx in common_term_indices:
                term = feature_names[idx]
                score = (jd_vector.toarray()[0][idx] + resume_vector.toarray()[0][idx]) / 2
                common_terms.append((term, score))
            
            # Sort by score and get top N
            common_terms.sort(key=lambda x: x[1], reverse=True)
            top_terms = [term for term, score in common_terms[:top_n]]
            
            logger.debug(f"Found {len(top_terms)} top matching terms")
            return top_terms
        
        except Exception as e:
            Logger.error(f"Error getting top matching words: {e}", "MATCHER")
            raise


if __name__ == "__main__":
    # Example usage
    matcher = ResumeMatcher()
    
    jd = "Python developer with experience in Django, REST APIs, and SQL"
    resume = "Python programmer with Django and SQL expertise"
    
    similarity = matcher.match_resume_to_jd(resume, jd)
    print(f"Similarity Score: {similarity:.4f}")
    
    top_words = matcher.get_top_matching_words(resume, jd)
    print(f"Top Matching Words: {top_words}")
