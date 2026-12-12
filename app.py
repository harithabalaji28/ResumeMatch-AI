
import os
import re
import streamlit as st
from io import BytesIO
from datetime import datetime

from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from PIL import Image
from docx import Document
from pdf2image import convert_from_bytes
import pytesseract


# ==========================================
# OCR CONFIGURATION
# ==========================================

if os.name == "nt":
    pytesseract.pytesseract.tesseract_cmd = (
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    POPPLER_PATH = (
        r"C:\Users\Haritha Balaji\Downloads\Release-26.09.0-0"
        r"\poppler-26.09.0\Library\bin"
    )
else:
    POPPLER_PATH = None

MAX_OCR_PAGES = 10


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ResumeMatch AI",
    page_icon="📄",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f5f3ff, #eff6ff);
}

.main .block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown h4 {
    color: #312e81 !important;
    font-weight: 800 !important;
}

label,
[data-testid="stWidgetLabel"] p,
[data-testid="stFileUploaderDropzoneInstructions"] {
    color: #1e1b4b !important;
    font-weight: 700 !important;
}

.stMarkdown p,
.stMarkdown li {
    color: #334155;
}

.hero {
    background: linear-gradient(120deg, #4338ca, #7c3aed, #2563eb);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 36px;
}

.hero p {
    color: #ffffff !important;
    font-size: 16px;
}

[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #c4b5fd;
    box-shadow: 0 4px 15px rgba(79,70,229,0.08);
}

[data-testid="stMetricLabel"] p {
    color: #4338ca !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #312e81 !important;
    font-weight: 800 !important;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-weight: 700;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #4338ca;
    color: white !important;
    border: none;
}

[data-testid="stFileUploader"] {
    background: white;
    padding: 15px;
    border-radius: 15px;
    border: 1px dashed #818cf8;
}

[data-testid="stFileUploader"] section {
    background: white;
}

.stTextArea textarea {
    background: white !important;
    color: #1e293b !important;
    -webkit-text-fill-color: #1e293b !important;
    border-radius: 12px;
    border: 1px solid #a5b4fc;
    opacity: 1 !important;
}

.stTextArea textarea::placeholder {
    color: #64748b !important;
}

[data-testid="stCode"] {
    background: #ffffff !important;
    border: 1px solid #c4b5fd !important;
    border-radius: 12px !important;
}

[data-testid="stCode"] pre,
[data-testid="stCode"] code {
    color: #1e293b !important;
    background: #ffffff !important;
}

.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
}

.skill-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #ddd6fe;
    margin-bottom: 10px;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #475569 !important;
    padding: 25px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>📄 ResumeMatch AI</h1>
    <p>
        Smart Resume Screening & Job Matching Platform
        <br>
        Discover your skills. Analyze your resume.
        Find your career opportunities.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SKILL DATABASE
# ==========================================

skills = [
    "python", "java", "sql", "machine learning",
    "deep learning", "data analysis", "pandas",
    "numpy", "power bi", "excel", "html", "css",
    "javascript", "streamlit", "tensorflow",
    "scikit-learn"
]


# ==========================================
# SKILL DETECTION
# ==========================================

def find_skills(text):

    found = []

    for skill in skills:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found.append(skill)

    return found


# ==========================================
# RESUME TEXT EXTRACTION
# ==========================================

