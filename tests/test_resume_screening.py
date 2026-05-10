"""
Test suite for Resume Screening Tool
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from src.cleaner import TextCleaner
from src.skill_extractor import SkillExtractor
from src.matcher import ResumeMatcher
from src.scorer import ATSScorer
from src.ranker import CandidateRanker


def test_text_cleaner():
    """Test text cleaner"""
    print("\n=== Testing TextCleaner ===")
    cleaner = TextCleaner()
    
    sample_text = "Hello! Visit https://example.com or email test@email.com"
    cleaned = cleaner.clean_text(sample_text)
    assert len(cleaned) > 0, "Cleaned text should not be empty"
    print("✓ clean_text works")
    
    normalized = cleaner.normalize_text(sample_text)
    assert len(normalized) > 0, "Normalized text should not be empty"
    print("✓ normalize_text works")
    
    keywords = cleaner.extract_keywords("Python Django Flask REST API")
    assert len(keywords) > 0, "Keywords should be extracted"
    print(f"✓ extract_keywords works: {keywords}")


def test_skill_extractor():
    """Test skill extractor"""
    print("\n=== Testing SkillExtractor ===")
    extractor = SkillExtractor()
    
    sample_resume = "Python developer with Django, SQL, and AWS experience"
    skills = extractor.extract_skills_list(sample_resume)
    assert "Python" in skills, "Python should be found"
    print(f"✓ extract_skills works: {skills}")
    
    missing = extractor.get_missing_skills(sample_resume, "We need Python and Kubernetes")
    assert "Kubernetes" in missing, "Kubernetes should be in missing"
    print(f"✓ get_missing_skills works: {missing}")


def test_matcher():
    """Test resume matcher"""
    print("\n=== Testing ResumeMatcher ===")
    matcher = ResumeMatcher()
    
    resume = "Python developer with 5 years experience"
    jd = "We need Python developers"
    
    similarity = matcher.match_resume_to_jd(resume, jd)
    assert 0 <= similarity <= 1, "Similarity should be between 0 and 1"
    assert similarity > 0.5, "Similarity should be reasonably high"
    print(f"✓ match_resume_to_jd works: {similarity:.4f}")


def test_scorer():
    """Test ATS scorer"""
    print("\n=== Testing ATSScorer ===")
    scorer = ATSScorer()
    
    score = scorer.calculate_score(0.85, 0.7, 0.9, 0.5)
    assert 0 <= score <= 100, "Score should be between 0 and 100"
    assert score > 70, "Score should be > 70"
    print(f"✓ calculate_score works: {score}")
    
    status = scorer.get_status(score)
    assert status in ["SHORTLISTED", "REJECTED", "PENDING"], "Status should be valid"
    print(f"✓ get_status works: {status}")
    
    skills_score = scorer.calculate_skills_score(["Python", "SQL"], ["Python", "Java"])
    assert 0 <= skills_score <= 1, "Skills score should be 0-1"
    print(f"✓ calculate_skills_score works: {skills_score:.2%}")


def test_ranker():
    """Test candidate ranker"""
    print("\n=== Testing CandidateRanker ===")
    ranker = CandidateRanker()
    
    scores = {"Alice": 85, "Bob": 95, "Charlie": 35}
    ranked = ranker.rank_candidates(scores)
    assert ranked[0][0] == "Bob", "Bob should be first (highest score)"
    print(f"✓ rank_candidates works: {ranked}")
    
    shortlist = ranker.get_shortlist(scores)
    assert len(shortlist) == 2, "Should have 2 shortlisted"
    print(f"✓ get_shortlist works: {len(shortlist)} shortlisted")
    
    summary = ranker.get_ranking_summary(scores)
    assert summary["total_candidates"] == 3, "Total should be 3"
    print(f"✓ get_ranking_summary works: {summary}")


def test_edge_cases():
    """Test edge cases"""
    print("\n=== Testing Edge Cases ===")
    
    cleaner = TextCleaner()
    # Empty text
    assert cleaner.clean_text("") == "", "Empty text should return empty"
    print("✓ Empty text handled")
    
    # Single word
    result = cleaner.clean_text("Python")
    assert result == "python", "Single word should be lowercased"
    print("✓ Single word handled")
    
    ranker = CandidateRanker()
    # Single candidate
    ranked = ranker.rank_candidates({"Alice": 85})
    assert len(ranked) == 1, "Single candidate should work"
    print("✓ Single candidate handled")


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*50)
    print("AUTOMATED RESUME SCREENING TOOL - TEST SUITE")
    print("="*50)
    
    try:
        test_text_cleaner()
        test_skill_extractor()
        test_matcher()
        test_scorer()
        test_ranker()
        test_edge_cases()
        
        print("\n" + "="*50)
        print("✓ ALL TESTS PASSED!")
        print("="*50 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}\n")
        return False
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")
        return False
    
    return True


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
