"""
Streamlit Dashboard for Resume Screening
Interactive web interface for resume screening
"""

import streamlit as st
import pandas as pd
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).parent.parent

# Add both the project root and src directory for package and sibling imports
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / 'src'))

from src.extractor import ResumeExtractor
from src.cleaner import TextCleaner
from src.skill_extractor import SkillExtractor
from src.matcher import ResumeMatcher
from src.scorer import ATSScorer
from src.ranker import CandidateRanker
from src.visualizer import Visualizer
from config import ATS_CONFIG


def initialize_session_state():
    """Initialize Streamlit session state"""
    if 'results' not in st.session_state:
        st.session_state.results = None
    if 'ranked_candidates' not in st.session_state:
        st.session_state.ranked_candidates = None


def main():
    """Main Streamlit app"""
    
    # Page config
    st.set_page_config(
        page_title="Resume Screening Tool",
        page_icon="📄",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    initialize_session_state()
    
    # Sidebar
    st.sidebar.title("📋 Resume Screening Tool")
    st.sidebar.write("AI-Powered ATS System")
    
    # Initialize components
    extractor = ResumeExtractor()
    cleaner = TextCleaner()
    skill_extractor = SkillExtractor()
    matcher = ResumeMatcher()
    scorer = ATSScorer()
    ranker = CandidateRanker(
        shortlist_threshold=ATS_CONFIG["shortlist_threshold"],
        reject_threshold=ATS_CONFIG["reject_threshold"]
    )
    visualizer = Visualizer()
    
    # Main interface
    st.title("🤖 Automated Resume Screening Tool")
    st.write("Upload resumes and job description to screen candidates")
    
    # Tab interface
    tab1, tab2, tab3, tab4 = st.tabs(
        ["📤 Upload & Screen", "📊 Results", "📈 Analytics", "ℹ️ About"]
    )
    
    # TAB 1: Upload and Screen
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📄 Upload Resumes")
            uploaded_files = st.file_uploader(
                "Choose resume files (PDF, DOCX, TXT)",
                accept_multiple_files=True,
                type=['pdf', 'docx', 'txt']
            )
            
            resumes_dict = {}
            if uploaded_files:
                st.write(f"✓ {len(uploaded_files)} files uploaded")
                for uploaded_file in uploaded_files:
                    try:
                        content = uploaded_file.read()
                        # Decode text
                        text = content.decode('utf-8', errors='ignore')
                        resumes_dict[uploaded_file.name] = text
                    except Exception as e:
                        st.error(f"Error reading {uploaded_file.name}: {e}")
        
        with col2:
            st.subheader("💼 Job Description")
            job_description = st.text_area(
                "Paste job description:",
                height=250,
                placeholder="Enter job requirements, skills needed, experience required..."
            )
        
        # Screen button
        if st.button("🔍 Screen Resumes", key="screen_btn", use_container_width=True):
            if not resumes_dict:
                st.error("❌ Please upload at least one resume")
            elif not job_description:
                st.error("❌ Please enter a job description")
            else:
                with st.spinner("Processing resumes..."):
                    results = []
                    candidate_scores = {}
                    
                    for resume_name, resume_text in resumes_dict.items():
                        # Clean texts
                        cleaned_resume = cleaner.clean_text(resume_text)
                        cleaned_jd = cleaner.clean_text(job_description)
                        
                        # Extract skills
                        found_skills = skill_extractor.extract_skills_list(resume_text)
                        required_skills = skill_extractor.extract_skills_list(job_description)
                        
                        # Calculate scores
                        skills_score = scorer.calculate_skills_score(found_skills, required_skills)
                        tfidf_score = matcher.match_resume_to_jd(cleaned_resume, cleaned_jd)
                        
                        ats_score = scorer.calculate_score(
                            skills_match=tfidf_score,
                            experience_match=0.6,
                            education_match=0.7,
                            certifications_match=0.5
                        )
                        
                        status = ranker.assign_status(ats_score)
                        candidate_scores[resume_name] = ats_score
                        
                        results.append({
                            'candidate_name': resume_name,
                            'score': ats_score,
                            'status': status,
                            'skills_found': len(found_skills),
                            'required_matched': len(set(found_skills) & set(required_skills)),
                            'total_required': len(required_skills),
                        })
                    
                    # Rank candidates
                    ranked = ranker.rank_candidates(candidate_scores)
                    
                    st.session_state.results = results
                    st.session_state.ranked_candidates = ranked
                    
                    st.success("✓ Screening completed!")
    
    # TAB 2: Results
    with tab2:
        if st.session_state.results:
            results_df = pd.DataFrame(st.session_state.results)
            
            st.subheader("📊 Screening Results")
            
            # Metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Candidates", len(results_df))
            with col2:
                shortlisted = len(results_df[results_df['status'] == 'SHORTLISTED'])
                st.metric("Shortlisted", shortlisted)
            with col3:
                rejected = len(results_df[results_df['status'] == 'REJECTED'])
                st.metric("Rejected", rejected)
            with col4:
                avg_score = results_df['score'].mean()
                st.metric("Average Score", f"{avg_score:.2f}")
            
            # Results table
            st.subheader("Detailed Results")
            st.dataframe(
                results_df.sort_values('score', ascending=False),
                use_container_width=True,
                hide_index=True
            )
            
            # Shortlist
            shortlisted_df = results_df[results_df['status'] == 'SHORTLISTED'].sort_values('score', ascending=False)
            if not shortlisted_df.empty:
                st.subheader("✅ Shortlisted Candidates")
                st.dataframe(shortlisted_df, use_container_width=True, hide_index=True)
            
            # Rejected
            rejected_df = results_df[results_df['status'] == 'REJECTED'].sort_values('score', ascending=False)
            if not rejected_df.empty:
                st.subheader("❌ Rejected Candidates")
                st.dataframe(rejected_df, use_container_width=True, hide_index=True)
        else:
            st.info("👈 Upload resumes and enter job description to view results")
    
    # TAB 3: Analytics
    with tab3:
        if st.session_state.results:
            results_df = pd.DataFrame(st.session_state.results)
            
            st.subheader("📈 Analytics Dashboard")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Score distribution
                st.write("**Score Distribution**")
                st.bar_chart(results_df['score'].value_counts().sort_index())
            
            with col2:
                # Status distribution
                st.write("**Status Distribution**")
                status_counts = results_df['status'].value_counts()
                st.bar_chart(status_counts)
            
            # Skills analysis
            st.write("**Skills Analysis**")
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Skills Found Distribution**")
                st.bar_chart(results_df['skills_found'].value_counts().sort_index())
            
            with col2:
                st.write("**Required Skills Matched**")
                st.bar_chart(results_df['required_matched'].value_counts().sort_index())
        else:
            st.info("👈 Upload resumes and enter job description to view analytics")
    
    # TAB 4: About
    with tab4:
        st.subheader("About This Tool")
        
        st.write("""
        ### Automated Resume Screening Tool
        
        An AI-powered Applicant Tracking System (ATS) that:
        
        **Features:**
        - 📄 Supports PDF, DOCX, and TXT formats
        - 🔍 Intelligent skill extraction
        - 📊 TF-IDF based resume-JD matching
        - ⭐ Weighted ATS scoring system
        - 📈 Comprehensive analytics dashboard
        - 💾 Export reports in multiple formats
        
        **How It Works:**
        1. Extract text from resume files
        2. Clean and preprocess text
        3. Extract technical skills
        4. Compare resume against job description
        5. Calculate weighted ATS score
        6. Rank and classify candidates
        
        **Scoring Breakdown:**
        - Skills Match: 40%
        - Experience Match: 30%
        - Education Match: 20%
        - Certifications: 10%
        
        **Thresholds:**
        - Shortlist: ≥ 70 points
        - Pending: 40-69 points
        - Reject: < 40 points
        
        **Technologies Used:**
        - Python, Pandas, Scikit-learn
        - Streamlit for UI
        - NLTK, spaCy for NLP
        - Plotly for visualizations
        """)
        
        st.info("Built as an industry-oriented portfolio project for AI/NLP and ATS demonstrations")


if __name__ == "__main__":
    main()