def extract_resume_text(uploaded_file):

    file_bytes = uploaded_file.getvalue()
    file_name = uploaded_file.name.lower()

    extracted_text = ""
    ocr_pages = 0
    ocr_skipped = False

    # PDF EXTRACTION
    if file_name.endswith(".pdf"):

        reader = PdfReader(BytesIO(file_bytes))

        page_texts = []

        for page in reader.pages:
            page_texts.append(page.extract_text() or "")

        pages_to_ocr = [
            index for index, text in enumerate(page_texts)
            if not text.strip()
        ]

        pages_to_process = pages_to_ocr[:MAX_OCR_PAGES]

        if len(pages_to_ocr) > MAX_OCR_PAGES:
            ocr_skipped = True

        for page_index in pages_to_process:

            page_number = page_index + 1

            images = convert_from_bytes(
                file_bytes,
                dpi=200,
                first_page=page_number,
                last_page=page_number,
                poppler_path=POPPLER_PATH
            )

            if images:

                page_texts[page_index] = pytesseract.image_to_string(
                    images[0],
                    lang="eng"
                )

                ocr_pages += 1

        extracted_text = "\n".join(page_texts)

    # DOCX EXTRACTION
    elif file_name.endswith(".docx"):

        document = Document(BytesIO(file_bytes))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        table_text = []

        for table in document.tables:

            for row in table.rows:

                for cell in row.cells:
                    table_text.append(cell.text)

        extracted_text = "\n".join(
            paragraphs + table_text
        )

    # IMAGE EXTRACTION
    elif file_name.endswith((".jpg", ".jpeg", ".png")):

        image = Image.open(
            BytesIO(file_bytes)
        ).convert("RGB")

        extracted_text = pytesseract.image_to_string(
            image,
            lang="eng"
        )

        ocr_pages = 1

    else:
        raise ValueError("Unsupported file format.")

    return extracted_text, ocr_pages, ocr_skipped


# ==========================================
# PDF REPORT GENERATION
# ==========================================

def create_pdf_report(score, matched, missing):

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4

    pdf.setTitle("ResumeMatch AI Report")

    pdf.setFillColorRGB(0.26, 0.22, 0.78)
    pdf.rect(0, height - 115, width, 115, fill=1, stroke=0)

    pdf.setFillColorRGB(1, 1, 1)
    pdf.setFont("Helvetica-Bold", 23)
    pdf.drawString(50, height - 55, "ResumeMatch AI")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, height - 80, "Resume Analysis Report")

    pdf.setFillColorRGB(0.15, 0.15, 0.2)
    pdf.setFont("Helvetica", 11)

    y = height - 155

    pdf.drawString(
        50, y,
        "Generated: " + datetime.now().strftime("%d-%m-%Y %H:%M")
    )

    y -= 45

    pdf.setFont("Helvetica-Bold", 19)
    pdf.drawString(50, y, f"Resume Match Score: {score}%")

    y -= 50

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Matched Skills")

    y -= 25
    pdf.setFont("Helvetica", 11)

    if matched:

        for skill in matched:

            if y < 60:
                pdf.showPage()
                y = height - 60
                pdf.setFont("Helvetica", 11)

            pdf.drawString(65, y, "+ " + skill.title())
            y -= 20

    else:
        pdf.drawString(65, y, "No matching skills found.")
        y -= 20

    y -= 20

    if y < 60:
        pdf.showPage()
        y = height - 60

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Missing Skills")

    y -= 25
    pdf.setFont("Helvetica", 11)

    if missing:

        for skill in missing:

            if y < 60:
                pdf.showPage()
                y = height - 60
                pdf.setFont("Helvetica", 11)

            pdf.drawString(65, y, "- " + skill.title())
            y -= 20

    else:
        pdf.drawString(65, y, "No missing skills detected.")

    pdf.save()

    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# INPUT SECTION
# ==========================================

st.markdown("## 🎯 Analyze Your Resume")

col1, col2 = st.columns(2)

with col1:

    st.markdown("### 💼 Job Description")

    job_description = st.text_area(
        "Paste the job requirements here",
        height=220,
        placeholder="Example: Python, SQL, Machine Learning, Pandas..."
    )

with col2:

    st.markdown("### 📁 Upload Your Resume")

    resume = st.file_uploader(
        "Upload PDF, DOCX or Image Resume",
        type=["pdf", "docx", "jpg", "jpeg", "png"]
    )

    if resume:
        st.success(f"Resume selected: {resume.name}")


# ==========================================
# ANALYZE BUTTON
# ==========================================

