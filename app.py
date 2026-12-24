import streamlit as st

from src import sample_data
from src.matcher import analyze_match
from src.text_processor import clean_text, extract_text

st.set_page_config(page_title="Resume Matcher", page_icon="📄")
st.title("Resume Matcher")
st.write("Compare your resume with a job description. TF-IDF weights words and "
         "two-word phrases, then cosine similarity measures wording overlap.")
demo = st.button("Try with Sample Data")
st.divider()
left, right = st.columns(2)
pdf = left.file_uploader("Resume (PDF)", type=["pdf"], help="Use a PDF with selectable text.")
job = right.text_area("Job description", height=155, placeholder="Paste the role and requirements…")
submit = st.button("Analyze Match", type="primary")

if demo:
    resume, job = sample_data.RESUME, sample_data.JOB
    with st.expander("Sample inputs · Python / AI Intern"):
        st.text(resume)
        st.text(job)
elif submit:
    if pdf is None or not job.strip():
        st.warning("Upload a PDF resume and paste a job description to continue.")
        st.stop()
    try:
        resume = extract_text(pdf)
    except ValueError as error:
        st.error(str(error))
        st.stop()
    if not resume:
        st.warning("No text found. Run OCR on scanned pages or upload a text-based PDF.")
        st.stop()
else:
    st.stop()

resume, job = clean_text(resume), clean_text(job)
if not resume or not job:
    st.warning("Both inputs need meaningful English words after cleaning.")
    st.stop()

score, matched, missing = analyze_match(resume, job)
with st.container(border=True):
    st.metric("Sample match" if demo else "Match score", f"{score:.1f}%")
    st.progress(score / 100)
    st.caption("This measures shared wording. It cannot predict hiring outcomes.")
for column, title, terms in zip(st.columns(2), ["Matched Keywords", "Missing Keywords"],
                                [matched, missing]):
    column.subheader(title)
    column.markdown("\n".join(f"- {term}" for term in terms) or "None")
st.subheader("How to Improve Your Score")
st.info("Review these terms first — " + ", ".join(missing[:3]) +
        ". Where relevant, describe a project that shows how you used the skill and what changed."
        if missing else "All top terms appear. Strengthen your examples with measurable results.")
