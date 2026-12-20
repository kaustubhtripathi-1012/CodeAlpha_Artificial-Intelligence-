# 🌐 AI Language Translation Tool

A Streamlit-based language translation app that translates text across 9 languages using the MyMemory Translation API, with one-click copy and Text-to-Speech (TTS) audio playback.

## ✨ Features
- **Multi-Language Support:** English, Hindi, Spanish, French, German, Japanese, Chinese, Russian, and Arabic.
- **Reliable Translation:** Queries the MyMemory Translation API with automatic fallback to non-empty translation matches.
- **Copy & Listen:** Built-in copyable code block and `gTTS` audio playback (`st.audio`).

## 🛠️ Technologies Used
- **Streamlit** — Web UI
- **Requests** — MyMemory API calls
- **gTTS** — Text-to-Speech audio generation

## 🚀 How to Run
```powershell
python -m streamlit run "CodeAlpha_LanguageTranslationTool\Translation_app.py"
```

## 📸 Screenshot
<p align="center">
  <img src="image.png" width="650" alt="AI Language Translation Tool" />
</p>
