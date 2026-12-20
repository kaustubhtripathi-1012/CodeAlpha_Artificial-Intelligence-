# 🤖 CodeAlpha FAQ Assistant

An intelligent FAQ chatbot for the CodeAlpha AI Internship using NLTK text preprocessing and TF-IDF cosine similarity.

## ✨ Features
- **NLP Preprocessing:** Tokenization (`word_tokenize`), stopword & punctuation removal, and lemmatization (`WordNetLemmatizer`) via NLTK.
- **Smart FAQ Matching:** TF-IDF vectorization + cosine similarity with match confidence display.
- **Modern Chat UI:** Hero header banner, sidebar Quick Questions buttons, direct Google Drive link to internship tasks & instructions, and Clear Chat control.

## 🛠️ Technologies Used
- **Streamlit** — Chat UI & sidebar controls
- **NLTK** — Tokenization, stopwords, and lemmatization
- **Scikit-learn** — `TfidfVectorizer` & `cosine_similarity`
- **NumPy** — Array operations

## 🚀 How to Run
```powershell
python -m streamlit run "CodeAlpha_FAQ Chatbot\Chatbot_app.py"
```

## 📸 Screenshot
<p align="center">
  <img src="image.png" width="550" alt="CodeAlpha FAQ Assistant" />
</p>
