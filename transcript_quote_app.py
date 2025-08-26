import streamlit as st
import pandas as pd
import PyPDF2
import docx
import re
from typing import List, Dict, Tuple
import io
import base64
from difflib import SequenceMatcher
import nltk
from nltk.corpus import wordnet
from nltk.tokenize import sent_tokenize, word_tokenize
import spacy

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

# Load spaCy model for better text processing
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    st.error("Please install spaCy English model: python -m spacy download en_core_web_sm")
    st.stop()

# Page configuration
st.set_page_config(
    page_title="Transcript Quote Puller",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 1rem;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    
    .quote-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 0.75rem;
        border-left: 4px solid #007bff;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .polished-quote {
        background: linear-gradient(135deg, #28a745 0%, #20c997 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 0.75rem;
        margin-bottom: 1rem;
    }
    
    .exact-quote {
        background: #e9ecef;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-top: 0.5rem;
        font-style: italic;
    }
    
    .document-link {
        color: #007bff;
        text-decoration: none;
        font-weight: bold;
    }
    
    .respondent-info {
        background: #fff3cd;
        padding: 0.5rem;
        border-radius: 0.25rem;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'uploaded_documents' not in st.session_state:
    st.session_state.uploaded_documents = {}
if 'extracted_quotes' not in st.session_state:
    st.session_state.extracted_quotes = []
if 'polished_quotes' not in st.session_state:
    st.session_state.polished_quotes = []

def extract_text_from_pdf(pdf_file) -> str:
    """Extract text from PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return ""

def extract_text_from_docx(docx_file) -> str:
    """Extract text from DOCX file"""
    try:
        doc = docx.Document(docx_file)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading DOCX: {e}")
        return ""

def extract_respondent_info(text: str) -> str:
    """Extract respondent information from text"""
    # Look for common patterns indicating speaker names
    patterns = [
        r'([A-Z][a-z]+ [A-Z][a-z]+):',  # "John Smith:"
        r'([A-Z][A-Z]+):',  # "INTERVIEWER:"
        r'([A-Z][a-z]+):',  # "John:"
        r'Q:.*?A:',  # Q&A format
        r'Interviewer:.*?Respondent:'
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, text[:1000])  # Check first 1000 chars
        if matches:
            return matches[0] if isinstance(matches[0], str) else "Unknown"
    
    return "Unknown"

def get_synonyms(word: str) -> List[str]:
    """Get synonyms for a word using WordNet"""
    synonyms = []
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            if lemma.name() != word:
                synonyms.append(lemma.name())
    return list(set(synonyms))

def find_exact_matches(text: str, search_terms: List[str]) -> List[Tuple[str, int, str]]:
    """Find exact matches for search terms in text"""
    matches = []
    sentences = sent_tokenize(text)
    
    for i, sentence in enumerate(sentences):
        sentence_lower = sentence.lower()
        for term in search_terms:
            if term.lower() in sentence_lower:
                matches.append((sentence.strip(), i, term))
    
    return matches

def find_synonym_matches(text: str, search_terms: List[str]) -> List[Tuple[str, int, str]]:
    """Find matches using synonyms when exact matches aren't found"""
    matches = []
    sentences = sent_tokenize(text)
    
    # Expand search terms with synonyms
    expanded_terms = []
    for term in search_terms:
        expanded_terms.append(term)
        words = word_tokenize(term.lower())
        for word in words:
            synonyms = get_synonyms(word)
            for synonym in synonyms[:3]:  # Limit to 3 synonyms per word
                expanded_terms.append(term.replace(word, synonym))
    
    for i, sentence in enumerate(sentences):
        sentence_lower = sentence.lower()
        for term in expanded_terms:
            if term.lower() in sentence_lower:
                matches.append((sentence.strip(), i, term))
    
    return matches

def polish_quote(quote: str, key_takeaway: str) -> str:
    """Polish a quote for clarity around a specific key takeaway"""
    # Use spaCy for better text processing
    doc = nlp(quote)
    
    # Simple polishing logic - can be enhanced
    polished = quote.strip()
    
    # Remove unnecessary filler words at the beginning
    filler_words = ['um', 'uh', 'like', 'you know', 'i mean']
    for filler in filler_words:
        if polished.lower().startswith(filler + ' '):
            polished = polished[len(filler):].strip()
    
    # Ensure proper capitalization
    if polished and not polished[0].isupper():
        polished = polished[0].upper() + polished[1:]
    
    # Add emphasis around key takeaway if present
    if key_takeaway.lower() in polished.lower():
        # Simple emphasis - can be enhanced
        pass
    
    return polished

def main():
    st.markdown('<div class="main-header"><h1>📝 Transcript Quote Puller</h1><p>Extract verbatim quotes from your transcripts</p></div>', unsafe_allow_html=True)
    
    # Sidebar for document upload
    with st.sidebar:
        st.header("📁 Upload Documents")
        
        uploaded_files = st.file_uploader(
            "Upload transcript files (PDF or DOCX)",
            type=['pdf', 'docx'],
            accept_multiple_files=True
        )
        
        if uploaded_files:
            st.success(f"Uploaded {len(uploaded_files)} document(s)")
            
            # Process uploaded files
            for uploaded_file in uploaded_files:
                if uploaded_file.name not in st.session_state.uploaded_documents:
                    if uploaded_file.type == "application/pdf":
                        text = extract_text_from_pdf(uploaded_file)
                    else:
                        text = extract_text_from_docx(uploaded_file)
                    
                    if text:
                        respondent = extract_respondent_info(text)
                        st.session_state.uploaded_documents[uploaded_file.name] = {
                            'text': text,
                            'respondent': respondent
                        }
    
    # Main content area
    if not st.session_state.uploaded_documents:
        st.info("Please upload transcript documents to get started.")
        return
    
    # Step 1: Ask for topics to pull quotes for
    st.header("🔍 Step 1: Define Your Search Topics")
    
    search_topics = st.text_area(
        "Enter the topics you want to pull quotes for (one per line):",
        placeholder="Example:\nanimal treatment center\ncustomer satisfaction\nproduct quality",
        height=150
    )
    
    if st.button("🔍 Search for Quotes", type="primary"):
        if search_topics:
            topics = [topic.strip() for topic in search_topics.split('\n') if topic.strip()]
            
            # Clear previous results
            st.session_state.extracted_quotes = []
            
            # Search for quotes
            for doc_name, doc_data in st.session_state.uploaded_documents.items():
                text = doc_data['text']
                respondent = doc_data['respondent']
                
                # First try exact matches
                exact_matches = find_exact_matches(text, topics)
                
                if exact_matches:
                    for quote, position, matched_term in exact_matches[:3]:  # Limit to 3 per document
                        st.session_state.extracted_quotes.append({
                            'quote': quote,
                            'document': doc_name,
                            'respondent': respondent,
                            'matched_term': matched_term,
                            'position': position
                        })
                else:
                    # Try synonym matches
                    synonym_matches = find_synonym_matches(text, topics)
                    for quote, position, matched_term in synonym_matches[:2]:  # Limit to 2 per document
                        st.session_state.extracted_quotes.append({
                            'quote': quote,
                            'document': doc_name,
                            'respondent': respondent,
                            'matched_term': matched_term,
                            'position': position,
                            'is_synonym': True
                        })
    
    # Step 2: Display quotes
    if st.session_state.extracted_quotes:
        st.header("📋 Step 2: Found Quotes")
        
        # Limit to 3-6 quotes as requested
        display_quotes = st.session_state.extracted_quotes[:6]
        
        for i, quote_data in enumerate(display_quotes):
            with st.container():
                st.markdown(f"""
                <div class="quote-card">
                    <div class="respondent-info">
                        <strong>Respondent:</strong> {quote_data['respondent']} | 
                        <strong>Document:</strong> <a href="#" class="document-link">{quote_data['document']}</a> |
                        <strong>Matched:</strong> "{quote_data['matched_term']}"
                        {' (synonym)' if quote_data.get('is_synonym') else ''}
                    </div>
                    <p><strong>Quote:</strong> "{quote_data['quote']}"</p>
                </div>
                """, unsafe_allow_html=True)
        
        # Step 3: Ask if user wants polished versions
        st.header("✨ Step 3: Polish Quotes")
        
        if st.button("🎨 Generate Polished Versions", type="secondary"):
            st.session_state.polished_quotes = []
            
            for quote_data in display_quotes:
                key_takeaway = st.text_input(
                    f"Key takeaway for quote {i+1}:",
                    value=quote_data['matched_term'],
                    key=f"takeaway_{i}"
                )
                
                polished = polish_quote(quote_data['quote'], key_takeaway)
                st.session_state.polished_quotes.append({
                    'original': quote_data,
                    'polished': polished,
                    'key_takeaway': key_takeaway
                })
        
        # Step 4: Display polished quotes
        if st.session_state.polished_quotes:
            st.header("✨ Step 4: Polished Quotes")
            
            for polished_data in st.session_state.polished_quotes:
                with st.container():
                    st.markdown(f"""
                    <div class="polished-quote">
                        <h4>Polished Quote:</h4>
                        <p>"{polished_data['polished']}"</p>
                        <div class="exact-quote">
                            <strong>Original Quote:</strong> "{polished_data['original']['quote']}"
                        </div>
                        <div class="respondent-info">
                            <strong>Respondent:</strong> {polished_data['original']['respondent']} | 
                            <strong>Document:</strong> <a href="#" class="document-link">{polished_data['original']['document']}</a>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
