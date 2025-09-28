"""Validation utilities for paperscraper MCP server"""

from typing import List, Union
from .error_handlers import ValidationError

def validate_doi(doi: str) -> bool:
    """Validate DOI format"""
    if not isinstance(doi, str):
        raise ValidationError("DOI must be a string")
    if not doi.strip():
        raise ValidationError("DOI cannot be empty")
    return True

def validate_pmid(pmid: Union[str, int]) -> bool:
    """Validate PMID format"""
    if isinstance(pmid, str):
        if not pmid.strip():
            raise ValidationError("PMID cannot be empty")
        if not pmid.isdigit():
            raise ValidationError("PMID must be numeric")
    elif isinstance(pmid, int):
        if pmid <= 0:
            raise ValidationError("PMID must be positive")
    else:
        raise ValidationError("PMID must be a string or integer")
    return True

def validate_keywords(keywords: List[str]) -> bool:
    """Validate keywords list"""
    if not isinstance(keywords, list):
        raise ValidationError("Keywords must be a list")
    if not keywords:
        raise ValidationError("Keywords list cannot be empty")
    for keyword in keywords:
        if not isinstance(keyword, str):
            raise ValidationError("Each keyword must be a string")
        if not keyword.strip():
            raise ValidationError("Keywords cannot be empty strings")
    return True

def validate_date_format(date_str: str) -> bool:
    """Validate date format (YYYY/MM/DD)"""
    if not isinstance(date_str, str):
        raise ValidationError("Date must be a string")
    if not date_str.strip():
        raise ValidationError("Date cannot be empty")
    # Simple validation for YYYY/MM/DD format
    parts = date_str.split("/")
    if len(parts) != 3:
        raise ValidationError("Date must be in YYYY/MM/DD format")
    try:
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
        if not (1000 <= year <= 9999):
            raise ValidationError("Year must be between 1000 and 9999")
        if not (1 <= month <= 12):
            raise ValidationError("Month must be between 1 and 12")
        if not (1 <= day <= 31):
            raise ValidationError("Day must be between 1 and 31")
    except ValueError:
        raise ValidationError("Date components must be numeric")
    return True