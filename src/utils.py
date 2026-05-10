"""
Utility functions for the Resume Screening Tool
"""

import logging
import logging.config
import os
from pathlib import Path
from datetime import datetime
from config import LOGGING_CONFIG, LOGS_DIR

# Configure logging
logging.config.dictConfig(LOGGING_CONFIG)
logger = logging.getLogger(__name__)


class Logger:
    """Wrapper for logging operations"""
    
    @staticmethod
    def get_logger(name):
        """Get a logger instance"""
        return logging.getLogger(name)
    
    @staticmethod
    def info(message, module="MAIN"):
        """Log info message"""
        logger = logging.getLogger(module)
        logger.info(message)
    
    @staticmethod
    def error(message, module="MAIN"):
        """Log error message"""
        logger = logging.getLogger(module)
        logger.error(message)
    
    @staticmethod
    def warning(message, module="MAIN"):
        """Log warning message"""
        logger = logging.getLogger(module)
        logger.warning(message)
    
    @staticmethod
    def debug(message, module="MAIN"):
        """Log debug message"""
        logger = logging.getLogger(module)
        logger.debug(message)


def create_timestamp():
    """Create timestamp for file naming"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def validate_file_path(file_path):
    """Validate if file path exists and is a file"""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")
    return path


def get_file_extension(file_path):
    """Get file extension"""
    return Path(file_path).suffix.lower()


def sanitize_filename(filename):
    """Sanitize filename to remove special characters"""
    import re
    filename = str(filename)
    # Remove special characters except dots and hyphens
    filename = re.sub(r'[^a-zA-Z0-9._-]', '_', filename)
    return filename


def format_score(score, decimal_places=2):
    """Format score to specified decimal places"""
    return round(score, decimal_places)


def normalize_text(text):
    """Normalize text to lowercase and strip whitespace"""
    if text is None:
        return ""
    return text.lower().strip()


def safe_divide(numerator, denominator, default=0):
    """Safely divide two numbers"""
    try:
        if denominator == 0:
            return default
        return numerator / denominator
    except (TypeError, ZeroDivisionError):
        return default


def print_section_header(title):
    """Print formatted section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def print_subsection_header(title):
    """Print formatted subsection header"""
    print(f"\n--- {title} ---")


def print_table(headers, rows):
    """Print formatted table"""
    from tabulate import tabulate
    try:
        print(tabulate(rows, headers=headers, tablefmt="grid"))
    except ImportError:
        # Fallback if tabulate is not installed
        print(f"\n{' | '.join(headers)}")
        print("-" * 70)
        for row in rows:
            print(f"{' | '.join(map(str, row))}")


def dict_to_table_rows(data_dict):
    """Convert dictionary to table rows"""
    return [[key, value] for key, value in data_dict.items()]


def save_json(data, file_path):
    """Save data to JSON file"""
    import json
    try:
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)
        Logger.info(f"Data saved to {file_path}", "UTILS")
    except Exception as e:
        Logger.error(f"Error saving JSON: {e}", "UTILS")
        raise


def load_json(file_path):
    """Load data from JSON file"""
    import json
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        Logger.info(f"Data loaded from {file_path}", "UTILS")
        return data
    except Exception as e:
        Logger.error(f"Error loading JSON: {e}", "UTILS")
        raise


def get_files_in_directory(directory, extension=None):
    """Get all files in directory with optional extension filter"""
    path = Path(directory)
    if extension:
        files = list(path.glob(f"*{extension}"))
    else:
        files = [f for f in path.iterdir() if f.is_file()]
    return sorted(files)


def measure_execution_time(func):
    """Decorator to measure function execution time"""
    import time
    from functools import wraps
    
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        Logger.info(f"{func.__name__} executed in {execution_time:.4f} seconds")
        return result
    return wrapper
