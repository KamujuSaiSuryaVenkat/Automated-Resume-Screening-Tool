"""
Skill extraction module
Identifies and extracts technical skills from resumes
"""

import re
import logging
from config import SKILLS_DATABASE
from utils import Logger
from cleaner import TextCleaner

logger = Logger.get_logger(__name__)


class SkillExtractor:
    """Extract technical skills from resume text"""
    
    def __init__(self):
        """Initialize the skill extractor with skill database"""
        self.skills_database = SKILLS_DATABASE
        self.cleaner = TextCleaner()
        Logger.info("SkillExtractor initialized", "SKILL_EXTRACTOR")
    
    def extract_skills(self, text):
        """
        Extract skills from resume text
        
        Args:
            text (str): Resume text to extract skills from
            
        Returns:
            dict: Dictionary with skill categories and found skills
        """
        try:
            if not text:
                return {}
            
            # Normalize text to lowercase for matching
            text_lower = text.lower()
            
            found_skills = {}
            
            # Search for each skill in the database
            for skill_name, skill_keywords in self.skills_database.items():
                for keyword in skill_keywords:
                    # Use word boundaries for more accurate matching
                    pattern = r'\b' + re.escape(keyword) + r'\b'
                    if re.search(pattern, text_lower, re.IGNORECASE):
                        if skill_name not in found_skills:
                            found_skills[skill_name] = []
                        if keyword not in found_skills[skill_name]:
                            found_skills[skill_name].append(keyword)
                        break  # Found the skill, move to next skill
            
            logger.info(f"Found {len(found_skills)} unique skills")
            return found_skills
        
        except Exception as e:
            Logger.error(f"Error extracting skills: {e}", "SKILL_EXTRACTOR")
            raise
    
    def extract_skills_list(self, text):
        """
        Extract skills as a flat list
        
        Args:
            text (str): Resume text
            
        Returns:
            list: List of found skills
        """
        try:
            skills_dict = self.extract_skills(text)
            return list(skills_dict.keys())
        except Exception as e:
            Logger.error(f"Error extracting skills list: {e}", "SKILL_EXTRACTOR")
            raise
    
    def get_missing_skills(self, resume_text, job_description):
        """
        Find skills that are in job description but not in resume
        
        Args:
            resume_text (str): Resume text
            job_description (str): Job description text
            
        Returns:
            list: List of missing skills
        """
        try:
            resume_skills = set(self.extract_skills_list(resume_text))
            jd_skills = set(self.extract_skills_list(job_description))
            
            missing_skills = jd_skills - resume_skills
            
            logger.info(f"Missing skills: {len(missing_skills)}")
            return sorted(list(missing_skills))
        
        except Exception as e:
            Logger.error(f"Error finding missing skills: {e}", "SKILL_EXTRACTOR")
            raise
    
    def get_skill_categories(self):
        """
        Get skill categories from database
        
        Returns:
            list: List of unique skill categories
        """
        return list(self.skills_database.keys())
    
    def add_custom_skill(self, skill_name, keywords):
        """
        Add a custom skill to the database
        
        Args:
            skill_name (str): Name of the skill
            keywords (list): List of keywords for the skill
        """
        try:
            self.skills_database[skill_name] = keywords
            Logger.info(f"Added custom skill: {skill_name}", "SKILL_EXTRACTOR")
        except Exception as e:
            Logger.error(f"Error adding custom skill: {e}", "SKILL_EXTRACTOR")
            raise
    
    def get_skill_confidence(self, text, skill_name):
        """
        Get confidence score for a skill based on mentions in text
        
        Args:
            text (str): Resume text
            skill_name (str): Skill name to search for
            
        Returns:
            float: Confidence score (0-1)
        """
        try:
            if skill_name not in self.skills_database:
                return 0.0
            
            text_lower = text.lower()
            keywords = self.skills_database[skill_name]
            
            mention_count = 0
            for keyword in keywords:
                pattern = r'\b' + re.escape(keyword) + r'\b'
                matches = re.findall(pattern, text_lower, re.IGNORECASE)
                mention_count += len(matches)
            
            # Confidence based on number of mentions (max 5)
            confidence = min(mention_count / 5.0, 1.0)
            
            return confidence
        
        except Exception as e:
            Logger.error(f"Error calculating skill confidence: {e}", "SKILL_EXTRACTOR")
            raise
    
    def get_detailed_skill_analysis(self, text):
        """
        Get detailed analysis of skills including confidence scores
        
        Args:
            text (str): Resume text
            
        Returns:
            dict: Detailed skill analysis with confidence scores
        """
        try:
            skills_dict = self.extract_skills(text)
            detailed_analysis = {}
            
            for skill_name in skills_dict:
                confidence = self.get_skill_confidence(text, skill_name)
                detailed_analysis[skill_name] = {
                    "found": True,
                    "confidence": round(confidence, 2),
                    "keywords": skills_dict[skill_name]
                }
            
            logger.info(f"Generated detailed analysis for {len(detailed_analysis)} skills")
            return detailed_analysis
        
        except Exception as e:
            Logger.error(f"Error in detailed analysis: {e}", "SKILL_EXTRACTOR")
            raise


if __name__ == "__main__":
    # Example usage
    extractor = SkillExtractor()
    
    sample_resume = """
    Python Developer
    Skills: Python, SQL, Django, NumPy, Pandas, Machine Learning
    Experience with AWS and Docker
    """
    
    skills = extractor.extract_skills(sample_resume)
    print("Found Skills:", skills)
    
    skills_list = extractor.extract_skills_list(sample_resume)
    print("Skills List:", skills_list)
    
    sample_jd = "Job Description: We need Python, Java, Kubernetes expertise"
    missing = extractor.get_missing_skills(sample_resume, sample_jd)
    print("Missing Skills:", missing)
