# 📦 Amazon Reviews — Sentiment Analysis Dashboard

A complete NLP + Data Analysis project. No external libraries needed beyond standard Python.

## 🚀 How to Run (literally 2 steps)

### Step 1 — Open terminal in this folder
```
cd amazon_sentiment
```

### Step 2 — Run the script
```
python analyze.py
```

That's it! The dashboard opens automatically in your browser. ✅

---

## 📁 Files
```
amazon_sentiment/
├── analyze.py       ← Main Python script (analysis happens here)
├── dashboard.html   ← Beautiful visual dashboard
├── data.json        ← Generated after running analyze.py
└── README.md        ← This file
```

---

## 🔍 What it does
- Analyzes **150 Amazon product reviews** across 5 categories
- Classifies each review as **Positive / Neutral / Negative**
- Shows **monthly sentiment trends**
- Breaks down **sentiment by category** (Electronics, Home, Books, Health, Clothing)
- Displays a **keyword frequency cloud**
- Shows **sample review cards** with filter by sentiment

---

## 🛠️ Tech Used
- **Python** (standard library only — no pip installs needed!)
- **Chart.js** (loaded from CDN in browser)
- **HTML + CSS + JS** for the dashboard

---

## 💡 Want to extend it?
- Replace the `REVIEWS` list in `analyze.py` with a real CSV dataset
- Add `pip install textblob` for more accurate ML-based sentiment scoring
- Add `pip install pandas` for deeper data analysis
