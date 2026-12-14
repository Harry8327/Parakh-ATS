<div align="center">

# 🎯 Parakh-ATS

**AI & NLP-Powered Resume Analyzer, Skill Validator, and Job Description Matcher**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SentenceTransformers](https://img.shields.io/badge/SentenceTransformers-Semantic_Matching-F59E0B?style=for-the-badge)](https://www.sbert.net/)
[![Supabase](https://img.shields.io/badge/Supabase-Auth_%26_History-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)](https://supabase.com/)

</div>

---

**Parakh-ATS** evaluates resumes for Applicant Tracking System (ATS) compatibility, validates whether claimed skills are actually demonstrated in projects and work experience, compares resumes against target job descriptions, and generates downloadable PDF reports (`parakh_ats_report.pdf`).

---

## ✨ Core Features

- **📊 5-Dimension ATS Scoring (0–100):** Evaluates Formatting, Keywords & Skills, Content Quality, Skill Validation, and ATS Compatibility.
- **🔍 Semantic Skill Validation:** Cross-checks listed skills against project and experience descriptions using substring + SentenceTransformer cosine similarity.
- **🎯 Job Description Matcher:** Combines fuzzy keyword matching (`60%`) and semantic embedding similarity (`40%`) to compute a match percentage, missing keywords, and skills gap.
- **💡 Actionable Feedback & Recommendations:** Pinpoints critical/high/medium/low issues with concrete fix instructions and rewrite examples.
- **📑 PDF & Text Export:** Generates formatted PDF reports via Jinja2 + WeasyPrint alongside plain-text summaries.
- **🔐 Auth & Analysis History:** Supports Supabase email/password + Google OAuth sign-in and stores past analyses per user.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U["User Browser"] --> FE["Streamlit Frontend<br/>(frontend/streamlit_app.py)"]
    FE -->|Auth / OAuth| SB["Supabase Auth"]
    FE -->|REST + Bearer JWT| API["FastAPI Backend<br/>(backend/main.py)"]
    API --> PARSE["Resume Parser<br/>(PDF / DOC / DOCX)"]
    API --> GROQ["Groq LLM Parser<br/>(openai/gpt-oss-120b)"]
    API --> NLP["spaCy + SentenceTransformer<br/>(Semantic & Skill Matching)"]
    API --> PDF["Jinja2 + WeasyPrint<br/>(parakh_ats_report.pdf)"]
    API -->|Save & Fetch History| DB["Supabase REST<br/>(analyses table)"]
```

---

## 📐 Scoring & Matching Breakdown

<details>
<summary><b>Click to expand the 100-point ATS scoring weights &amp; JD match formula</b></summary>

<br>

| Component | Max Points | What It Evaluates |
| --- | :---: | --- |
| **Formatting** | 20 | Structure, section organization, and ATS-safe layout |
| **Keywords & Skills** | 25 | Relevant technical/domain terms and skill coverage |
| **Content Quality** | 25 | Action verbs, measurable impact, and experience depth |
| **Skill Validation** | 15 | Evidence of claimed skills inside projects & work experience |
| **ATS Compatibility** | 15 | Contact info completeness, parseability, and privacy checks |

**Job Description Match Formula:**
$$\text{Match \%} = (0.6 \times \text{Keyword Overlap} + 0.4 \times \text{Semantic Similarity}) \times 100$$

</details>

---

## 🚀 Quick Start

<details open>
<summary><b>1. Prerequisites &amp; Installation</b></summary>

```bash
git clone https://github.com/Harry8327/Parakh-ATS.git
cd Parakh-ATS

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python -m spacy download en_core_web_md
```

> **Note:** On macOS, `weasyprint` and `python-magic` may require system libraries (`pango`, `cairo`, `libmagic` via Homebrew).

</details>

<details open>
<summary><b>2. Environment Configuration</b></summary>

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

| Variable | Required | Purpose |
| --- | :---: | --- |
| `GROQ_API_KEY` | Yes | Groq API key for structured resume & JD parsing |
| `SUPABASE_URL` | Yes | Your Supabase project URL |
| `SUPABASE_KEY` | Yes | Supabase service/secret key for backend history storage |
| `SUPABASE_ANON_KEY` | Yes | Supabase anon key for frontend authentication |
| `SUPABASE_JWT_SECRET` | Yes | Verifies Bearer JWTs on protected API routes |
| `AUTH_REDIRECT_URL` | No | OAuth redirect URL (defaults to `http://localhost:8501`) |
| `SENTENCE_TRANSFORMER_MODEL` | No | Overrides embedding model (defaults to `ml-model/finetuned-bert` if present, else `all-MiniLM-L6-v2`) |

</details>

<details open>
<summary><b>3. Run Backend &amp; Frontend</b></summary>

Start the **FastAPI backend** (Terminal 1):

```bash
uvicorn backend.main:app --reload --port 8000
```

Start the **Streamlit frontend** (Terminal 2):

```bash
streamlit run frontend/streamlit_app.py
```

</details>

---

## 🔌 API Endpoints

<details>
<summary><b>Click to expand FastAPI routes (`/api/v1`)</b></summary>

<br>

| Method | Endpoint | Auth | Description |
| --- | --- | :---: | --- |
| `GET` | `/api/v1/health` | No | Confirms spaCy and SentenceTransformer models are loaded |
| `POST` | `/api/v1/analyze-resume` | Bearer JWT | Parses resume (PDF/DOC/DOCX, max 5 MB), scores it, and optionally compares against a JD |
| `GET` | `/api/v1/history` | Bearer JWT | Lists saved analyses for the authenticated user |
| `DELETE` | `/api/v1/history/{analysis_id}` | Bearer JWT | Deletes a saved analysis entry |
| `POST` | `/api/v1/generate-pdf` | Bearer JWT | Generates `parakh_ats_report.pdf` from an analysis payload |
| `GET` | `/api/v1/history/{analysis_id}/pdf` | Bearer JWT | Downloads the PDF report for a saved analysis |

</details>

---

## 📁 Project Structure

<details>
<summary><b>Click to explore the repository layout</b></summary>

```text
Parakh-ATS/
├── backend/
│   ├── api/            # FastAPI routes & Supabase JWT auth dependency
│   ├── core/           # Configuration, weights, and model selection
│   ├── database/       # Async Supabase REST client for analysis history
│   ├── models/         # Pydantic response schemas
│   ├── services/       # Resume/Groq parsers, ATS scorer, JD matcher, PDF export
│   ├── templates/      # Jinja2 HTML templates for PDF report generation
│   ├── utils/          # Fuzzy keyword matching & logging helpers
│   └── main.py         # FastAPI app & model lifespan loader
├── frontend/
│   ├── .streamlit/     # Streamlit theme & upload settings
│   ├── assets/         # Custom dark navy + gold CSS theme
│   ├── components/     # Score cards, skill validation, feedback & JD UI blocks
│   ├── services/       # Backend API client & Supabase auth client
│   ├── views/          # Landing, Scorer, History, and Resources pages
│   └── streamlit_app.py
├── jupyter_notebooks/  # EDA, BERT embedding experiments, and fine-tuning notebooks
├── .env.example        # Environment variable template
├── .gitignore          # Excludes .env, venv, logs, caches, and >100 MB model weights
└── requirements.txt
```

</details>

---

## 🧠 About the Embedding Model

The repository includes fine-tuning notebooks in `jupyter_notebooks/` (`BERT_Finetune.ipynb` trained an `all-mpnet-base-v2` SentenceTransformer with `CosineSimilarityLoss` on resume–JD pairs). Because raw `.safetensors` weights (`~418 MB`) exceed GitHub's 100 MB file limit, `ml-model/` is excluded via `.gitignore`. When cloned without local fine-tuned weights, the backend automatically falls back to `all-MiniLM-L6-v2` (or any model specified in `SENTENCE_TRANSFORMER_MODEL`).
