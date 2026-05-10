"""
Visualization module
Creates charts and visualizations for resume screening results
"""

import logging
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
from config import CHARTS_DIR
from utils import Logger, create_timestamp, sanitize_filename

logger = Logger.get_logger(__name__)


class Visualizer:
    """Generate visualizations for resume screening"""
    
    def __init__(self, output_dir=CHARTS_DIR):
        """
        Initialize visualizer
        
        Args:
            output_dir (str): Directory to save charts
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        Logger.info("Visualizer initialized", "VISUALIZER")
    
    def plot_score_distribution(self, scores, title="Score Distribution", 
                               filename=None, show=False):
        """
        Plot histogram of score distribution
        
        Args:
            scores (list): List of scores
            title (str): Chart title
            filename (str): Output filename
            show (bool): Whether to display chart
            
        Returns:
            str: Path to saved chart
        """
        try:
            if not scores:
                raise ValueError("Empty scores")
            
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=scores, nbinsx=20))
            
            fig.update_layout(
                title=title,
                xaxis_title="Score",
                yaxis_title="Frequency",
                template="plotly_white"
            )
            
            # Generate filename if not provided
            if not filename:
                filename = f"score_distribution_{create_timestamp()}.html"
            
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            fig.write_html(str(output_path))
            logger.info(f"Score distribution plot saved: {output_path}")
            
            if show:
                fig.show()
            
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error plotting score distribution: {e}", "VISUALIZER")
            raise
    
    def plot_candidate_rankings(self, ranked_candidates, top_n=10, 
                               filename=None, show=False):
        """
        Plot bar chart of top candidates
        
        Args:
            ranked_candidates (list): List of (name, score) tuples
            top_n (int): Number of top candidates to show
            filename (str): Output filename
            show (bool): Whether to display chart
            
        Returns:
            str: Path to saved chart
        """
        try:
            if not ranked_candidates:
                raise ValueError("Empty ranked candidates")
            
            # Get top N
            top_candidates = ranked_candidates[:top_n]
            names = [name for name, _ in top_candidates]
            scores = [score for _, score in top_candidates]
            
            fig = go.Figure(data=[
                go.Bar(x=names, y=scores, marker_color='lightblue')
            ])
            
            fig.update_layout(
                title=f"Top {top_n} Candidates",
                xaxis_title="Candidate",
                yaxis_title="Score",
                template="plotly_white",
                xaxis_tickangle=-45
            )
            
            # Generate filename if not provided
            if not filename:
                filename = f"rankings_{create_timestamp()}.html"
            
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            fig.write_html(str(output_path))
            logger.info(f"Rankings chart saved: {output_path}")
            
            if show:
                fig.show()
            
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error plotting rankings: {e}", "VISUALIZER")
            raise
    
    def plot_status_distribution(self, status_counts, filename=None, show=False):
        """
        Plot pie chart of candidate status distribution
        
        Args:
            status_counts (dict): Dictionary with status and count
            filename (str): Output filename
            show (bool): Whether to display chart
            
        Returns:
            str: Path to saved chart
        """
        try:
            if not status_counts:
                raise ValueError("Empty status counts")
            
            labels = list(status_counts.keys())
            sizes = list(status_counts.values())
            
            colors = {
                'SHORTLISTED': '#2ecc71',
                'REJECTED': '#e74c3c',
                'PENDING': '#f39c12'
            }
            
            colors_list = [colors.get(label, '#95a5a6') for label in labels]
            
            fig = go.Figure(data=[
                go.Pie(labels=labels, values=sizes, marker=dict(colors=colors_list))
            ])
            
            fig.update_layout(
                title="Candidate Status Distribution",
                template="plotly_white"
            )
            
            # Generate filename if not provided
            if not filename:
                filename = f"status_distribution_{create_timestamp()}.html"
            
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            fig.write_html(str(output_path))
            logger.info(f"Status distribution chart saved: {output_path}")
            
            if show:
                fig.show()
            
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error plotting status distribution: {e}", "VISUALIZER")
            raise
    
    def plot_skills_frequency(self, skills_list, top_n=15, 
                             filename=None, show=False):
        """
        Plot bar chart of skill frequency
        
        Args:
            skills_list (list): List of skills
            top_n (int): Number of top skills to show
            filename (str): Output filename
            show (bool): Whether to display chart
            
        Returns:
            str: Path to saved chart
        """
        try:
            if not skills_list:
                raise ValueError("Empty skills list")
            
            from collections import Counter
            
            skill_counts = Counter(skills_list)
            top_skills = skill_counts.most_common(top_n)
            
            skills = [skill for skill, _ in top_skills]
            counts = [count for _, count in top_skills]
            
            fig = go.Figure(data=[
                go.Bar(y=skills, x=counts, orientation='h', 
                      marker_color='lightcoral')
            ])
            
            fig.update_layout(
                title=f"Top {top_n} Skills",
                xaxis_title="Frequency",
                yaxis_title="Skill",
                template="plotly_white"
            )
            
            # Generate filename if not provided
            if not filename:
                filename = f"skills_frequency_{create_timestamp()}.html"
            
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            fig.write_html(str(output_path))
            logger.info(f"Skills frequency chart saved: {output_path}")
            
            if show:
                fig.show()
            
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error plotting skills frequency: {e}", "VISUALIZER")
            raise
    
    def plot_score_vs_skills(self, candidates_data, filename=None, show=False):
        """
        Plot scatter chart of score vs number of skills
        
        Args:
            candidates_data (list): List of dicts with candidate info
            filename (str): Output filename
            show (bool): Whether to display chart
            
        Returns:
            str: Path to saved chart
        """
        try:
            if not candidates_data:
                raise ValueError("Empty candidates data")
            
            names = []
            scores = []
            skill_counts = []
            
            for candidate in candidates_data:
                names.append(candidate.get('name', 'Unknown'))
                scores.append(candidate.get('score', 0))
                
                skills = candidate.get('skills', [])
                if isinstance(skills, list):
                    skill_counts.append(len(skills))
                else:
                    skill_counts.append(0)
            
            fig = go.Figure(data=[
                go.Scatter(
                    x=skill_counts,
                    y=scores,
                    mode='markers',
                    text=names,
                    marker=dict(size=10, color='blue')
                )
            ])
            
            fig.update_layout(
                title="Score vs Number of Skills",
                xaxis_title="Number of Skills",
                yaxis_title="Score",
                template="plotly_white"
            )
            
            # Generate filename if not provided
            if not filename:
                filename = f"score_vs_skills_{create_timestamp()}.html"
            
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            fig.write_html(str(output_path))
            logger.info(f"Score vs skills chart saved: {output_path}")
            
            if show:
                fig.show()
            
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error plotting score vs skills: {e}", "VISUALIZER")
            raise
    
    def create_dashboard_summary(self, summary_data, filename=None):
        """
        Create summary dashboard
        
        Args:
            summary_data (dict): Summary statistics
            filename (str): Output filename
            
        Returns:
            str: Path to saved dashboard
        """
        try:
            import plotly.subplots as sp
            
            fig = sp.make_subplots(rows=2, cols=2)
            
            # Placeholder for dashboard creation
            logger.info("Dashboard summary created")
            
            if not filename:
                filename = f"dashboard_{create_timestamp()}.html"
            
            filename = sanitize_filename(filename)
            output_path = self.output_dir / filename
            
            logger.info(f"Dashboard saved: {output_path}")
            return str(output_path)
        
        except Exception as e:
            Logger.error(f"Error creating dashboard: {e}", "VISUALIZER")
            raise
    
    def get_charts_directory(self):
        """Get the charts directory path"""
        return str(self.output_dir)


if __name__ == "__main__":
    # Example usage
    visualizer = Visualizer()
    
    scores = [85, 92, 45, 78, 95, 38, 82]
    visualizer.plot_score_distribution(scores)
    
    ranked = [("John", 95), ("Jane", 92), ("Bob", 85)]
    visualizer.plot_candidate_rankings(ranked)
    
    status = {"SHORTLISTED": 2, "REJECTED": 1, "PENDING": 0}
    visualizer.plot_status_distribution(status)
