#!/usr/bin/env python3
"""
Test script for the Transcript Quote Puller app
This script tests the core functionality without running the full Streamlit app
"""

import sys
import os
from typing import List, Tuple

# Add the current directory to the path so we can import our functions
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import functions from the main app
from transcript_quote_app import (
    extract_respondent_info,
    get_synonyms,
    find_exact_matches,
    find_synonym_matches,
    polish_quote
)

def test_respondent_extraction():
    """Test respondent information extraction"""
    print("Testing respondent extraction...")
    
    test_cases = [
        ("John Smith: Hello, how are you?", "John Smith"),
        ("INTERVIEWER: What do you think?", "INTERVIEWER"),
        ("Q: How was your experience? A: It was great!", "Unknown"),
        ("Dr. Johnson: The results were positive.", "Dr. Johnson"),
        ("No speaker pattern here.", "Unknown")
    ]
    
    for text, expected in test_cases:
        result = extract_respondent_info(text)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{text[:30]}...' -> {result} (expected: {expected})")

def test_synonym_generation():
    """Test synonym generation"""
    print("\nTesting synonym generation...")
    
    test_words = ["happy", "big", "fast"]
    
    for word in test_words:
        synonyms = get_synonyms(word)
        print(f"  '{word}' synonyms: {synonyms[:5]}...")  # Show first 5

def test_exact_matching():
    """Test exact match finding"""
    print("\nTesting exact matching...")
    
    sample_text = """
    The customer was very satisfied with the service.
    The animal treatment center provided excellent care.
    The product quality exceeded expectations.
    The vet clinic was very professional.
    """
    
    search_terms = ["animal treatment center", "customer satisfaction", "product quality"]
    
    matches = find_exact_matches(sample_text, search_terms)
    
    print(f"  Found {len(matches)} exact matches:")
    for quote, position, term in matches:
        print(f"    '{term}' -> '{quote.strip()}'")

def test_synonym_matching():
    """Test synonym-based matching"""
    print("\nTesting synonym matching...")
    
    sample_text = """
    The customer was very happy with the service.
    The veterinary clinic provided excellent care.
    The product exceeded expectations.
    """
    
    search_terms = ["animal treatment center", "customer satisfaction"]
    
    matches = find_synonym_matches(sample_text, search_terms)
    
    print(f"  Found {len(matches)} synonym matches:")
    for quote, position, term in matches:
        print(f"    '{term}' -> '{quote.strip()}'")

def test_quote_polishing():
    """Test quote polishing"""
    print("\nTesting quote polishing...")
    
    test_quotes = [
        "um, you know, the customer was very satisfied with the service.",
        "i mean, the product quality was really good.",
        "The animal treatment center provided excellent care."
    ]
    
    for quote in test_quotes:
        polished = polish_quote(quote, "customer satisfaction")
        print(f"  Original: '{quote}'")
        print(f"  Polished: '{polished}'")
        print()

def main():
    """Run all tests"""
    print("🧪 Testing Transcript Quote Puller App")
    print("=" * 50)
    
    try:
        test_respondent_extraction()
        test_synonym_generation()
        test_exact_matching()
        test_synonym_matching()
        test_quote_polishing()
        
        print("\n✅ All tests completed successfully!")
        print("\nTo run the full app:")
        print("  streamlit run transcript_quote_app.py")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        print("Make sure all dependencies are installed:")
        print("  pip install -r requirements.txt")
        print("  python -m spacy download en_core_web_sm")

if __name__ == "__main__":
    main()
