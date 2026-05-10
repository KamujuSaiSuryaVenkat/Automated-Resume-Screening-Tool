"""
Resume text extraction module
Extracts text from PDF, DOCX, and TXT files
"""

import logging
from pathlib import Path
import pdfplumber
from docx import Document
from utils import Logger, validate_file_path, get_file_extension, sanitize_filename

logger = Logger.get_logger(__name__)


class ResumeExtractor:
    """Extract text from resume files in various formats"""
    
    def __init__(self):
        """Initialize the extractor"""
        self.supported_formats = {'.pdf', '.docx', '.txt'}
        Logger.info("ResumeExtractor initialized", "EXTRACTOR")
    
    def extract_pdf_text(self, pdf_path):
        """
        Extract text from PDF file
        
        Args:
            pdf_path (str): Path to PDF file
            
        Returns:
            str: Extracted text from PDF
        """
        try:
            pdf_path = validate_file_path(pdf_path)
            logger.debug(f"Extracting text from PDF: {pdf_path}")
            
            text = ""
            with pdfplumber.open(pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            
            if not text.strip():
                Logger.warning(f"No text extracted from PDF: {pdf_path}", "EXTRACTOR")
            
            logger.debug(f"Extracted {len(text)} characters from PDF")
            return text.strip()
        
        except Exception as e:
            Logger.error(f"Error extracting PDF text from {pdf_path}: {e}", "EXTRACTOR")
            raise
    
    def extract_docx_text(self, docx_path):
        """
        Extract text from DOCX file
        
        Args:
            docx_path (str): Path to DOCX file
            
        Returns:
            str: Extracted text from DOCX
        """
        try:
            docx_path = validate_file_path(docx_path)
            logger.debug(f"Extracting text from DOCX: {docx_path}")
            
            doc = Document(docx_path)
            text = ""
            
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text += paragraph.text + "\n"
            
            # Also extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            text += cell.text + " "
                    text += "\n"
            
            if not text.strip():
                Logger.warning(f"No text extracted from DOCX: {docx_path}", "EXTRACTOR")
            
            logger.debug(f"Extracted {len(text)} characters from DOCX")
            return text.strip()
        
        except Exception as e:
            Logger.error(f"Error extracting DOCX text from {docx_path}: {e}", "EXTRACTOR")
            raise
    
    def extract_txt_text(self, txt_path):
        """
        Extract text from TXT file
        
        Args:
            txt_path (str): Path to TXT file
            
        Returns:
            str: Extracted text from TXT
        """
        try:
            txt_path = validate_file_path(txt_path)
            logger.debug(f"Extracting text from TXT: {txt_path}")
            
            with open(txt_path, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read()
            
            if not text.strip():
                Logger.warning(f"No text extracted from TXT: {txt_path}", "EXTRACTOR")
            
            logger.debug(f"Extracted {len(text)} characters from TXT")
            return text.strip()
        
        except Exception as e:
            Logger.error(f"Error extracting TXT text from {txt_path}: {e}", "EXTRACTOR")
            raise
    
    def extract_resume_text(self, resume_path):
        """
        Extract text from resume file (auto-detect format)
        
        Args:
            resume_path (str): Path to resume file
            
        Returns:
            str: Extracted text from resume
        """
        try:
            resume_path = validate_file_path(resume_path)
            file_ext = get_file_extension(resume_path)
            
            logger.info(f"Extracting text from {resume_path} ({file_ext})")
            
            if file_ext == '.pdf':
                return self.extract_pdf_text(resume_path)
            elif file_ext == '.docx':
                return self.extract_docx_text(resume_path)
            elif file_ext == '.txt':
                return self.extract_txt_text(resume_path)
            else:
                raise ValueError(f"Unsupported file format: {file_ext}")
        
        except Exception as e:
            Logger.error(f"Error extracting resume text: {e}", "EXTRACTOR")
            raise
    
    def extract_batch_resumes(self, resume_directory):
        """
        Extract text from multiple resume files in a directory
        
        Args:
            resume_directory (str): Path to directory containing resumes
            
        Returns:
            dict: Dictionary with resume names as keys and extracted text as values
        """
        try:
            resume_dir = Path(resume_directory)
            if not resume_dir.is_dir():
                raise ValueError(f"Directory not found: {resume_directory}")
            
            logger.info(f"Extracting text from resumes in {resume_directory}")
            
            extracted_data = {}
            for resume_path in resume_dir.iterdir():
                if resume_path.suffix.lower() in self.supported_formats:
                    try:
                        text = self.extract_resume_text(str(resume_path))
                        extracted_data[resume_path.name] = text
                        logger.info(f"Successfully extracted: {resume_path.name}")
                    except Exception as e:
                        Logger.error(f"Failed to extract {resume_path.name}: {e}", "EXTRACTOR")
                        continue
            
            logger.info(f"Extracted text from {len(extracted_data)} resumes")
            return extracted_data
        
        except Exception as e:
            Logger.error(f"Error in batch extraction: {e}", "EXTRACTOR")
            raise


if __name__ == "__main__":
    # Example usage
    extractor = ResumeExtractor()
    
    # Example: Extract from a single file
    # text = extractor.extract_resume_text("path/to/resume.pdf")
    # print(text)
