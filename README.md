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
├── notes.md                          # Running study notes & daily log
├── requirements.txt                  # Python dependencies
├── .env.example                      # Template for Gemini & Groq API keys
├── scripts/
│   └── test_llm_setup.py             # Quick health check for Ollama, Gemini & Groq
└── week01-numpy-pandas/
    ├── 01_numpy_basics.ipynb         # Week 1: NumPy walkthrough & exercises
    ├── 02_pandas_basics.ipynb        # Week 1: Pandas walkthrough & exercises
    └── sample_sales.csv              # Sample dataset for Pandas exercises
```

## Quick Start (PowerShell)

```powershell
# 1. Activate the virtual environment
.\.venv\Scripts\Activate.ps1

# 2. Launch Jupyter Notebook for Week 1
jupyter notebook week01-numpy-pandas

# 3. Copy .env.example to .env, add your Gemini & Groq keys, then test:
Copy-Item .env.example .env
python scripts/test_llm_setup.py
```

## Week 1 Resources (Codebasics)

- **NumPy Tutorial (Codebasics)**: https://www.youtube.com/playlist?list=PLeo1K3hjS3uset9zIVzJWqplaWBiacTEU
- **Pandas Tutorial (Codebasics)**: https://www.youtube.com/playlist?list=PLeo1K3hjS3uuASpe-1LjfG5f14Bnozjwy
- **Codebasics Python GitHub**: https://github.com/codebasics/py
