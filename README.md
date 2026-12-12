
<div align="center">

# ResumeMatch AI

### Intelligent Resume Screening & Job Matching Platform

**Analyze. Match. Improve.**

A Python-powered resume analysis application that extracts skills from multiple document formats and evaluates keyword compatibility with job descriptions.

</div>

---

## Overview

ResumeMatch AI is a resume screening application designed to simplify the initial resume evaluation process.

The application extracts resume content from PDF, DOCX and image files, identifies relevant technical skills, and compares them against a provided job description.

It generates a compatibility score, highlights matched and missing skills, and provides a downloadable PDF analysis report.

## Problem Statement

Manually reviewing resumes and comparing technical skills against job requirements can be time-consuming.

ResumeMatch AI provides a simple automated approach to identify relevant skills and highlight potential skill gaps.

## Key Features

| Feature | Description |
|---|---|
| Multi-format Upload | Supports PDF, DOCX, JPG, JPEG and PNG |
| PDF Text Extraction | Extracts text from standard PDFs |
| OCR Processing | Reads text from scanned PDFs and images |
| Skill Identification | Detects technical skills using keyword matching |
| Match Score | Calculates job-description keyword compatibility |
| Skill Gap Analysis | Identifies matched and missing skills |
| Improvement Suggestions | Highlights skills to improve |
| PDF Report | Generates a downloadable analysis report |

## Supported File Formats

- PDF – Text extraction and scanned document OCR
- DOCX – Microsoft Word document extraction
- JPG / JPEG – Image-based text extraction
- PNG – Image-based text extraction

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyPDF | PDF text extraction |
| Tesseract OCR | Optical character recognition |
| Poppler | PDF page rendering for OCR |
| Pillow | Image processing |
| python-docx | DOCX text extraction |
| ReportLab | PDF report generation |

## Application Workflow

1. Enter the job description.
2. Upload a resume in a supported format.
3. Extract resume text using the appropriate extraction method.
4. Identify technical skills.
5. Compare resume skills with job requirements.
6. Calculate the keyword match percentage.
7. Display matched and missing skills.
8. Generate a downloadable PDF report.

## Project Structure

```text
ResumeMatch-AI/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation & Setup

### Prerequisites

- Python 3
- Tesseract OCR
- Poppler
- pip package manager

### 1. Clone the Repository

```bash
git clone https://github.com/harithabalaji28/ResumeMatch-AI.git
```

### 2. Navigate to the Project

```bash
cd ResumeMatch-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure OCR

Install Tesseract OCR and Poppler on your system.

Update their executable paths in `app.py` according to your computer's configuration.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Output

The application provides:

- Resume compatibility percentage
- Matched technical skills
- Missing technical skills
- Skill improvement suggestions
- Downloadable PDF analysis report

## Current Limitations

- Skill matching is based on predefined keywords.
- The match percentage measures keyword overlap, not overall candidate suitability.
- OCR accuracy depends on image quality and document clarity.
- The current scanned PDF OCR processing limit is 10 pages.
- OCR is currently configured for English text.
- Local OCR executable paths require configuration on other systems.

## Future Enhancements

- Semantic resume matching using NLP.
- Expanded technical skill database.
- Job-role recommendations.
- Resume improvement recommendations.
- Cloud deployment with OCR dependency configuration.
- Support for additional document formats and languages.

## Author

**Haritha B.**

Artificial Intelligence and Data Science Student
### Intelligent Resume Screening & Job Matching Platform

**[🚀 Live Demo](https://resumematch-ai-haritha28.streamlit.app/)**

**Analyze. Match. Improve.**
---

<div align="center">

**ResumeMatch AI**

*Making Resume Analysis Simpler and Smarter.*

Built with Python and Streamlit.

</div>
