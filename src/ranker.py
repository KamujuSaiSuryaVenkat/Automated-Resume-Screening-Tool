"""
Candidate ranking module
Ranks candidates by ATS scores
"""

import logging
from utils import Logger

logger = Logger.get_logger(__name__)


class CandidateRanker:
    """Rank and classify candidates based on ATS scores"""
    
    def __init__(self, shortlist_threshold=70, reject_threshold=40):
        """
        Initialize the ranker
        
        Args:
            shortlist_threshold (float): Score threshold for shortlisting
            reject_threshold (float): Score threshold for rejection
        """
        self.shortlist_threshold = shortlist_threshold
        self.reject_threshold = reject_threshold
        Logger.info("CandidateRanker initialized", "RANKER")
    
    def rank_candidates(self, candidate_scores):
        """
        Rank candidates in descending order of scores
        
        Args:
            candidate_scores (dict): Dictionary with candidate names and scores
            
        Returns:
            list: List of tuples (candidate_name, score) sorted by score descending
        """
        try:
            if not candidate_scores:
                raise ValueError("Empty candidate scores")
            
            # Sort by score in descending order
            ranked = sorted(candidate_scores.items(), 
                          key=lambda x: x[1], 
                          reverse=True)
            
            logger.info(f"Ranked {len(ranked)} candidates")
            return ranked
        
        except Exception as e:
            Logger.error(f"Error ranking candidates: {e}", "RANKER")
            raise
    
    def assign_status(self, score):
        """
        Assign candidate status based on score
        
        Args:
            score (float): ATS score (0-100)
            
        Returns:
            str: Status (SHORTLISTED, REJECTED, or PENDING)
        """
        try:
            if score >= self.shortlist_threshold:
                return "SHORTLISTED"
            elif score < self.reject_threshold:
                return "REJECTED"
            else:
                return "PENDING"
        except Exception as e:
            Logger.error(f"Error assigning status: {e}", "RANKER")
            raise
    
    def get_shortlist(self, candidate_scores):
        """
        Get shortlisted candidates
        
        Args:
            candidate_scores (dict): Dictionary with candidate names and scores
            
        Returns:
            list: List of shortlisted candidates with scores
        """
        try:
            ranked = self.rank_candidates(candidate_scores)
            shortlisted = [(name, score) for name, score in ranked 
                          if score >= self.shortlist_threshold]
            
            logger.info(f"Shortlisted {len(shortlisted)} candidates")
            return shortlisted
        
        except Exception as e:
            Logger.error(f"Error getting shortlist: {e}", "RANKER")
            raise
    
    def get_rejected(self, candidate_scores):
        """
        Get rejected candidates
        
        Args:
            candidate_scores (dict): Dictionary with candidate names and scores
            
        Returns:
            list: List of rejected candidates with scores
        """
        try:
            ranked = self.rank_candidates(candidate_scores)
            rejected = [(name, score) for name, score in ranked 
                       if score < self.reject_threshold]
            
            logger.info(f"Rejected {len(rejected)} candidates")
            return rejected
        
        except Exception as e:
            Logger.error(f"Error getting rejected: {e}", "RANKER")
            raise
    
    def get_pending(self, candidate_scores):
        """
        Get pending candidates
        
        Args:
            candidate_scores (dict): Dictionary with candidate names and scores
            
        Returns:
            list: List of pending candidates with scores
        """
        try:
            ranked = self.rank_candidates(candidate_scores)
            pending = [(name, score) for name, score in ranked 
                      if self.reject_threshold <= score < self.shortlist_threshold]
            
            logger.info(f"Pending {len(pending)} candidates")
            return pending
        
        except Exception as e:
            Logger.error(f"Error getting pending: {e}", "RANKER")
            raise
    
    def get_ranking_summary(self, candidate_scores):
        """
        Get summary of ranking statistics
        
        Args:
            candidate_scores (dict): Dictionary with candidate names and scores
            
        Returns:
            dict: Summary statistics
        """
        try:
            shortlist = self.get_shortlist(candidate_scores)
            rejected = self.get_rejected(candidate_scores)
            pending = self.get_pending(candidate_scores)
            
            scores = list(candidate_scores.values())
            
            summary = {
                "total_candidates": len(candidate_scores),
                "shortlisted": len(shortlist),
                "rejected": len(rejected),
                "pending": len(pending),
                "average_score": round(sum(scores) / len(scores), 2) if scores else 0,
                "highest_score": round(max(scores), 2) if scores else 0,
                "lowest_score": round(min(scores), 2) if scores else 0,
                "shortlist_threshold": self.shortlist_threshold,
                "reject_threshold": self.reject_threshold,
            }
            
            logger.info(f"Generated ranking summary: {summary}")
            return summary
        
        except Exception as e:
            Logger.error(f"Error generating ranking summary: {e}", "RANKER")
            raise
    
    def get_top_candidates(self, candidate_scores, top_n=5):
        """
        Get top N candidates
        
        Args:
            candidate_scores (dict): Dictionary with candidate names and scores
            top_n (int): Number of top candidates to return
            
        Returns:
            list: List of top N candidates with scores
        """
        try:
            ranked = self.rank_candidates(candidate_scores)
            return ranked[:top_n]
        
        except Exception as e:
            Logger.error(f"Error getting top candidates: {e}", "RANKER")
            raise
    
    def create_detailed_ranking(self, candidate_data):
        """
        Create detailed ranking with additional information
        
        Args:
            candidate_data (dict): Dictionary with candidate info
                Format: {
                    "candidate_name": {
                        "score": float,
                        "skills": list,
                        "experience": float,
                        "education": str,
                        ...
                    }
                }
            
        Returns:
            list: List of dicts with ranking details
        """
        try:
            detailed = []
            
            for rank, (name, data) in enumerate(
                sorted(candidate_data.items(), 
                      key=lambda x: x[1].get("score", 0), 
                      reverse=True), 
                1
            ):
                score = data.get("score", 0)
                status = self.assign_status(score)
                
                detail = {
                    "rank": rank,
                    "candidate_name": name,
                    "score": score,
                    "status": status,
                    "skills": data.get("skills", []),
                    "experience": data.get("experience", "Not specified"),
                    "education": data.get("education", "Not specified"),
                }
                
                detailed.append(detail)
            
            logger.info(f"Created detailed ranking for {len(detailed)} candidates")
            return detailed
        
        except Exception as e:
            Logger.error(f"Error creating detailed ranking: {e}", "RANKER")
            raise


if __name__ == "__main__":
    # Example usage
    ranker = CandidateRanker(shortlist_threshold=70, reject_threshold=40)
    
    scores = {
        "John Doe": 85,
        "Jane Smith": 45,
        "Bob Johnson": 92,
        "Alice Brown": 35,
    }
    
    ranked = ranker.rank_candidates(scores)
    print("Ranked Candidates:", ranked)
    
    shortlist = ranker.get_shortlist(scores)
    print("Shortlisted:", shortlist)
    
    summary = ranker.get_ranking_summary(scores)
    print("Summary:", summary)
