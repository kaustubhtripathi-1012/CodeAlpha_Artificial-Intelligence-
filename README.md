# 📚 CodeAlpha Artificial Intelligence Projects

This repository contains **3 Artificial Intelligence projects** completed during the **CodeAlpha AI Internship**.

---

## 🗂️ Project Structure

```
codealpha_Artificial-Intelligence/
├── CodeAlpha_LanguageTranslationTool/
│   └── Translation_app.py
├── CodeAlpha_FAQ Chatbot/
│   └── Chatbot_app.py
├── CodeAlpha_Music Generator/
│   └── musicGenerator_app.py
├── python install_intel.py
├── python test_imports.py
├── requirements.txt
└── README.md
```

---

## 🚀 Projects

### 1. 🌐 Language Translation Tool (`CodeAlpha_LanguageTranslationTool/Translation_app.py`)
- **Features:** Multi-language translation (9 languages), copyable output, and Text-to-Speech audio playback.
- **Tech:** Streamlit, Requests, MyMemory Translation API, gTTS.
- **Run:**
  ```bash
  python -m streamlit run "CodeAlpha_LanguageTranslationTool/Translation_app.py"
  ```python -m streamlit run "CodeAlpha_Music Generator\musicGenerator_app.py"
- **Screenshot:**

  ![AI Language Translation Tool](CodeAlpha_LanguageTranslationTool/image.png)

### 2. 🤖 FAQ Chatbot (`CodeAlpha_FAQ Chatbot/Chatbot_app.py`)
- **Features:** CodeAlpha internship Q&A with NLTK text preprocessing (tokenization, stopword removal, lemmatization), TF-IDF + cosine similarity matching, quick-suggestion sidebar, and match confidence display.
- **Tech:** Streamlit, NLTK, Scikit-learn, NumPy.
- **Run:**
  ```bash
  python -m streamlit run "CodeAlpha_FAQ Chatbot/Chatbot_app.py"
  ```
- **Screenshot:**

  ![CodeAlpha FAQ Assistant](CodeAlpha_FAQ%20Chatbot/image.png)

### 3. 🎵 Music Generator (`CodeAlpha_Music Generator/musicGenerator_app.py`)
- **Features:** Melody generation using an LSTM neural network or music-theory scales, pitch visualization, and downloadable `.mid` (MIDI) export.
- **Tech:** Streamlit, TensorFlow/Keras, NumPy, MIDIUtil.
- **Run:**
  ```bash
  python -m streamlit run "CodeAlpha_Music Generator/musicGenerator_app.py"
  ```
- **Screenshot:**

  ![AI Music Generator](CodeAlpha_Music%20Generator/image.png)

---

## 🔧 Installation & Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   Or run the helper script (also downloads required NLTK data):
   ```bash
   python "python install_intel.py"
   ```

2. **Verify imports**
   ```bash
   python "python test_imports.py"
   ```

---

## ▶️ Quick Run Commands

```powershell
python -m streamlit run "CodeAlpha_LanguageTranslationTool\Translation_app.py"
python -m streamlit run "CodeAlpha_FAQ Chatbot\Chatbot_app.py"
python -m streamlit run "CodeAlpha_Music Generator\musicGenerator_app.py"
```
