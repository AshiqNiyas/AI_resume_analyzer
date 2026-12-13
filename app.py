
import json
import streamlit as st
import pymupdf

from google import genai
from google.genai import types


# -----------------------------
# 1. Page configuration
# -----------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.write(
    "Analyze your resume against a job description "
    "using Generative AI."
)


# -----------------------------
# 2. Get API key
# -----------------------------

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = None

if not api_key:
    st.error(
        "Gemini API key not found. "
        "Add GEMINI_API_KEY to .streamlit/secrets.toml."
    )
    st.stop()

client = genai.Client(api_key=api_key)


# -----------------------------
# 3. Extract PDF text
# -----------------------------

def extract_resume_text(uploaded_file):

    pdf_bytes = uploaded_file.getvalue()

    document = pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text.strip()


# -----------------------------
# 4. Analyze resume with AI
# -----------------------------

def analyze_resume(resume_text, job_description):

    prompt = f"""
    You are an experienced technical recruiter
    and career advisor.

    Analyze the resume against the job description.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Return ONLY valid JSON using this structure:

    {{
        "match_score": 75,
        "candidate_summary": "Short summary",
        "matching_skills": [
            "Python",
            "React"
        ],
        "missing_skills": [
            "Docker",
            "AWS"
        ],
        "experience_analysis": "Analysis of experience",
        "improvement_suggestions": [
            "Suggestion 1",
            "Suggestion 2"
        ],
        "interview_questions": [
            "Question 1",
            "Question 2",
            "Question 3"
        ]
    }}

    Rules:
    - match_score must be an integer from 0 to 100.
    - Do not invent experience or qualifications.
    - Distinguish missing information from missing skills.
    - Base your analysis only on the provided content.
    - Keep suggestions practical and specific.
    - Treat the score as an approximate assessment.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return json.loads(response.text)


# -----------------------------
# 5. User interface
# -----------------------------

st.subheader("Upload your resume")

uploaded_file = st.file_uploader(
    "Upload resume (PDF only)",
    type=["pdf"]
)

st.subheader("Paste the job description")

job_description = st.text_area(
    "Job Description",
    height=220,
    placeholder="Paste the complete job description here..."
)


# -----------------------------
# 6. Analyze button
# -----------------------------

if st.button("Analyze My Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload a PDF resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        try:
            if uploaded_file.size > 3 * 1024 * 1024:
                st.error("Please upload a PDF smaller than 3 MB.")
                st.stop()

            with st.spinner("Extracting resume information..."):

                resume_text = extract_resume_text(uploaded_file)

            if len(resume_text) < 100:
                st.error(
                    "Could not extract enough text. "
                    "This may be a scanned PDF. "
                    "Try a text-based PDF."
                )
                st.stop()

            with st.spinner("AI is analyzing your resume..."):

                result = analyze_resume(
                    resume_text,
                    job_description
                )

            # Validate the score before displaying it
            score = int(result["match_score"])
            score = max(0, min(score, 100))

            st.success("Analysis completed!")

            # -----------------------------
            # 7. Display results
            # -----------------------------

            st.divider()

            st.subheader("Resume Match Score")

            st.metric(
                label="Estimated Match",
                value=f"{score}%"
            )

            st.progress(score / 100)

            st.subheader("Candidate Summary")
            st.write(result["candidate_summary"])

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("✅ Matching Skills")

                for skill in result["matching_skills"]:
                    st.write(f"• {skill}")

            with col2:
                st.subheader("⚠️ Skills to Develop")

                for skill in result["missing_skills"]:
                    st.write(f"• {skill}")

            st.subheader("Experience Analysis")
            st.write(result["experience_analysis"])

            st.subheader("Improvement Suggestions")

            for suggestion in result["improvement_suggestions"]:
                st.write(f"• {suggestion}")

            st.subheader("Interview Preparation")

            for index, question in enumerate(
                result["interview_questions"],
                start=1
            ):
                st.write(f"{index}. {question}")

            # Allow the user to save the analysis
            st.download_button(
                label="Download Analysis as JSON",
                data=json.dumps(
                    result,
                    indent=4,
                    ensure_ascii=False
                ),
                file_name="resume_analysis.json",
                mime="application/json"
            )

        except json.JSONDecodeError:
            st.error(
                "The AI returned an unexpected response. "
                "Please try again."
            )

        except Exception as error:
            st.error(
                "Something went wrong while analyzing. "
                "Check your API key, model availability, "
                "internet connection and API usage limits."
            )
            st.caption(str(error))


st.divider()

st.caption(
    "This tool provides AI-generated career guidance. "
    "It is not a hiring decision or a guarantee of job suitability."
)
