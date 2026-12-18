import streamlit as st
from gtts import gTTS
from io import BytesIO

st.set_page_config(page_title="Text to Voice", page_icon="🔊")

st.title("Text to Voice Converter")

text = st.text_area("Enter your text")

if st.button("Convert to Speech"):
    if text:
        audio = BytesIO()
        tts = gTTS(text=text, lang="en")
        tts.write_to_fp(audio)
        audio.seek(0)

        st.audio(audio, format="audio/mp3")
        st.success("Audio generated successfully!")
    else:
        st.warning("Please enter some text.")