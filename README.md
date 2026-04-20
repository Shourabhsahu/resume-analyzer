# AI Resume Analyzer

Analyze resumes with NLP — get ATS scores and AI-powered improvement suggestions.

## Architecture
```
resume-analyzer/
├── app.py                  # Streamlit UI
├── src/
│   ├── extractor.py        # PDF/DOCX text extraction
│   ├── nlp_pipeline.py     # NLP analysis (skills, keywords)
│   ├── ats_scorer.py       # ATS compatibility scoring
│   └── llm_advisor.py      # LLM improvement suggestions
├── utils/
│   ├── config.py           # Configuration
│   └── skill_data.py       # Skill/keyword databases
├── data/                   # Uploads (auto-created)
├── requirements.txt
└── .env
```

## Setup
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

Create `.env`:
```
OPENAI_API_KEY=your-key-here
```

## Run
```bash
streamlit run app.py
```

## Features
- PDF and DOCX resume parsing
- NLP-based skill and keyword extraction
- ATS compatibility scoring (0-100)
- Section analysis (education, experience, skills)
- AI-powered improvement suggestions
