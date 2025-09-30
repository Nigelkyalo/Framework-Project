# 📊 CORD-19 Metadata Analysis & Streamlit App

This project provides a simple analysis and interactive visualization of the [CORD-19 research dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).

## 🚀 Project Structure
```
Frameworks_Assignment/
├── cord19_analysis.py   # Data cleaning + analysis + plots
├── cord19_app.py        # Streamlit interactive app
├── requirements.txt     # Python dependencies
└── README.md            # Documentation
```

## ⚙️ Setup Instructions
1. Clone this repository:
   ```bash
   git clone <your-repo-url>.git
   cd Frameworks_Assignment
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Place the `metadata.csv` file from the CORD-19 dataset in this folder.

---

## 📈 Usage

### Run Analysis Script
```bash
python cord19_analysis.py
```
This will generate:
- `papers_per_year.png`
- `top_journals.png`
- `wordcloud.png`
- `source_distribution.png`

### Run Streamlit App
```bash
streamlit run cord19_app.py
```

---

## 🔍 Features
- Data cleaning and exploration of CORD-19 metadata
- Visualizations:
  - Publications per year
  - Top journals
  - Word cloud of paper titles
  - Source distribution
- Interactive Streamlit app with filters and keyword search

---

## ✨ Reflection
Challenges faced:
- Large dataset size (required cleaning and sampling)
- Handling missing values in metadata
- Optimizing visualizations for clarity

Learnings:
- Practical experience with `pandas`, `matplotlib`, `seaborn`, `streamlit`
- Building a reproducible analysis pipeline
- Creating interactive dashboards for data exploration

---
