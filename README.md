# 📄 AI Resume Analyzer
### Analyze Your Resume Against a Job Description Using Generative AI

An AI-powered resume analysis application built with **Python, Streamlit, PyMuPDF, and Google Gemini API**.

This application helps job seekers understand how well their resume aligns with a particular job description. By leveraging Generative AI, it identifies matching skills, highlights skill gaps, evaluates experience, and generates actionable suggestions to improve the resume.

---

## 🚀 Project Overview

The AI Resume Analyzer allows users to:

1. Upload their resume in PDF format.
2. Paste a target job description.
3. Extract resume content automatically.
4. Analyze the resume using Google Gemini.
5. Generate an estimated resume match score.
6. Identify matching and missing skills.
7. Receive personalized improvement suggestions.
8. Generate potential interview questions.
9. Download the analysis as a JSON file.

## ✨ Key Features

| Feature | Description |
|---|---|
| PDF Resume Upload | Upload resumes in PDF format. |
| Text Extraction | Extract resume content using PyMuPDF. |
| AI-Powered Analysis | Analyze resumes using Google Gemini. |
| Resume Match Score | Generate an estimated compatibility score. |
| Skill Gap Analysis | Identify matching and missing skills. |
| Experience Analysis | Evaluate relevant professional experience. |
| Improvement Suggestions | Provide actionable resume improvement tips. |
| Interview Preparation | Generate job-specific interview questions. |
| JSON Export | Download the generated analysis. |

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Streamlit** – Interactive web application framework.
- **PyMuPDF** – PDF text extraction.
- **Google Gemini API** – Generative AI-powered resume analysis.
- **JSON** – Structured AI response and data export.

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
│
├── requirements.txt
│
├── .streamlit/
│   └── secrets.toml
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/ai-resume-analyzer.git

cd ai-resume-analyzer
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

Create a `requirements.txt` file:

```text
streamlit
pymupdf
google-genai
```

Install the packages:

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API Key

1. Visit Google AI Studio.
2. Generate a Gemini API key.
3. Create a `.streamlit` folder in your project directory.
4. Inside it, create `secrets.toml`.

Add the following:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Get your API key:

https://aistudio.google.com/apikey

**Important:** Never share your API key or upload `secrets.toml` to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 Application Workflow

```text
        User
         |
         v
   Upload Resume PDF
         |
         v
  Extract PDF Text
      (PyMuPDF)
         |
         v
  Enter Job Description
         |
         v
  Send Data to Gemini API
         |
         v
    AI Analysis
         |
         v
   Structured JSON
         |
         v
   Display Results
         |
         v
   Download Analysis
```

## 📊 Sample Analysis Output

The Gemini API generates structured JSON similar to the following:

```json
{
    "match_score": 82,
    "candidate_summary": "A full-stack developer with experience in React and Python.",
    "matching_skills": [
        "Python",
        "React",
        "REST API",
        "MongoDB"
    ],
    "missing_skills": [
        "Docker",
        "AWS"
    ],
    "experience_analysis": "The candidate has relevant full-stack development experience.",
    "improvement_suggestions": [
        "Highlight relevant full-stack projects.",
        "Add measurable achievements to experience descriptions."
    ],
    "interview_questions": [
        "Explain React component lifecycle.",
        "How do REST APIs work?",
        "How would you deploy a full-stack application?"
    ]
}
```

*Note: This is illustrative sample output. Actual results depend on the resume, job description and AI response.*

## 🧠 Concepts Covered in This Project

This project demonstrates several important Python and AI development concepts:

- Python functions and modular programming.
- Working with external APIs.
- PDF processing and text extraction.
- Prompt engineering.
- Generative AI integration.
- Structured JSON generation.
- Exception handling.
- Input validation.
- Streamlit UI development.
- File uploads and downloads.
- API key and secret management.

## 🔮 Future Enhancements

The project can be extended with:

- Resume improvement and rewriting.
- Multiple resume comparisons.
- Resume analysis history.
- User authentication.
- Database integration using MongoDB.
- OCR support for scanned resumes.
- Downloadable PDF reports.
- Job recommendation based on resume skills.
- ATS keyword analysis.
- AI-powered cover letter generation.
- Dashboard for tracking multiple job applications.

## 🔐 Security and Privacy

- Keep API keys in Streamlit secrets.
- Do not commit confidential resume information.
- Avoid storing uploaded resumes without user consent.
- Use secure deployment practices.
- Inform users before sending resume content to external AI services.

## ⚠️ Disclaimer

The resume match score is an AI-generated estimate and should not be treated as an official Applicant Tracking System (ATS) score or hiring decision.

The analysis may contain inaccuracies. Users should independently verify all recommendations and qualifications.

## 👨‍💻 Learning Project

This project is designed as a practical introduction to building AI-powered applications using Python and Generative AI.

**Recommended for:**
- College students.
- Python beginners.
- Aspiring AI developers.
- Full-stack developers.
- Students exploring Generative AI.

---

### ⭐ Support the Project

If you find this project useful, consider giving the repository a ⭐ on GitHub.

**Built with Python, Streamlit and Google Gemini AI.**
