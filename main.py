"""
Main application file for Automated Resume Screening Tool
Orchestrates the entire resume screening workflow
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from src.extractor import ResumeExtractor
from src.cleaner import TextCleaner
from src.skill_extractor import SkillExtractor
from src.matcher import ResumeMatcher
from src.scorer import ATSScorer
from src.ranker import CandidateRanker
from src.report_generator import ReportGenerator
from src.visualizer import Visualizer
from src.utils import Logger, print_section_header, print_subsection_header, create_timestamp
from config import RESUMES_DIR, JOB_DESCRIPTIONS_DIR, ATS_CONFIG


class ResumeScreeningPipeline:
    """Main pipeline for resume screening"""
    
    def __init__(self):
        """Initialize pipeline components"""
        self.extractor = ResumeExtractor()
        self.cleaner = TextCleaner()
        self.skill_extractor = SkillExtractor()
        self.matcher = ResumeMatcher()
        self.scorer = ATSScorer()
        self.ranker = CandidateRanker(
            shortlist_threshold=ATS_CONFIG["shortlist_threshold"],
            reject_threshold=ATS_CONFIG["reject_threshold"]
        )
        self.report_generator = ReportGenerator()
        self.visualizer = Visualizer()
        
        Logger.info("ResumeScreeningPipeline initialized", "PIPELINE")
    
    def screen_resumes(self, resumes_dict, job_description):
        """
        Screen multiple resumes against a job description
        
        Args:
            resumes_dict (dict): Dictionary with resume names and texts
            job_description (str): Job description text
            
        Returns:
            dict: Screening results
        """
        print_section_header("RESUME SCREENING PROCESS")
        
        results = []
        candidate_scores = {}
        
        print(f"Processing {len(resumes_dict)} resumes against job description...\n")
        
        for resume_name, resume_text in resumes_dict.items():
            print_subsection_header(f"Processing: {resume_name}")
            
            # 1. Clean resume text
            cleaned_resume = self.cleaner.clean_text(resume_text)
            cleaned_jd = self.cleaner.clean_text(job_description)
            
            # 2. Extract skills
            found_skills = self.skill_extractor.extract_skills_list(resume_text)
            required_skills = self.skill_extractor.extract_skills_list(job_description)
            
            # 3. Calculate skills match
            skills_score = self.scorer.calculate_skills_score(found_skills, required_skills)
            print(f"  ✓ Skills Match: {skills_score:.2%}")
            
            # 4. Match resume to JD
            tfidf_score = self.matcher.match_resume_to_jd(cleaned_resume, cleaned_jd)
            print(f"  ✓ TF-IDF Match: {tfidf_score:.2%}")
            
            # 5. Calculate final ATS score
            ats_score = self.scorer.calculate_score(
                skills_match=tfidf_score,
                experience_match=0.6,
                education_match=0.7,
                certifications_match=0.5
            )
            print(f"  ✓ ATS Score: {ats_score:.2f}/100")
            
            # 6. Get status
            status = self.ranker.assign_status(ats_score)
            print(f"  ✓ Status: {status}")
            
            # Store results
            candidate_scores[resume_name] = ats_score
            
            results.append({
                'candidate_name': resume_name,
                'score': ats_score,
                'status': status,
                'skills_found': len(found_skills),
                'required_skills_matched': len(set(found_skills) & set(required_skills)),
                'total_required_skills': len(required_skills),
                'skills': ', '.join(found_skills),
                'tfidf_score': tfidf_score,
            })
        
        # 7. Rank candidates
        print_section_header("CANDIDATE RANKING")
        ranked = self.ranker.rank_candidates(candidate_scores)
        
        for rank, (name, score) in enumerate(ranked, 1):
            status = self.ranker.assign_status(score)
            print(f"{rank}. {name:30} | Score: {score:6.2f} | Status: {status}")
        
        # 8. Generate summary
        print_section_header("SCREENING SUMMARY")
        summary = self.ranker.get_ranking_summary(candidate_scores)
        
        print(f"Total Candidates: {summary['total_candidates']}")
        print(f"Shortlisted: {summary['shortlisted']}")
        print(f"Rejected: {summary['rejected']}")
        print(f"Pending: {summary['pending']}")
        print(f"Average Score: {summary['average_score']:.2f}")
        print(f"Highest Score: {summary['highest_score']:.2f}")
        print(f"Lowest Score: {summary['lowest_score']:.2f}")
        
        # 9. Generate reports
        print_section_header("GENERATING REPORTS")
        
        csv_report = self.report_generator.generate_csv_report(results)
        print(f"✓ CSV Report: {csv_report}")
        
        excel_report = self.report_generator.generate_excel_report(results)
        print(f"✓ Excel Report: {excel_report}")
        
        json_report = self.report_generator.export_to_json(results)
        print(f"✓ JSON Report: {json_report}")
        
        # 10. Generate visualizations
        print_section_header("GENERATING VISUALIZATIONS")
        
        scores_list = [r['score'] for r in results]
        dist_chart = self.visualizer.plot_score_distribution(scores_list)
        print(f"✓ Score Distribution: {dist_chart}")
        
        ranking_chart = self.visualizer.plot_candidate_rankings(ranked, top_n=len(ranked))
        print(f"✓ Rankings Chart: {ranking_chart}")
        
        status_counts = {
            'SHORTLISTED': summary['shortlisted'],
            'REJECTED': summary['rejected'],
            'PENDING': summary['pending']
        }
        status_chart = self.visualizer.plot_status_distribution(status_counts)
        print(f"✓ Status Distribution: {status_chart}")
        
        print_section_header("SCREENING COMPLETE")
        print(f"Timestamp: {create_timestamp()}")
        print(f"Report Directory: {self.report_generator.get_report_directory()}")
        print(f"Charts Directory: {self.visualizer.get_charts_directory()}")
        
        return {
            'results': results,
            'summary': summary,
            'ranked': ranked,
            'reports': {
                'csv': csv_report,
                'excel': excel_report,
                'json': json_report,
            },
            'charts': {
                'distribution': dist_chart,
                'rankings': ranking_chart,
                'status': status_chart,
            }
        }
    
    def screen_single_resume(self, resume_path, job_description_path):
        """
        Screen a single resume against a job description
        
        Args:
            resume_path (str): Path to resume file
            job_description_path (str): Path to job description file
            
        Returns:
            dict: Screening result
        """
        # Extract text
        resume_text = self.extractor.extract_resume_text(resume_path)
        
        with open(job_description_path, 'r') as f:
            job_description = f.read()
        
        # Process as batch of one
        resumes_dict = {Path(resume_path).name: resume_text}
        return self.screen_resumes(resumes_dict, job_description)


def main():
    """Main entry point"""
    
    print_section_header("AUTOMATED RESUME SCREENING TOOL")
    print("Version: 1.0.0")
    print("AI-Powered Applicant Tracking System (ATS)")
    
    # Initialize pipeline
    pipeline = ResumeScreeningPipeline()
    
    # Load resumes
    print_section_header("LOADING RESUMES")
    resumes_dict = pipeline.extractor.extract_batch_resumes(RESUMES_DIR)
    
    if not resumes_dict:
        print("ERROR: No resumes found!")
        return
    
    print(f"✓ Loaded {len(resumes_dict)} resumes:")
    for name in resumes_dict.keys():
        print(f"  - {name}")
    
    # Load job description (use Python Developer position as example)
    print_section_header("LOADING JOB DESCRIPTION")
    job_description_path = JOB_DESCRIPTIONS_DIR / "job_python_developer.txt"
    
    with open(job_description_path, 'r') as f:
        job_description = f.read()
    
    print(f"✓ Loaded: {job_description_path.name}")
    
    # Run screening pipeline
    results = pipeline.screen_resumes(resumes_dict, job_description)
    
    print("\n✓ Resume screening completed successfully!")
    print(f"Check reports in: {pipeline.report_generator.get_report_directory()}")
    print(f"Check charts in: {pipeline.visualizer.get_charts_directory()}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        Logger.error(f"Application error: {e}", "MAIN")
        print(f"\nERROR: {e}")
        sys.exit(1)
