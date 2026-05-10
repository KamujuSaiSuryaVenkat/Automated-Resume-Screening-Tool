"""
ATS Scoring module
Calculates weighted ATS scores for candidates
"""

import logging
from config import SCORING_WEIGHTS, ATS_CONFIG
from utils import Logger, safe_divide

logger = Logger.get_logger(__name__)


class ATSScorer:
    """Calculate ATS scores for resume screening"""
    
    def __init__(self):
        """Initialize the scorer with weights"""
        self.weights = SCORING_WEIGHTS
        self.config = ATS_CONFIG
        Logger.info("ATSScorer initialized", "SCORER")
    
    def calculate_score(self, 
                       skills_match,
                       experience_match=0.5,
                       education_match=0.5,
                       certifications_match=0.5):
        """
        Calculate weighted ATS score
        
        Scoring Formula:
        ATS_Score = (Skills_Match × 0.40) + 
                    (Experience_Match × 0.30) + 
                    (Education_Match × 0.20) + 
                    (Certifications_Match × 0.10)
        
        All input scores should be between 0 and 1.
        
        Args:
            skills_match (float): Skills matching score (0-1)
            experience_match (float): Experience matching score (0-1)
            education_match (float): Education matching score (0-1)
            certifications_match (float): Certifications matching score (0-1)
            
        Returns:
            float: Weighted ATS score (0-100)
        """
        try:
            # Validate inputs are between 0 and 1
            scores = [skills_match, experience_match, education_match, certifications_match]
            for score in scores:
                if not 0 <= score <= 1:
                    Logger.warning(f"Score out of range: {score}", "SCORER")
            
            # Calculate weighted score
            weighted_score = (
                skills_match * self.weights["skills_match"] +
                experience_match * self.weights["experience_match"] +
                education_match * self.weights["education_match"] +
                certifications_match * self.weights["certifications_match"]
            )
            
            # Normalize to 0-100 scale
            final_score = weighted_score * 100
            
            # Ensure score is within bounds
            final_score = max(self.config["min_score"], 
                            min(final_score, self.config["max_score"]))
            
            logger.debug(f"Calculated ATS score: {final_score:.2f}")
            return round(final_score, 2)
        
        except Exception as e:
            Logger.error(f"Error calculating ATS score: {e}", "SCORER")
            raise
    
    def normalize_score(self, score, min_val=0, max_val=1):
        """
        Normalize a score to 0-1 range
        
        Args:
            score (float): Score to normalize
            min_val (float): Minimum value of the score
            max_val (float): Maximum value of the score
            
        Returns:
            float: Normalized score (0-1)
        """
        try:
            if max_val == min_val:
                return 0.0
            
            normalized = (score - min_val) / (max_val - min_val)
            normalized = max(0, min(1, normalized))
            
            return round(normalized, 4)
        
        except Exception as e:
            Logger.error(f"Error normalizing score: {e}", "SCORER")
            raise
    
    def get_status(self, score):
        """
        Get candidate status based on ATS score
        
        Args:
            score (float): ATS score (0-100)
            
        Returns:
            str: Status (SHORTLISTED, REJECTED, or PENDING)
        """
        try:
            if score >= self.config["shortlist_threshold"]:
                return "SHORTLISTED"
            elif score < self.config["reject_threshold"]:
                return "REJECTED"
            else:
                return "PENDING"
        except Exception as e:
            Logger.error(f"Error getting status: {e}", "SCORER")
            raise
    
    def calculate_skills_score(self, found_skills, required_skills):
        """
        Calculate skills matching score
        
        Args:
            found_skills (list): List of found skills in resume
            required_skills (list): List of required skills in JD
            
        Returns:
            float: Skills score (0-1)
        """
        try:
            if not required_skills:
                return 0.5
            
            found_set = set(skill.lower() for skill in found_skills)
            required_set = set(skill.lower() for skill in required_skills)
            
            # Calculate intersection
            matched = found_set & required_set
            
            # Score is the ratio of matched skills to required skills
            score = safe_divide(len(matched), len(required_set), default=0)
            
            logger.debug(f"Skills score: {score:.4f}")
            return round(score, 4)
        
        except Exception as e:
            Logger.error(f"Error calculating skills score: {e}", "SCORER")
            raise
    
    def calculate_experience_score(self, years_of_experience, required_years=5):
        """
        Calculate experience matching score
        
        Args:
            years_of_experience (float): Years of experience
            required_years (float): Required years of experience
            
        Returns:
            float: Experience score (0-1)
        """
        try:
            if years_of_experience >= required_years:
                return 1.0
            
            # Partial credit for partial experience
            score = safe_divide(years_of_experience, required_years, default=0)
            score = min(1.0, score)
            
            logger.debug(f"Experience score: {score:.4f}")
            return round(score, 4)
        
        except Exception as e:
            Logger.error(f"Error calculating experience score: {e}", "SCORER")
            raise
    
    def calculate_education_score(self, education_level, required_education="Bachelor"):
        """
        Calculate education matching score
        
        Args:
            education_level (str): Education level found
            required_education (str): Required education level
            
        Returns:
            float: Education score (0-1)
        """
        try:
            education_hierarchy = {
                "high_school": 0,
                "diploma": 0.25,
                "associate": 0.5,
                "bachelor": 0.75,
                "master": 0.9,
                "phd": 1.0
            }
            
            education_level_lower = education_level.lower() if education_level else "high_school"
            required_lower = required_education.lower() if required_education else "bachelor"
            
            found_score = education_hierarchy.get(education_level_lower, 0.5)
            required_score = education_hierarchy.get(required_lower, 0.75)
            
            # If found education is >= required, give full score
            if found_score >= required_score:
                score = 1.0
            else:
                # Partial credit
                score = found_score / required_score if required_score > 0 else 0
            
            score = min(1.0, score)
            
            logger.debug(f"Education score: {score:.4f}")
            return round(score, 4)
        
        except Exception as e:
            Logger.error(f"Error calculating education score: {e}", "SCORER")
            raise
    
    def calculate_certifications_score(self, certifications, required_certifications=None):
        """
        Calculate certifications matching score
        
        Args:
            certifications (list): List of certifications found
            required_certifications (list): List of required certifications
            
        Returns:
            float: Certifications score (0-1)
        """
        try:
            if not required_certifications:
                # If no specific certifications required, any cert is a bonus
                return min(1.0, len(certifications) * 0.25)
            
            found_set = set(cert.lower() for cert in certifications)
            required_set = set(cert.lower() for cert in required_certifications)
            
            matched = found_set & required_set
            
            score = safe_divide(len(matched), len(required_set), default=0)
            
            logger.debug(f"Certifications score: {score:.4f}")
            return round(score, 4)
        
        except Exception as e:
            Logger.error(f"Error calculating certifications score: {e}", "SCORER")
            raise


if __name__ == "__main__":
    # Example usage
    scorer = ATSScorer()
    
    # Example ATS score calculation
    score = scorer.calculate_score(
        skills_match=0.85,
        experience_match=0.7,
        education_match=0.9,
        certifications_match=0.5
    )
    
    print(f"ATS Score: {score}")
    print(f"Status: {scorer.get_status(score)}")
    
    # Example skills score
    found = ["Python", "SQL", "Django"]
    required = ["Python", "Java", "SQL"]
    skills_score = scorer.calculate_skills_score(found, required)
    print(f"Skills Score: {skills_score}")
