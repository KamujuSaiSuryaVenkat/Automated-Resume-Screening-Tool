"""
Report generation module
Generates CSV and Excel reports for candidate screening
"""

import logging
import pandas as pd
from pathlib import Path
from config import REPORTS_DIR
from utils import Logger, create_timestamp, sanitize_filename

logger = Logger.get_logger(__name__)


class ReportGenerator:
    """Generate reports for resume screening results"""
    
    def __init__(self, output_dir=REPORTS_DIR):
        """
        Initialize the report generator
        
        Args:
            output_dir (str): Directory to save reports
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        Logger.info("ReportGenerator initialized", "REPORT_GENERATOR")
    
    def generate_csv_report(self, results, filename=None):
        """
        Generate CSV report from screening results
        
        Args:
            results (list): List of candidate results
            filename (str): Output filename
            
        Returns:
            str: Path to generated report
        """
        try:
            if not results:
                raise ValueError("Empty results")
            
            # Generate filename if not provided
            if not filename:
                filename = f"screening_report_{create_timestamp()}.csv"
            
            # Ensure safe filename
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            # Create DataFrame
            df = pd.DataFrame(results)
            
            # Save to CSV
            df.to_csv(output_path, index=False)
            
            logger.info(f"CSV report generated: {output_path}")
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error generating CSV report: {e}", "REPORT_GENERATOR")
            raise
    
    def generate_excel_report(self, results, filename=None, include_summary=True):
        """
        Generate Excel report from screening results
        
        Args:
            results (list): List of candidate results
            filename (str): Output filename
            include_summary (bool): Include summary sheet
            
        Returns:
            str: Path to generated report
        """
        try:
            if not results:
                raise ValueError("Empty results")
            
            # Generate filename if not provided
            if not filename:
                filename = f"screening_report_{create_timestamp()}.xlsx"
            
            # Ensure safe filename
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            # Create DataFrame
            df = pd.DataFrame(results)
            
            # Create Excel writer
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # Write main results
                df.to_excel(writer, sheet_name='Results', index=False)
                
                # Write summary if requested
                if include_summary:
                    summary_data = self._create_summary_data(results)
                    summary_df = pd.DataFrame(summary_data)
                    summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            logger.info(f"Excel report generated: {output_path}")
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error generating Excel report: {e}", "REPORT_GENERATOR")
            raise
    
    def _create_summary_data(self, results):
        """
        Create summary data from results
        
        Args:
            results (list): List of candidate results
            
        Returns:
            list: Summary data
        """
        try:
            summary = []
            
            # Count by status
            status_counts = {}
            total_score = 0
            scores = []
            
            for result in results:
                status = result.get('status', 'UNKNOWN')
                status_counts[status] = status_counts.get(status, 0) + 1
                
                score = result.get('score', 0)
                total_score += score
                scores.append(score)
            
            # Add statistics
            summary.append({
                'Metric': 'Total Candidates',
                'Value': len(results)
            })
            
            summary.append({
                'Metric': 'Average Score',
                'Value': round(total_score / len(results), 2) if results else 0
            })
            
            summary.append({
                'Metric': 'Highest Score',
                'Value': max(scores) if scores else 0
            })
            
            summary.append({
                'Metric': 'Lowest Score',
                'Value': min(scores) if scores else 0
            })
            
            # Add status counts
            for status, count in status_counts.items():
                summary.append({
                    'Metric': f'{status} Count',
                    'Value': count
                })
            
            return summary
        
        except Exception as e:
            Logger.error(f"Error creating summary data: {e}", "REPORT_GENERATOR")
            raise
    
    def generate_ranking_report(self, ranked_candidates, filename=None):
        """
        Generate ranking report
        
        Args:
            ranked_candidates (list): List of ranked candidates
            filename (str): Output filename
            
        Returns:
            str: Path to generated report
        """
        try:
            if not ranked_candidates:
                raise ValueError("Empty ranked candidates")
            
            # Generate filename if not provided
            if not filename:
                filename = f"ranking_report_{create_timestamp()}.csv"
            
            # Convert to list of dicts with rank
            results = []
            for rank, (name, score) in enumerate(ranked_candidates, 1):
                results.append({
                    'Rank': rank,
                    'Candidate Name': name,
                    'Score': score
                })
            
            return self.generate_csv_report(results, filename)
        
        except Exception as e:
            Logger.error(f"Error generating ranking report: {e}", "REPORT_GENERATOR")
            raise
    
    def generate_detailed_report(self, candidate_details, filename=None):
        """
        Generate detailed candidate report with skills and other info
        
        Args:
            candidate_details (list): List of candidate detail dicts
            filename (str): Output filename
            
        Returns:
            str: Path to generated report
        """
        try:
            if not candidate_details:
                raise ValueError("Empty candidate details")
            
            # Generate filename if not provided
            if not filename:
                filename = f"detailed_report_{create_timestamp()}.xlsx"
            
            # Ensure safe filename
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            # Create Excel writer with multiple sheets
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # Main details
                df_details = pd.DataFrame(candidate_details)
                df_details.to_excel(writer, sheet_name='Candidates', index=False)
                
                # Skills summary
                skills_summary = self._extract_skills_summary(candidate_details)
                if skills_summary:
                    df_skills = pd.DataFrame(skills_summary)
                    df_skills.to_excel(writer, sheet_name='Skills', index=False)
            
            logger.info(f"Detailed report generated: {output_path}")
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error generating detailed report: {e}", "REPORT_GENERATOR")
            raise
    
    def _extract_skills_summary(self, candidate_details):
        """
        Extract skills summary from candidate details
        
        Args:
            candidate_details (list): List of candidate detail dicts
            
        Returns:
            list: Skills summary
        """
        try:
            from collections import Counter
            
            all_skills = []
            for candidate in candidate_details:
                skills = candidate.get('skills', [])
                if isinstance(skills, list):
                    all_skills.extend(skills)
                elif isinstance(skills, str):
                    all_skills.extend(skills.split(','))
            
            skill_counts = Counter(all_skills)
            
            summary = []
            for skill, count in skill_counts.most_common():
                summary.append({
                    'Skill': skill.strip(),
                    'Frequency': count,
                    'Percentage': round(count / len(candidate_details) * 100, 2) if candidate_details else 0
                })
            
            return summary
        
        except Exception as e:
            Logger.error(f"Error extracting skills summary: {e}", "REPORT_GENERATOR")
            return []
    
    def export_to_json(self, results, filename=None):
        """
        Export results to JSON format
        
        Args:
            results (list): List of results
            filename (str): Output filename
            
        Returns:
            str: Path to generated report
        """
        try:
            import json
            
            if not results:
                raise ValueError("Empty results")
            
            # Generate filename if not provided
            if not filename:
                filename = f"report_{create_timestamp()}.json"
            
            # Ensure safe filename
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            # Save to JSON
            with open(output_path, 'w') as f:
                json.dump(results, f, indent=4, default=str)
            
            logger.info(f"JSON report generated: {output_path}")
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error exporting to JSON: {e}", "REPORT_GENERATOR")
            raise
    
    def get_report_directory(self):
        """Get the report directory path"""
        return str(self.output_dir)


if __name__ == "__main__":
    # Example usage
    generator = ReportGenerator()
    
    sample_results = [
        {
            'Rank': 1,
            'Candidate': 'John Doe',
            'Score': 85,
            'Status': 'SHORTLISTED',
            'Skills': 'Python, SQL'
        },
        {
            'Rank': 2,
            'Candidate': 'Jane Smith',
            'Score': 45,
            'Status': 'REJECTED',
            'Skills': 'Java'
        }
    ]
    
    csv_path = generator.generate_csv_report(sample_results)
    print(f"CSV Report: {csv_path}")
    
    excel_path = generator.generate_excel_report(sample_results)
    print(f"Excel Report: {excel_path}")
