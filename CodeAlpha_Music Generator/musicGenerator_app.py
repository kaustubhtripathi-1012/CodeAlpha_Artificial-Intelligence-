# musicGenerator_app.py
import io
import random
import streamlit as st
import numpy as np
from midiutil import MIDIFile

st.set_page_config(page_title="Music Generator", page_icon="🎵")

st.title("🎵 AI Music Generator")
st.markdown("---")

NOTES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
SCALES = {
    'C Major': [0, 2, 4, 5, 7, 9, 11],
    'A Minor': [9, 11, 0, 2, 3, 5, 7],
    'G Major': [7, 9, 11, 0, 2, 4, 5],
}


class UltraFastMusicGenerator:
    """Tiny LSTM melody generator trained on synthetic C-major patterns."""

    def __init__(self):
        self.create_toy_dataset()
        self.build_model()

    def create_toy_dataset(self):
        self.notes = [
            'C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5',
            'C4', 'E4', 'G4', 'C5', 'E4', 'G4', 'C4',
            'G4', 'B4', 'D5', 'G5', 'B4', 'D5', 'G4',
            'C4', 'F4', 'A4', 'C5', 'F4', 'A4', 'C4',
        ] * 5
        self.unique_notes = sorted(set(self.notes))
        self.note_to_int = {n: i for i, n in enumerate(self.unique_notes)}
        self.int_to_note = {i: n for i, n in enumerate(self.unique_notes)}
        self.n_vocab = len(self.unique_notes)

    def build_model(self):
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import LSTM, Dense, Input

        self.model = Sequential([
            Input(shape=(10, 1)),
            LSTM(32),
            Dense(16, activation='relu'),
            Dense(self.n_vocab, activation='softmax'),
        ])
        self.model.compile(
            loss='sparse_categorical_crossentropy',
            optimizer='adam',
            metrics=['accuracy'],
        )

    def prepare_data(self):
        X, y = [], []
        seq_length = 10
        for i in range(len(self.notes) - seq_length):
            X.append([self.note_to_int[n] for n in self.notes[i:i + seq_length]])
            y.append(self.note_to_int[self.notes[i + seq_length]])
        return np.array(X).reshape(len(X), seq_length, 1), np.array(y)

    def train(self, epochs=15):
        X, y = self.prepare_data()
        return self.model.fit(X, y, epochs=epochs, verbose=0)

    def generate(self, length=12):
        pattern = [self.note_to_int[n] for n in self.notes[:10]]
        generated = []
        for _ in range(length):
            x = np.array(pattern[-10:]).reshape(1, 10, 1)
            pred = self.model.predict(x, verbose=0)[0]
            if np.random.random() < 0.7:
                idx = int(np.argmax(pred))
            else:
                idx = int(np.random.randint(0, self.n_vocab))
            generated.append(self.int_to_note[idx])
            pattern.append(idx)
        return generated


@st.cache_resource
def get_trained_generator():
    gen = UltraFastMusicGenerator()
    gen.train(epochs=15)
    return gen


def generate_scale_melody(scale_name, length):
    scale_notes = SCALES[scale_name]
    melody = []
    for _ in range(length):
        note_idx = random.choice(scale_notes)
        octave = 4 if random.random() < 0.8 else 5
        melody.append(f"{NOTES[note_idx % 12]}{octave}")
    return melody


def build_midi_bytes(melody, tempo):
    midi = MIDIFile(1)
    midi.addTempo(0, 0, tempo)
    for i, note_str in enumerate(melody):
        note_name = note_str[:-1]
        octave = int(note_str[-1])
        pitch = 12 * (octave + 1) + NOTES.index(note_name)
        midi.addNote(0, 0, pitch, i, 1, 100)
    buf = io.BytesIO()
    midi.writeFile(buf)
    buf.seek(0)
    return buf.getvalue()


with st.sidebar:
    st.header("Settings")
    mode = st.radio("Generation Mode", ["LSTM Neural Network", "Music Theory Scale"])
    scale = st.selectbox("Scale (for Scale mode)", list(SCALES.keys()))
    length = st.slider("Melody Length", 4, 32, 12)
    tempo = st.slider("Tempo (BPM)", 60, 180, 120)
    generate = st.button("Generate Melody", type="primary", use_container_width=True)

if generate:
    if mode == "LSTM Neural Network":
        with st.spinner("Training LSTM & generating melody (first run takes ~15s)..."):
            generator = get_trained_generator()
            melody = generator.generate(length=length)
    else:
        melody = generate_scale_melody(scale, length)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Generated Melody")
        st.code(" → ".join(melody))
        st.subheader("Note Sequence")
        for i, note in enumerate(melody):
            st.text(f"Note {i + 1}: {note}")

    with col2:
        st.subheader("Visualization")
        chart_data = [
            NOTES.index(note[:-1]) + (int(note[-1]) * 12)
            for note in melody
        ]
        st.line_chart(chart_data)

        midi_bytes = build_midi_bytes(melody, tempo)
        st.download_button(
            label="⬇️ Download MIDI",
            data=midi_bytes,
            file_name="melody.mid",
            mime="audio/midi",
            use_container_width=True,
        )
else:
    st.info("Configure settings in the sidebar and click **Generate Melody**.")
