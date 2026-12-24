# Resume-to-Job-Description Matcher

[Live Demo on Streamlit Cloud](YOUR_STREAMLIT_URL_HERE)

Compare a PDF resume with a job posting to see how closely their wording overlaps. Review the highest-weighted terms in the posting and identify experience you could describe more clearly.

## Key features

- Extract selectable text from PDFs and flag unreadable or scanned files.
- Calculate a percentage with TF-IDF and cosine similarity.
- Split up to 15 top unigrams and bigrams into matched and missing keywords.
- Select **Try with Sample Data** for a one-click Python / AI Intern example.

## Tech stack and pipeline

Python powers the Streamlit interface. pypdf extracts resume text, NLTK supplies English stopwords, and scikit-learn computes the score.

    PDF → pypdf → resume text ─┐
                               ├→ lowercase → remove punctuation, numbers and stopwords
    Job description ───────────┘
      → shared TF-IDF vectors for words and two-word phrases
      → cosine similarity × 100 and a ranked keyword comparison

The model fits just the two inputs. Synonyms can go unrecognized, and punctuation removal can merge distinct skill names such as C and C++. A missing phrase is a prompt to review your wording, not evidence that you lack a skill.

## Run locally

Use Python 3.12.

```bash
git clone https://github.com/swamyveeranna/resume-matcher.git
cd resume-matcher
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
streamlit run app.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. The first analysis downloads NLTK stopwords if needed. If the download fails, the app uses scikit-learn's English stopwords, which may slightly change results.

## Deploy

In Streamlit Community Cloud, select the GitHub repository, branch `main`, and entry point `app.py`. After deployment, replace the demo placeholder above with the public app URL.
