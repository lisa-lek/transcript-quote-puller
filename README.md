# Transcript Quote Puller

A Streamlit web application for extracting verbatim quotes from transcript documents (PDF and DOCX formats) with intelligent search capabilities and quote polishing features.

## Features

- **Document Upload**: Support for PDF and DOCX transcript files
- **Intelligent Search**: Exact match prioritization with synonym fallback
- **Respondent Detection**: Automatic identification of speakers/respondents
- **Quote Extraction**: Verbatim quote extraction with source tracking
- **Quote Polishing**: AI-assisted quote refinement for clarity
- **Beautiful UI**: Modern, responsive interface with clear workflow

## User Flow

1. **Upload Documents**: Upload transcript files in PDF or DOCX format
2. **Define Topics**: Enter search topics (one per line) to find relevant quotes
3. **Review Quotes**: View 3-6 exact quotes with document links and respondent info
4. **Polish Quotes**: Generate refined versions focused on key takeaways
5. **Reference**: Compare polished quotes with original verbatim text

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install spaCy English model**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

4. **Run the application**:
   ```bash
   streamlit run transcript_quote_app.py
   ```

## Usage

### Step 1: Upload Documents
- Use the sidebar to upload your transcript files
- Supported formats: PDF (.pdf) and DOCX (.docx)
- Multiple files can be uploaded simultaneously

### Step 2: Define Search Topics
- Enter topics you want to find quotes for
- One topic per line
- Examples:
  ```
  animal treatment center
  customer satisfaction
  product quality
  ```

### Step 3: Search and Review
- Click "Search for Quotes" to find relevant quotes
- The app will return 3-6 exact quotes
- Each quote includes:
  - Verbatim text
  - Source document link
  - Respondent/speaker information
  - Matched search term

### Step 4: Polish Quotes
- Click "Generate Polished Versions"
- Enter key takeaways for each quote
- Review polished versions alongside originals

## Search Algorithm

### Exact Match Priority
The app first searches for exact matches of your search terms in the transcripts.

### Synonym Fallback
If no exact matches are found, the app expands the search using WordNet synonyms:
- "animal treatment center" → "vet", "veterinary clinic", etc.
- "customer satisfaction" → "client happiness", "user experience", etc.

### Respondent Detection
The app automatically identifies speakers using common patterns:
- "John Smith:"
- "INTERVIEWER:"
- "Q: ... A:" format
- "Interviewer: ... Respondent:"

## Technical Details

### Dependencies
- **Streamlit**: Web application framework
- **PyPDF2**: PDF text extraction
- **python-docx**: DOCX text extraction
- **NLTK**: Natural language processing and synonyms
- **spaCy**: Advanced text processing and analysis
- **pandas**: Data manipulation
- **numpy**: Numerical operations

### File Structure
```
transcript_quote_app.py    # Main application
requirements.txt          # Python dependencies
README_transcript_app.md  # This file
```

## Customization

### Adding New Document Formats
To support additional file formats, add new extraction functions following the pattern:
```python
def extract_text_from_format(file) -> str:
    # Implementation here
    return text
```

### Enhancing Search
Modify the `find_exact_matches()` and `find_synonym_matches()` functions to implement custom search logic.

### Improving Quote Polishing
Enhance the `polish_quote()` function with more sophisticated text processing:
- Grammar correction
- Sentence structure improvement
- Context-aware refinements

## Troubleshooting

### Common Issues

1. **spaCy model not found**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

2. **NLTK data missing**:
   The app will automatically download required NLTK data on first run.

3. **PDF extraction issues**:
   - Ensure PDFs are not password-protected
   - Check that PDFs contain extractable text (not just images)

4. **DOCX extraction issues**:
   - Verify files are valid DOCX format
   - Check file permissions

### Performance Tips

- For large documents, consider splitting into smaller files
- Limit search topics to 5-10 terms for optimal performance
- Use specific, targeted search terms for better results

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## License

This project is open source and available under the MIT License.
