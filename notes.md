# AI / ML Study Notes

> Keep short, concrete notes in your own words after every session. Log what tripped you up and how you fixed it.

---

## Environment & Accounts Log

- **GitHub Repo**: `https://github.com/Muhammad-Ali-dev/ai-ml-roadmap`
- **Google Colab**: _Add link to your Colab Drive folder once created_
- **Kaggle Profile**: _Add your Kaggle profile URL_
- **Local LLM**: Ollama (`llama3.2`)
- **Cloud LLM APIs**: Gemini (`GEMINI_API_KEY` in `.env`), Groq (`GROQ_API_KEY` in `.env`)

---

## Week 1 — NumPy & Pandas (Codebasics)

### Progress Tracker
- [ ] NumPy: Arrays vs Python lists (memory & speed)
- [ ] NumPy: Indexing, slicing, stacking, reshaping
- [ ] NumPy: Broadcasting & vectorized operations
- [ ] NumPy: Aggregations (`axis=0` vs `axis=1`) & boolean masking
- [ ] Pandas: Series & DataFrame creation, reading CSV/Excel
- [ ] Pandas: Selection (`loc`, `iloc`, boolean filtering)
- [ ] Pandas: Handling missing data (`isna`, `fillna`, `dropna`, `interpolate`)
- [ ] Pandas: `groupby` split-apply-combine
- [ ] Pandas: `concat`, `merge`, `pivot` / `pivot_table`
- [ ] Mini-project: Explore a Kaggle CSV dataset end-to-end

---

### NumPy Key Takeaways

| Concept | Syntax / Example | Notes |
| --- | --- | --- |
| Create array | `np.array([1, 2, 3])` | Homogeneous dtype, contiguous memory |
| Shape & dtype | `a.shape`, `a.ndim`, `a.dtype` | Check shapes first when debugging |
| Reshape | `a.reshape(2, 3)` | Total elements must stay equal (`-1` infers dim) |
| Axis rule | `a.sum(axis=0)` | `axis=0` collapses rows (per column); `axis=1` collapses cols (per row) |
| Boolean mask | `a[a > 10]` | Vectorized filtering without Python loops |

**My NumPy Notes:**
- 

---

### Pandas Key Takeaways

| Concept | Syntax / Example | Notes |
| --- | --- | --- |
| Load CSV | `pd.read_csv("file.csv")` | Inspect immediately with `.head()`, `.info()`, `.describe()` |
| Label vs position | `df.loc[row_label, col]` vs `df.iloc[0, 1]` | `loc` is inclusive on slices; `iloc` is exclusive |
| Missing values | `df.isna().sum()`, `df.fillna(...)` | Always check nulls before aggregations/modeling |
| Grouping | `df.groupby("region")["revenue"].agg(["sum", "mean"])` | Core pattern for tabular EDA |
| Merging | `pd.merge(df1, df2, on="id", how="left")` | Like SQL joins (`inner`, `left`, `outer`) |

**My Pandas Notes:**
- 

---

## Week 2 — Data Visualization & EDA (Matplotlib & Seaborn)

### Progress Tracker
- [ ] Line, bar, histogram, scatter, and subplot layouts in Matplotlib
- [ ] Statistical charts in Seaborn (`histplot`, `boxplot`, `heatmap`)
- [ ] 5-step EDA checklist (inspect -> nulls -> IQR outliers -> features -> insights)
- [ ] Complete `02_eda_mini_project.ipynb` and summarize findings
- [ ] Download 1 real Kaggle CSV and run the same 5-step EDA on it

**My Week 2 Notes:**
- 

---

## Week 3 — Machine Learning Foundations (Scikit-Learn)

### Progress Tracker
- [ ] Train/test split & avoiding data leakage with `Pipeline` + `ColumnTransformer`
- [ ] Linear Regression & metrics: MAE, RMSE, $R^2$
- [ ] Logistic Regression & metrics: Confusion Matrix, Precision, Recall, F1
- [ ] Decision Trees & recognizing overfitting vs underfitting (`max_depth`)
- [ ] Random Forests, K-Fold Cross-Validation & `GridSearchCV`
- [ ] Save & reload a trained model with `joblib`

**My Week 3 Notes:**
- 

---

## Week 4 — LLM Engineering & Mini-RAG Capstone

### Progress Tracker
- [ ] Call Ollama (`llama3.2`), Gemini API, and Groq API from Python
- [ ] Prompting: system instructions, temperature, few-shot examples
- [ ] Structured JSON extraction from unstructured text into Pandas
- [ ] Build & test local Mini-RAG over `notes.md` + `README.md` (chunk -> TF-IDF -> cosine similarity -> grounded prompt)
- [ ] Pick and ship 1 Month 1 Capstone project to GitHub

**My Week 4 Notes:**
- 

---

## Daily Study Log

### Day 1
- **Completed**: Set up repo, Python `.venv`, Ollama (`llama3.2`), and Week 1 starter notebooks.
- **Next**: Complete `01_numpy_basics.ipynb` alongside Codebasics NumPy videos 1–3.
- **Questions / Blockers**:
  - 
