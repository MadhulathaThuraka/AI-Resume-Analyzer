
import streamlit as st

from resume_parser import extract_text
from skill_extractor import extract_skills


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------- HEADER ----------------

st.title("📄 AI-Powered Resume Analyzer")

st.write(
    "Upload your resume and analyze your technical skills "
    "using Natural Language Processing (NLP)."
)

st.divider()


# ---------------- RESUME UPLOAD ----------------

st.subheader("📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume (PDF format)",
    type=["pdf"]
)


# ---------------- RESUME ANALYSIS ----------------

if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    try:

        # Extract text from PDF
        resume_text = extract_text(uploaded_file)

        if resume_text.strip():

            st.divider()

            # Display extracted text
            st.subheader("📃 Extracted Resume Content")

            st.text_area(
                "Resume Text",
                resume_text,
                height=250
            )

            # Extract technical skills
            skills = extract_skills(resume_text)

            st.divider()

            # Display identified skills
            st.subheader("💻 Technical Skills Analysis")

            if skills:

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        label="Total Skills Found",
                        value=len(skills)
                    )

                with col2:
                    st.metric(
                        label="Resume Status",
                        value="Analyzed"
                    )

                st.success("Technical skills identified successfully!")

                # Display skills as tags
                st.write("### Your Skills")

                for skill in skills:
                    st.write(f"✅ {skill}")

            else:

                st.warning(
                    "No matching technical skills were found "
                    "in your resume."
                )

        else:

            st.warning(
                "No readable text found. "
                "Please upload a text-based PDF resume. "
                "Scanned PDFs require OCR."
            )

    except Exception as e:

        st.error(
            f"Something went wrong while analyzing your resume: {e}"
        )


# ---------------- FOOTER ----------------

else:

    st.info(
        "Please upload a PDF resume to start the analysis."
    )

st.divider()

st.caption(
    "AI Resume Analyzer | Built using Python, Streamlit and NLP"
)
