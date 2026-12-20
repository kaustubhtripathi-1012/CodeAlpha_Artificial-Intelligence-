# 🎵 AI Music Generator

An AI-powered melody generator built with Streamlit and TensorFlow/Keras (LSTM), featuring pitch visualization and downloadable MIDI export.

## ✨ Features
- **Two Generation Modes:**
  - **LSTM Neural Network:** Trains an LSTM model (`UltraFastMusicGenerator`) on note sequences and generates new melodies.
  - **Music Theory Scale:** Generates melodies in C Major, A Minor, or G Major.
- **Customizable Controls:** Adjust melody length (4–32 notes) and tempo (60–180 BPM).
- **Visualization & MIDI Export:** Displays note sequence, pitch line chart, and a `Download MIDI` (`.mid`) button.

## 🛠️ Technologies Used
- **Streamlit** — Interactive UI
- **TensorFlow / Keras** — LSTM neural network
- **NumPy** — Sequence preparation
- **MIDIUtil** — `.mid` file generation

## 🚀 How to Run
```powershell
python -m streamlit run "CodeAlpha_Music Generator\musicGenerator_app.py"
```

## 📸 Screenshot
<p align="center">
  <img src="image.png" width="650" alt="AI Music Generator" />
</p>
