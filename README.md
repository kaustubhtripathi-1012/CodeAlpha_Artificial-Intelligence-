# 📚 CodeAlpha Artificial Intelligence Projects

This repository contains **3 Artificial Intelligence projects** completed during the **CodeAlpha AI Internship**.

---

## 🗂️ Project Structure

```
codealpha_Artificial-Intelligence/
├── CodeAlpha_LanguageTranslationTool/
│   ├── Translation_app.py
│   ├── README.md
│   └── image.png
├── CodeAlpha_FAQ Chatbot/
│   ├── Chatbot_app.py
│   ├── README.md
│   └── image.png
├── CodeAlpha_Music Generator/
│   ├── musicGenerator_app.py
│   ├── README.md
│   └── image.png
├── python install_intel.py
├── python test_imports.py
├── requirements.txt
└── README.md
```

---

## 🌐 1. Language Translation Tool
> 📄 Detailed docs: [CodeAlpha_LanguageTranslationTool/README.md](CodeAlpha_LanguageTranslationTool/README.md)

- **Features:** Multi-language translation (9 languages), copyable output, and Text-to-Speech audio playback.
- **Tech:** Streamlit, Requests, MyMemory Translation API, gTTS.
- **Run:**
  ```powershell
  python -m streamlit run "CodeAlpha_LanguageTranslationTool\Translation_app.py"
  ```

<p align="center">
  <img src="CodeAlpha_LanguageTranslationTool/image.png" width="650" alt="AI Language Translation Tool" />
</p>

---

## 🤖 2. FAQ Chatbot
> 📄 Detailed docs: [CodeAlpha_FAQ Chatbot/README.md](CodeAlpha_FAQ%20Chatbot/README.md)

- **Features:** CodeAlpha internship Q&A with NLTK preprocessing (tokenization, stopword removal, lemmatization), TF-IDF + cosine similarity matching, quick-suggestion sidebar, and match confidence display.
- **Tech:** Streamlit, NLTK, Scikit-learn, NumPy.
- **Run:**
  ```powershell
  python -m streamlit run "CodeAlpha_FAQ Chatbot\Chatbot_app.py"
  ```

<p align="center">
  <img src="CodeAlpha_FAQ%20Chatbot/image.png" width="650" alt="CodeAlpha FAQ Assistant" />
</p>

---

## 🎵 3. Music Generator
> 📄 Detailed docs: [CodeAlpha_Music Generator/README.md](CodeAlpha_Music%20Generator/README.md)

- **Features:** Melody generation using an LSTM neural network or music-theory scales, pitch visualization, and downloadable `.mid` (MIDI) export.
- **Tech:** Streamlit, TensorFlow/Keras, NumPy, MIDIUtil.
- **Run:**
  ```powershell
  python -m streamlit run "CodeAlpha_Music Generator\musicGenerator_app.py"
  ```

<p align="center">
  <img src="CodeAlpha_Music%20Generator/image.png" width="650" alt="AI Music Generator" />
</p>

---

## 🔧 Installation & Setup

1. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```
   Or run the helper script (also downloads required NLTK data):
   ```powershell
   python "python install_intel.py"
   ```

2. **Verify imports**
   ```powershell
   python "python test_imports.py"
   ```

---

## ▶️ Quick Run Commands

```powershell
python -m streamlit run "CodeAlpha_LanguageTranslationTool\Translation_app.py"
python -m streamlit run "CodeAlpha_FAQ Chatbot\Chatbot_app.py"
python -m streamlit run "CodeAlpha_Music Generator\musicGenerator_app.py"
```

---

## 📞 CodeAlpha Contact
- **Website:** [www.codealpha.tech](https://www.codealpha.tech)
- **Email:** services@codealpha.tech
