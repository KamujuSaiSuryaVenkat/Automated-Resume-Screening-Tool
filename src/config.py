"""
Configuration settings for the Automated Resume Screening Tool
"""

import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RESUMES_DIR = DATA_DIR / "resumes"
JOB_DESCRIPTIONS_DIR = DATA_DIR / "job_descriptions"
SAMPLE_OUTPUT_DIR = DATA_DIR / "sample_output"

# Output directories
OUTPUT_DIR = PROJECT_ROOT / "output"
REPORTS_DIR = OUTPUT_DIR / "reports"
CHARTS_DIR = OUTPUT_DIR / "charts"

# Logs directory
LOGS_DIR = PROJECT_ROOT / "logs"

# Create directories if they don't exist
for directory in [RESUMES_DIR, JOB_DESCRIPTIONS_DIR, SAMPLE_OUTPUT_DIR, REPORTS_DIR, CHARTS_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# ATS Configuration
ATS_CONFIG = {
    "min_score": 0,
    "max_score": 100,
    "shortlist_threshold": 70,  # Score >= 70 is shortlisted
    "reject_threshold": 40,     # Score < 40 is rejected
}

# Scoring Weights
SCORING_WEIGHTS = {
    "skills_match": 0.40,          # 40%
    "experience_match": 0.30,      # 30%
    "education_match": 0.20,       # 20%
    "certifications_match": 0.10,  # 10%
}

# Stop words for text cleaning
CUSTOM_STOPWORDS = {
    'experience', 'year', 'years', 'work', 'worked', 'working',
    'company', 'companies', 'job', 'position', 'project', 'projects',
    'develop', 'developed', 'developing', 'develop', 'manage', 'managed',
    'team', 'teams', 'responsible', 'responsibility', 'responsibilities',
}

# Predefined skill database
SKILLS_DATABASE = {
    # Programming Languages
    "Python": ["python", "py"],
    "Java": ["java"],
    "C++": ["c++", "cpp"],
    "C#": ["c#", "csharp", "c sharp"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript", "ts"],
    "SQL": ["sql", "mysql", "postgresql", "oracle"],
    "R": ["r programming", "r language"],
    "Go": ["golang", "go"],
    "Rust": ["rust"],
    
    # Data Science & ML
    "Machine Learning": ["machine learning", "ml", "deep learning"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy", "np"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Keras": ["keras"],
    "Matplotlib": ["matplotlib"],
    "Plotly": ["plotly"],
    "Seaborn": ["seaborn"],
    "Statistics": ["statistics", "statistical analysis"],
    "Data Analysis": ["data analysis", "data analytics"],
    
    # Web Development
    "Django": ["django"],
    "Flask": ["flask"],
    "FastAPI": ["fastapi"],
    "React": ["react", "reactjs"],
    "Vue": ["vue", "vuejs"],
    "Angular": ["angular"],
    "Node.js": ["node.js", "nodejs", "node"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    
    # Databases
    "MongoDB": ["mongodb"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "Oracle": ["oracle"],
    "Firebase": ["firebase"],
    "Redis": ["redis"],
    
    # Cloud & DevOps
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Google Cloud": ["google cloud", "gcp"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "CI/CD": ["ci/cd", "continuous integration", "continuous deployment"],
    "Jenkins": ["jenkins"],
    "Git": ["git", "github", "gitlab"],
    
    # Data & BI Tools
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Looker": ["looker"],
    "QlikView": ["qlikview"],
    
    # Other Tools & Frameworks
    "Jupyter": ["jupyter", "jupyter notebook"],
    "Anaconda": ["anaconda", "conda"],
    "pip": ["pip"],
    "Bash": ["bash", "shell"],
    "Linux": ["linux", "unix"],
    "Agile": ["agile", "scrum"],
    "REST API": ["rest api", "rest", "api"],
    "GraphQL": ["graphql"],
    "Apache Spark": ["apache spark", "spark"],
    "Hadoop": ["hadoop"],
}

# File format configuration
SUPPORTED_FILE_FORMATS = [".pdf", ".docx", ".txt"]
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

# Text processing
MIN_TEXT_LENGTH = 50
MIN_WORD_LENGTH = 2

# Matching configuration
VECTORIZER_CONFIG = {
    "max_features": 5000,
    "min_df": 1,
    "max_df": 0.95,
    "ngram_range": (1, 2),
}

# Logging configuration
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
        },
    },
    "handlers": {
        "default": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            "formatter": "standard",
        },
        "file": {
            "level": "DEBUG",
            "class": "logging.FileHandler",
            "filename": LOGS_DIR / "resume_screening.log",
            "formatter": "standard",
        },
    },
    "loggers": {
        "": {
            "handlers": ["default", "file"],
            "level": "DEBUG",
            "propagate": False
        },
    }
}
