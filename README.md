# AI / ML Learning Roadmap

Structured hands-on repo for learning Data Science, Machine Learning, Deep Learning, and LLM engineering.

## Setup Checklist

- [x] GitHub repo created (`Muhammad-Ali-dev/ai-ml-roadmap`)
- [x] Notes file initialized ([`notes.md`](./notes.md))
- [x] Local Python `.venv` configured (`numpy`, `pandas`, `matplotlib`, `jupyter`)
- [x] Ollama installed and tested locally (`llama3.2`)
- [ ] Sign in to [Google Colab](https://colab.research.google.com) (connect GitHub to open notebooks directly)
- [ ] Create/verify [Kaggle](https://www.kaggle.com) account (verify phone number in Settings for free weekly GPU quota)
- [ ] Get free [Gemini API key](https://aistudio.google.com/apikey) and add to `.env`
- [ ] Get free [Groq API key](https://console.groq.com/keys) and add to `.env`
- [ ] Run `python scripts/test_llm_setup.py` to verify Ollama, Gemini, and Groq

## Repo Structure

```text
ai-ml-roadmap/
├── notes.md                                # Running study notes & weekly checklists (Weeks 1–4)
├── requirements.txt                        # Python dependencies
├── .env.example                            # Template for Gemini & Groq API keys
├── scripts/
│   └── test_llm_setup.py                   # Quick health check for Ollama, Gemini & Groq
├── week01-numpy-pandas/
│   ├── 01_numpy_basics.ipynb               # Week 1: NumPy arrays, slicing, axis, broadcasting
│   ├── 02_pandas_basics.ipynb              # Week 1: DataFrames, cleaning, groupby, merge
│   └── sample_sales.csv
├── week02-eda-visualization/
│   ├── 01_matplotlib_seaborn_basics.ipynb  # Week 2: Charts, subplots, correlation heatmaps
│   ├── 02_eda_mini_project.ipynb           # Week 2: 5-step EDA, IQR outliers, feature engineering
│   └── student_performance.csv
├── week03-ml-foundations/
│   ├── 01_linear_logistic_regression.ipynb # Week 3: Pipelines, Regression & Classification metrics
│   ├── 02_trees_rf_and_evaluation.ipynb    # Week 3: Overfitting, Random Forest, CV, GridSearchCV
│   └── housing_mini.csv
└── week04-llm-and-capstone/
    ├── 01_llm_apis_and_prompting.ipynb     # Week 4: Ollama vs Gemini vs Groq, JSON extraction
    └── 02_rag_and_capstone_project.ipynb   # Week 4: Local Mini-RAG over your own notes + Capstone
```

## Quick Start (PowerShell)

```powershell
# 1. Activate the virtual environment
.\.venv\Scripts\Activate.ps1

# 2. Launch Jupyter Notebook from the repo root (access all weeks)
jupyter notebook

# 3. Copy .env.example to .env, add your Gemini & Groq keys, then test:
Copy-Item .env.example .env
python scripts/test_llm_setup.py
```

## Month 1 Study Resources

- **Week 1 — NumPy (Codebasics)**: https://www.youtube.com/playlist?list=PLeo1K3hjS3uset9zIVzJWqplaWBiacTEU
- **Week 1 — Pandas (Codebasics)**: https://www.youtube.com/playlist?list=PLeo1K3hjS3uuASpe-1LjfG5f14Bnozjwy
- **Week 2 — Matplotlib (Codebasics)**: https://www.youtube.com/playlist?list=PLeo1K3hjS3uu4Lr8_kro2AqaO6CFYgKOl
- **Week 3 — Machine Learning (Codebasics)**: https://www.youtube.com/playlist?list=PLeo1K3hjS3uvCeTYTeyfe0-rN5r8zn9rw
- **Week 4 — Ollama Docs**: https://docs.ollama.com | **Gemini API Docs**: https://ai.google.dev/gemini-api/docs
- **Codebasics Python GitHub**: https://github.com/codebasics/py
