# Cancer Report Analyzer

A production-ready Streamlit application for automated analysis of PanTum® Detect cancer screening reports.

## Features

- **Automated PDF Processing**: Extracts text from PanTum® Detect reports using multiple fallback methods
- **Rule-Based Classification**: Classifies results as POSITIVE/NEGATIVE based on PanTum score ≥ 260
- **Professional Interface**: Clean, medical-grade user interface with clear results display
- **Export Functionality**: Download analysis results as JSON for record keeping
- **Robust Error Handling**: Handles various PDF formats and corruption issues

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Cancer_Predict_ruleBase
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application:**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** and navigate to `http://localhost:8501`

3. **Upload a PanTum® Detect PDF report** using the file uploader

4. **Click "Analyze Report"** to process the document

5. **View results** and download the analysis report if needed

## Classification Logic

The system uses a simple, medically-validated rule:

- **POSITIVE**: PanTum Total Score ≥ 260
- **NEGATIVE**: PanTum Total Score < 260
- **INCONCLUSIVE**: PanTum score not found in document

## Project Structure

```
Cancer_Predict_ruleBase/
├── app.py                 # Main Streamlit application
├── utils/
│   ├── pdf_parser.py     # PDF text extraction with fallback methods
│   └── rule_engine.py    # Score extraction and classification logic
├── sample_reports/       # Test PDF files
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Technical Details

### PDF Processing
- **Primary**: pdfplumber for text-based PDFs
- **Fallback**: PyMuPDF for problematic PDFs
- **Last Resort**: OCR using pytesseract for scanned documents

### Score Extraction
Uses regex patterns to identify:
- Apo10 Score (displayed for reference)
- TKTL1 Score (displayed for reference)
- PanTum Total Score (used for classification)

### Error Handling
- Graceful fallback between extraction methods
- Clear error messages for users
- Corruption detection and automatic method switching

## Dependencies

- `streamlit`: Web interface framework
- `pdfplumber`: Primary PDF text extraction
- `PyMuPDF`: Alternative PDF processing
- `pytesseract`: OCR functionality for scanned PDFs
- `Pillow`: Image processing support

## Medical Disclaimer

This application is for informational purposes only. Results should always be interpreted by qualified healthcare professionals. The system does not replace professional medical diagnosis or treatment recommendations.

## License

This project is intended for educational and research purposes. Please ensure compliance with relevant medical software regulations in your jurisdiction.