if st.button("✨ Analyze My Resume", use_container_width=True):

    if resume is None:

        st.warning("Please upload your resume first.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            with st.spinner(
                "Extracting resume text and analyzing skills..."
            ):

                resume_text, ocr_pages, ocr_skipped = extract_resume_text(
                    resume
                )

                if not resume_text.strip():

                    st.error(
                        "No readable text found. Please upload a clearer "
                        "document or image."
                    )

                    st.session_state.pop("analysis", None)

                else:

                    resume_skills = find_skills(resume_text)

                    job_skills = find_skills(job_description)

                    matched_skills = [
                        skill for skill in job_skills
                        if skill in resume_skills
                    ]

                    missing_skills = [
                        skill for skill in job_skills
                        if skill not in resume_skills
                    ]

                    score = (
                        round(
                            len(matched_skills) /
                            len(job_skills) * 100
                        )
                        if job_skills else 0
                    )

                    st.session_state["analysis"] = {
                        "score": score,
                        "matched": matched_skills,
                        "missing": missing_skills,
                        "resume_text": resume_text,
                        "job_skills": job_skills,
                        "ocr_pages": ocr_pages,
                        "ocr_skipped": ocr_skipped
                    }

                    st.success("Resume analyzed successfully!")

                    if ocr_pages:
                        st.info(
                            f"OCR was used on {ocr_pages} page(s)."
                        )

                    if ocr_skipped:
                        st.warning(
                            "Some scanned PDF pages were not OCR-processed. "
                            "The current limit is 10 scanned pages."
                        )

                    if not job_skills:
                        st.warning(
                            "No skills from the current skill database "
                            "were found in the job description. "
                            "The match score is 0%."
                        )

        except Exception as e:

            st.session_state.pop("analysis", None)
            st.error(f"Analysis error: {e}")


# ==========================================
# RESULTS SECTION
# ==========================================

if "analysis" in st.session_state:

    result = st.session_state["analysis"]

    st.divider()

    st.markdown("## 📊 Analysis Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🎯 Match Score",
        f"{result['score']}%"
    )

    col2.metric(
        "✅ Matched Skills",
        len(result["matched"])
    )

    col3.metric(
        "📌 Missing Skills",
        len(result["missing"])
    )

    st.markdown("### Resume Compatibility")

    st.progress(result["score"] / 100)

    if result["score"] >= 75:

        st.success("Excellent keyword match!")

    elif result["score"] >= 40:

        st.info("Good start! Some skills could be improved.")

    else:

        st.warning("There are several skills to work on.")

    st.markdown("### ✅ Matched Skills")

    if result["matched"]:

        cols = st.columns(3)

        for i, skill in enumerate(result["matched"]):

            with cols[i % 3]:

                st.markdown(
                    f"""
                    <div class="skill-card">
                        <span style="color:#15803d;">
                        ✔ {skill.title()}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    else:

        st.info("No matching skills found.")

    st.markdown("### 📚 Skills to Improve")

    if result["missing"]:

        cols = st.columns(3)

        for i, skill in enumerate(result["missing"]):

            with cols[i % 3]:

                st.markdown(
                    f"""
                    <div class="skill-card">
                        <span style="color:#b91c1c;">
                        ✖ {skill.title()}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    else:

        st.success("All identified job skills are matched!")

    st.markdown("### 💡 Improvement Suggestions")

    if result["missing"]:

        for skill in result["missing"]:

            st.write(
                f"📌 Consider learning or improving **{skill.title()}**."
            )

    else:

        st.write("Keep improving your existing skills!")

    with st.expander("📄 View Extracted Resume Text"):

        st.markdown("**Extracted text from your uploaded resume:**")

        st.code(
            result["resume_text"],
            language=None
        )

    st.divider()

    report = create_pdf_report(
        result["score"],
        result["matched"],
        result["missing"]
    )

    st.download_button(
        label="📥 Download PDF Analysis Report",
        data=report,
        file_name="ResumeMatch_AI_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    Made with 💜 using Python & Streamlit
    <br>
    ResumeMatch AI | Intelligent Resume Analysis
</div>
""", unsafe_allow_html=True)
