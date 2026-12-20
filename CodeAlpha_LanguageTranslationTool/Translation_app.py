# translation_app.py
import streamlit as st
import requests
from gtts import gTTS
import io
import base64

st.set_page_config(page_title="AI Translator", page_icon="🌐")

st.title("🌐 AI Language Translation Tool")
st.markdown("---")

# Language options
languages = {
    'English': 'en', 'Hindi': 'hi', 'Spanish': 'es',
    'French': 'fr', 'German': 'de', 'Japanese': 'ja',
    'Chinese': 'zh', 'Russian': 'ru', 'Arabic': 'ar'
}

# Layout using columns
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("From:", languages.keys(), index=0)

with col2:
    target_lang = st.selectbox("To:", languages.keys(), index=1)

# Text input
text = st.text_area("Enter text:", height=150)

if st.button("Translate", type="primary"):
    if text:
        with st.spinner("Translating..."):
            # Translation API call
            url = "https://api.mymemory.translated.net/get"
            params = {
                'q': text,
                'langpair': f'{languages[source_lang]}|{languages[target_lang]}'
            }

            try:
                response = requests.get(url, params=params, timeout=15)
                response.raise_for_status()
                data = response.json()
                translated = (data.get('responseData', {}).get('translatedText') or '').strip()

                # Fallback to non-empty matches if primary translatedText is blank
                if not translated:
                    for m in data.get('matches', []):
                        candidate = (m.get('translation') or '').strip()
                        if candidate:
                            translated = candidate
                            break

                if not translated:
                    st.warning("No translation was returned for that input. Please try rephrasing.")
                else:
                    # Display result
                    st.success("Translation complete!")

                    col3, col4 = st.columns(2)
                    with col3:
                        st.info(f"**{source_lang}:**")
                        st.write(text)
                    with col4:
                        st.info(f"**{target_lang}:**")
                        st.write(translated)

                    # Copy button (Streamlit has built-in)
                    st.code(translated, language="text")

                    # Text-to-Speech audio
                    try:
                        tts = gTTS(text=translated, lang=languages[target_lang])
                        audio_fp = io.BytesIO()
                        tts.write_to_fp(audio_fp)
                        audio_fp.seek(0)
                        st.subheader("🔊 Listen")
                        st.audio(audio_fp, format="audio/mp3")
                    except Exception as tts_err:
                        st.warning(f"Audio unavailable for {target_lang}: {tts_err}")
            except Exception as e:
                st.error(f"Translation failed: {e}")
    else:
        st.warning("Please enter text to translate")