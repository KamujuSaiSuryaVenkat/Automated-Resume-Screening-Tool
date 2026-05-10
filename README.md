# 🤖 Automated Resume Screening Tool

A comprehensive, industry-oriented Python project that implements an AI-powered Applicant Tracking System (ATS) for resume screening and candidate ranking.

![Python Version](https://img.shields.io/badge/Python-3.11+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules Explained](#modules-explained)
- [Machine Learning Details](#machine-learning-details)
- [Examples](#examples)
- [Testing](#testing)
- [Reports & Visualization](#reports--visualization)
- [Future Improvements](#future-improvements)
- [Learning Outcomes](#learning-outcomes)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project simulates how real **Applicant Tracking Systems (ATS)** work in companies. It automates the resume screening process by:

1. **Extracting** text from resume files (PDF, DOCX, TXT)
2. **Cleaning** and preprocessing resume text
3. **Extracting** technical skills using keyword matching
4. **Comparing** resumes against job descriptions using TF-IDF vectorization
5. **Calculating** weighted ATS scores
6. **Ranking** candidates and generating recommendations
7. **Generating** comprehensive reports and visualizations

### Real-World Applications
- **HR Departments**: Automate resume screening for bulk applications
- **Recruitment Agencies**: Process hundreds of resumes efficiently
- **Job Portals**: Rank candidates automatically
- **Startups**: Build custom ATS solutions
- **Corporate Talent Acquisition**: Streamline hiring pipelines

---

## ✨ Features

### Core Features
- ✅ **Multi-Format Support**: PDF, DOCX, TXT resume parsing
- ✅ **Intelligent Skill Extraction**: 60+ predefined technical skills
- ✅ **Text Preprocessing**: Cleaning, normalization, stopword removal
- ✅ **TF-IDF Matching**: Advanced NLP-based resume-JD comparison
- ✅ **Weighted Scoring**: Multi-factor ATS scoring system
- ✅ **Candidate Ranking**: Automated ranking and classification
- ✅ **Report Generation**: CSV, Excel, and JSON exports
- ✅ **Data Visualization**: Interactive Plotly charts
- ✅ **Batch Processing**: Screen multiple resumes simultaneously
- ✅ **Logging System**: Comprehensive application logging

### Dashboard Features
- 📤 Upload multiple resumes
- 📋 Paste job description
- 📊 Real-time screening results
- 📈 Interactive analytics dashboard
- ✅ Shortlist recommendations
- 🎨 Beautiful UI with Streamlit

---

## 🏗️ Architecture

### System Workflow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│           RESUME SCREENING PIPELINE                         │
└─────────────────────────────────────────────────────────────┘

1. INPUT LAYER
   ├── Resume Files (PDF, DOCX, TXT)
   ├── Job Description
   └── Configuration Settings

2. EXTRACTION LAYER
   ├── ResumeExtractor
   │   ├── extract_pdf_text()
   │   ├── extract_docx_text()
   │   ├── extract_txt_text()
   │   └── extract_batch_resumes()

3. PREPROCESSING LAYER
   ├── TextCleaner
   │   ├── clean_text()
   │   ├── remove_stopwords()
   │   ├── normalize_text()
   │   └── extract_keywords()

4. FEATURE EXTRACTION LAYER
   ├── SkillExtractor
   │   ├── extract_skills()
   │   ├── get_missing_skills()
   │   └── get_skill_confidence()

5. MATCHING LAYER
   ├── ResumeMatcher (TF-IDF + Cosine Similarity)
   │   ├── vectorize_documents()
   │   ├── compute_similarity()
   │   └── match_resume_to_jd()

6. SCORING LAYER
   ├── ATSScorer
   │   ├── calculate_score()
   │   ├── calculate_skills_score()
   │   ├── calculate_experience_score()
   │   ├── calculate_education_score()
   │   └── calculate_certifications_score()

7. RANKING LAYER
   ├── CandidateRanker
   │   ├── rank_candidates()
   │   ├── assign_status()
   │   ├── get_shortlist()
   │   └── get_ranking_summary()

8. OUTPUT LAYER
   ├── ReportGenerator
   │   ├── generate_csv_report()
   │   ├── generate_excel_report()
   │   └── export_to_json()
   └── Visualizer
       ├── plot_score_distribution()
       ├── plot_candidate_rankings()
       └── plot_status_distribution()
```

---

## 🛠️ Tech Stack

### Core Libraries
- **Python 3.11+**: Core language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Scikit-learn**: Machine learning and vectorization

### NLP Libraries
- **NLTK**: Natural language processing
- **Regex**: Text pattern matching
- **spaCy (Optional)**: Advanced NLP

### File Processing
- **pdfplumber**: PDF extraction
- **PyPDF2**: PDF manipulation
- **python-docx**: DOCX file handling

### Visualization
- **Matplotlib**: Static visualizations
- **Plotly**: Interactive charts
- **Streamlit**: Web interface

### Database & Reporting
- **Openpyxl**: Excel report generation

---

## 📥 Installation

### Prerequisites
- Python 3.11 or higher
- pip or conda
- 500MB disk space

### Step 1: Clone or Download
```bash
git clone https://github.com/yourusername/automated-resume-screening-tool.git
cd automated_resume_screening_tool
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download NLTK Data
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

### Step 5: Verify Installation
```bash
python tests/test_resume_screening.py
```

---

## 🚀 Usage

### Method 1: Command Line (Main Script)
```bash
python main.py
```

This will:
- Load all resumes from `data/resumes/`
- Screen them against `data/job_descriptions/job_python_developer.txt`
- Generate reports in `output/reports/`
- Create visualizations in `output/charts/`

### Method 2: Streamlit Dashboard (Web UI)
```bash
streamlit run dashboard/app.py
```

Then:
1. Open browser to `http://localhost:8501`
2. Upload resume files
3. Paste job description
4. Click "Screen Resumes"
5. View results, analytics, and exports

### Method 3: Python Script (Programmatic)
```python
from src.extractor import ResumeExtractor
from src.cleaner import TextCleaner
from src.skill_extractor import SkillExtractor
from src.matcher import ResumeMatcher
from src.scorer import ATSScorer

# Initialize components
extractor = ResumeExtractor()
cleaner = TextCleaner()
skill_extractor = SkillExtractor()
matcher = ResumeMatcher()
scorer = ATSScorer()

# Extract resume
resume_text = extractor.extract_resume_text("resume.pdf")

# Clean text
cleaned = cleaner.normalize_text(resume_text)

# Extract skills
skills = skill_extractor.extract_skills_list(resume_text)

# Match against JD
with open("job_description.txt") as f:
    jd = f.read()
similarity = matcher.match_resume_to_jd(resume_text, jd)

# Calculate score
score = scorer.calculate_score(similarity, 0.6, 0.7, 0.5)
print(f"ATS Score: {score}")
```

---

## 📂 Project Structure

```
automated_resume_screening_tool/
│
├── data/
│   ├── resumes/                    # Sample resume files
│   │   ├── resume_john_doe.txt
│   │   ├── resume_jane_smith.txt
│   │   └── ...
│   ├── job_descriptions/           # Sample job descriptions
│   │   ├── job_python_developer.txt
│   │   ├── job_data_scientist.txt
│   │   └── job_devops_engineer.txt
│   └── sample_output/              # Example outputs
│
├── output/
│   ├── reports/                    # Generated reports (CSV, Excel, JSON)
│   └── charts/                     # Generated visualizations (HTML)
│
├── screenshots/                    # UI screenshots for documentation
│
├── notebooks/                      # Jupyter notebooks (optional)
│
├── src/
│   ├── __init__.py
│   ├── config.py                   # Configuration settings
│   ├── utils.py                    # Utility functions and logging
│   ├── extractor.py                # Resume text extraction
│   ├── cleaner.py                  # Text preprocessing
│   ├── skill_extractor.py          # Skill extraction
│   ├── matcher.py                  # TF-IDF matching
│   ├── scorer.py                   # ATS scoring
│   ├── ranker.py                   # Candidate ranking
│   ├── report_generator.py         # Report generation
│   └── visualizer.py               # Data visualization
│
├── dashboard/
│   └── app.py                      # Streamlit web interface
│
├── logs/                           # Application logs
│
├── tests/
│   └── test_resume_screening.py    # Unit tests
│
├── main.py                         # Main entry point
├── requirements.txt                # Dependencies
├── README.md                       # This file
├── LICENSE                         # MIT License
└── .gitignore                      # Git ignore rules
```

---

## 📚 Modules Explained

### 1. `extractor.py` - Resume Extraction
Extracts text from multiple file formats.

**Key Functions:**
- `extract_pdf_text()`: Extract from PDF using pdfplumber
- `extract_docx_text()`: Extract from DOCX using python-docx
- `extract_txt_text()`: Read TXT files
- `extract_resume_text()`: Auto-detect format and extract
- `extract_batch_resumes()`: Process multiple files

**Example:**
```python
from src.extractor import ResumeExtractor

extractor = ResumeExtractor()
text = extractor.extract_resume_text("resume.pdf")
resumes = extractor.extract_batch_resumes("data/resumes/")
```

### 2. `cleaner.py` - Text Preprocessing
Cleans and normalizes text for analysis.

**Key Functions:**
- `clean_text()`: Remove special chars, URLs, emails
- `normalize_text()`: Combine cleaning and stopword removal
- `remove_stopwords()`: Filter common English words
- `extract_keywords()`: Get top keywords
- `get_word_count()`: Count unique/total words

**Example:**
```python
from src.cleaner import TextCleaner

cleaner = TextCleaner()
cleaned = cleaner.clean_text(resume_text)
keywords = cleaner.extract_keywords(resume_text, top_n=20)
```

### 3. `skill_extractor.py` - Skill Extraction
Identifies technical skills from text.

**Key Functions:**
- `extract_skills()`: Find all skills with confidence
- `extract_skills_list()`: Return skills as flat list
- `get_missing_skills()`: Compare resume vs JD
- `get_skill_confidence()`: Confidence score for skill

**Supported Skills:**
- 60+ Programming languages and frameworks
- Cloud platforms (AWS, Azure, GCP)
- Databases (SQL, MongoDB, etc.)
- Tools (Docker, Kubernetes, Jenkins)
- Data Science (TensorFlow, Pandas, etc.)

**Example:**
```python
from src.skill_extractor import SkillExtractor

extractor = SkillExtractor()
skills = extractor.extract_skills_list(resume_text)
missing = extractor.get_missing_skills(resume_text, jd_text)
```

### 4. `matcher.py` - TF-IDF Matching
Compares resumes against job descriptions using TF-IDF vectorization.

**Mathematical Background:**

**TF-IDF Formula:**
```
TF(t,d) = (Count of term t in doc d) / (Total terms in d)
IDF(t) = log(Total documents / Documents containing t)
TF-IDF(t,d) = TF(t,d) × IDF(t)
```

**Cosine Similarity:**
```
similarity = (A · B) / (||A|| × ||B||)
Range: 0 to 1 (higher = more similar)
```

**Key Functions:**
- `vectorize_documents()`: Convert text to TF-IDF vectors
- `compute_similarity()`: Calculate cosine similarity
- `match_resume_to_jd()`: Single resume matching
- `match_multiple_resumes_to_jd()`: Batch matching

**Example:**
```python
from src.matcher import ResumeMatcher

matcher = ResumeMatcher()
score = matcher.match_resume_to_jd(resume_text, jd_text)
# score: 0-1 (0.85 = 85% match)
```

### 5. `scorer.py` - ATS Scoring
Calculates weighted ATS scores for candidates.

**Scoring Formula:**
```
ATS_Score = (Skills × 0.40) + (Experience × 0.30) + 
            (Education × 0.20) + (Certifications × 0.10)
Final Score = ATS_Score × 100 (0-100 scale)
```

**Thresholds:**
- **Shortlisted**: Score ≥ 70
- **Pending**: 40 ≤ Score < 70
- **Rejected**: Score < 40

**Key Functions:**
- `calculate_score()`: Overall weighted score
- `calculate_skills_score()`: Skill matching percentage
- `calculate_experience_score()`: Experience level matching
- `calculate_education_score()`: Education level matching
- `get_status()`: Determine shortlist/reject/pending

**Example:**
```python
from src.scorer import ATSScorer

scorer = ATSScorer()
score = scorer.calculate_score(
    skills_match=0.85,
    experience_match=0.7,
    education_match=0.9,
    certifications_match=0.5
)
status = scorer.get_status(score)
```

### 6. `ranker.py` - Candidate Ranking
Ranks and classifies candidates.

**Key Functions:**
- `rank_candidates()`: Sort by score descending
- `assign_status()`: Get shortlist/reject/pending
- `get_shortlist()`: Filter shortlisted candidates
- `get_ranking_summary()`: Statistics and metrics
- `get_top_candidates()`: Get top N candidates

**Example:**
```python
from src.ranker import CandidateRanker

ranker = CandidateRanker(shortlist_threshold=70)
ranked = ranker.rank_candidates(scores_dict)
shortlist = ranker.get_shortlist(scores_dict)
summary = ranker.get_ranking_summary(scores_dict)
```

### 7. `report_generator.py` - Report Generation
Generates reports in multiple formats.

**Key Functions:**
- `generate_csv_report()`: Export to CSV
- `generate_excel_report()`: Export to Excel with sheets
- `generate_detailed_report()`: Comprehensive Excel report
- `export_to_json()`: JSON export
- `generate_ranking_report()`: Ranking-specific report

**Example:**
```python
from src.report_generator import ReportGenerator

generator = ReportGenerator()
csv_path = generator.generate_csv_report(results)
excel_path = generator.generate_excel_report(results)
```

### 8. `visualizer.py` - Data Visualization
Creates interactive visualizations.

**Key Functions:**
- `plot_score_distribution()`: Histogram of scores
- `plot_candidate_rankings()`: Bar chart of top candidates
- `plot_status_distribution()`: Pie chart of statuses
- `plot_skills_frequency()`: Bar chart of skills
- `plot_score_vs_skills()`: Scatter plot analysis

**Example:**
```python
from src.visualizer import Visualizer

visualizer = Visualizer()
visualizer.plot_score_distribution(scores)
visualizer.plot_candidate_rankings(ranked_list)
visualizer.plot_status_distribution(status_counts)
```

### 9. `config.py` - Configuration
Centralized configuration for the entire application.

**Key Configurations:**
- Directory paths
- ATS thresholds
- Scoring weights
- Skill database
- Logging settings

**Example:**
```python
from config import ATS_CONFIG, SCORING_WEIGHTS, SKILLS_DATABASE

print(ATS_CONFIG["shortlist_threshold"])  # 70
print(SCORING_WEIGHTS["skills_match"])    # 0.40
```

### 10. `utils.py` - Utilities
Helper functions and logging.

**Key Functions:**
- `Logger`: Logging wrapper
- `print_section_header()`: Formatted output
- `validate_file_path()`: File validation
- `sanitize_filename()`: Safe filename creation
- `measure_execution_time()`: Performance decorator

---

## 🤖 Machine Learning Details

### TF-IDF Vectorization

**What is TF-IDF?**
TF-IDF converts text documents into numerical vectors that represent the importance of terms in a document relative to a corpus.

**How it Works:**
1. **Term Frequency (TF)**: How often a term appears in a document
2. **Inverse Document Frequency (IDF)**: How rare a term is across all documents
3. **TF-IDF**: Product of TF and IDF, giving more weight to unique important terms

**Example:**
```
Resume: "Python developer with Django and REST API experience"
JD: "We need Python developers with REST API skills"

Common terms with high TF-IDF weight:
- "Python": High (appears in both, specific)
- "REST API": High (appears in both, specific)
- "developer": Medium (common in tech, appears in both)
- "experience": Low (common word)
```

### Cosine Similarity

**Why Cosine Similarity?**
- Measures angle between two vectors (0° = identical, 90° = different)
- Range: 0 to 1 (higher = more similar)
- Efficient for high-dimensional sparse vectors
- Ideal for text comparison

**Formula:**
```
similarity(A, B) = (A · B) / (||A|| × ||B||)

Where:
- A · B = dot product (sum of element-wise products)
- ||A|| = magnitude (square root of sum of squares)
- Result: 0 (completely different) to 1 (identical)
```

**Example Interpretation:**
- 0.90 - 1.00: Excellent match
- 0.70 - 0.89: Good match
- 0.50 - 0.69: Moderate match
- 0.30 - 0.49: Weak match
- 0.00 - 0.29: Poor match

---

## 📊 Examples

### Example 1: Single Resume Screening
```python
from main import ResumeScreeningPipeline

pipeline = ResumeScreeningPipeline()

# Screen single resume
results = pipeline.screen_single_resume(
    "data/resumes/resume_john_doe.txt",
    "data/job_descriptions/job_python_developer.txt"
)

print(f"Score: {results['results'][0]['score']}")
print(f"Status: {results['results'][0]['status']}")
```

### Example 2: Batch Screening
```python
from main import ResumeScreeningPipeline

pipeline = ResumeScreeningPipeline()

# Get all resumes
resumes = pipeline.extractor.extract_batch_resumes("data/resumes/")

# Load JD
with open("data/job_descriptions/job_python_developer.txt") as f:
    jd = f.read()

# Screen all
results = pipeline.screen_resumes(resumes, jd)

# Access results
print(f"Shortlisted: {results['summary']['shortlisted']}")
print(f"Rejected: {results['summary']['rejected']}")
```

### Example 3: Extracting Specific Data
```python
from src.skill_extractor import SkillExtractor
from src.cleaner import TextCleaner

skill_extractor = SkillExtractor()
cleaner = TextCleaner()

resume_text = "Python expert with 10 years of Django and AWS experience"

# Get skills
skills = skill_extractor.extract_skills_list(resume_text)
print(skills)  # ['Python', 'Django', 'AWS']

# Get keywords
keywords = cleaner.extract_keywords(resume_text, top_n=5)
print(keywords)  # Top 5 important terms

# Get detailed skill analysis
analysis = skill_extractor.get_detailed_skill_analysis(resume_text)
print(analysis)  # Detailed skill info with confidence
```

---

## 🧪 Testing

Run the test suite:
```bash
python tests/test_resume_screening.py
```

**Test Coverage:**
- ✓ Text cleaning and preprocessing
- ✓ Skill extraction
- ✓ Resume-JD matching
- ✓ ATS scoring
- ✓ Candidate ranking
- ✓ Edge cases (empty text, single items, etc.)

**Sample Output:**
```
==================================================
AUTOMATED RESUME SCREENING TOOL - TEST SUITE
==================================================

=== Testing TextCleaner ===
✓ clean_text works
✓ normalize_text works
✓ extract_keywords works: ['python', 'django', 'flask', 'rest', 'api']

=== Testing SkillExtractor ===
✓ extract_skills works: ['Python', 'Django', 'SQL', 'AWS']
✓ get_missing_skills works: ['Kubernetes']

...

==================================================
✓ ALL TESTS PASSED!
==================================================
```

---

## 📈 Reports & Visualization

### Generated Reports

#### 1. CSV Report
```csv
candidate_name,score,status,skills_found,required_matched,total_required_skills
resume_john_doe.txt,82.50,SHORTLISTED,8,6,10
resume_jane_smith.txt,91.20,SHORTLISTED,11,9,10
resume_alice_brown.txt,45.30,REJECTED,4,2,10
```

#### 2. Excel Report
- **Sheet 1: Results** - Detailed candidate results
- **Sheet 2: Summary** - Statistics and metrics
- Formatting with colors and borders

#### 3. Interactive Charts
- Score distribution histogram
- Candidate rankings bar chart
- Status distribution pie chart
- Skills frequency chart
- Score vs skills scatter plot

### Sample Visualizations
```
Score Distribution          Status Distribution
┌─────────────┐            ┌─────────────┐
│ ███ ██ ██ █ │ Frequency  │ 50% █████   │ Shortlisted
│ ██████████  │            │ 20% ██      │ Rejected
│ ███████     │            │ 30% ███     │ Pending
└─────────────┘            └─────────────┘
  30  50  70  90 Score
```

---

## 🔮 Future Improvements

### Phase 2 Features
- [ ] Machine learning models for experience/education detection
- [ ] Optical Character Recognition (OCR) for scanned resumes
- [ ] Natural Language Understanding (NLU) for context understanding
- [ ] Deep learning for semantic matching (BERT, GPT embeddings)
- [ ] Email notification system for shortlisted candidates
- [ ] SQLite database for resume storage
- [ ] REST API with FastAPI
- [ ] Docker containerization
- [ ] Advanced analytics and reporting
- [ ] Integration with LinkedIn API
- [ ] Multi-language support

### Advanced Features
- [ ] Recruiter dashboard with user management
- [ ] Resume parsing with machine learning
- [ ] Automated interview scheduling
- [ ] Candidate communication system
- [ ] Integration with HRIS systems
- [ ] Performance analytics and insights

---

## 🎓 Learning Outcomes

This project demonstrates:

### Python Skills
- ✓ Object-oriented programming (OOP)
- ✓ Module organization and packaging
- ✓ File I/O operations (PDF, DOCX, TXT)
- ✓ Exception handling and logging
- ✓ Decorators and context managers
- ✓ Type hints and documentation

### Data Science & ML
- ✓ TF-IDF vectorization implementation
- ✓ Cosine similarity calculations
- ✓ Feature extraction techniques
- ✓ Algorithm optimization
- ✓ Data preprocessing pipelines

### NLP Concepts
- ✓ Text tokenization and normalization
- ✓ Stopword removal
- ✓ Keyword extraction
- ✓ Text similarity matching
- ✓ Named entity recognition patterns

### Software Engineering
- ✓ Modular architecture design
- ✓ Configuration management
- ✓ Logging and monitoring
- ✓ Unit testing
- ✓ Report generation
- ✓ Data visualization

### Business Applications
- ✓ Understanding ATS systems
- ✓ HR automation
- ✓ Recruitment pipeline optimization
- ✓ Data-driven decision making

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Libraries**: pandas, scikit-learn, NLTK, Streamlit
- **Inspiration**: Modern ATS systems used by Fortune 500 companies
- **Community**: Open-source contributors and Python community

---

## 📧 Contact & Support

For questions, issues, or suggestions:
- 📧 Email: kamujusaisuryavenkat@gmail.com

---

## ⭐ Show Your Support

If this project helped you, please give it a ⭐ on GitHub!

```
Made with ❤️ for the Python and HR-Tech Community
```

---

**Last Updated**: May 2026
**Version**: 1.0.0
**Status**: Production Ready
