import os
import librosa
import soundfile as sf
import noisereduce as nr
import streamlit as st
from spleeter.separator import Separator

st.title(" Voice Removal & Vocal Cleaner")
st.write("Upload an audio file to separate vocals and background, then clean the vocals.")

uploaded_file = st.file_uploader("Upload an audio file (mp3, wav, etc.)", type=["mp3", "wav", "m4a", "flac"])

if uploaded_file is not None:
    INPUT_FILE = uploaded_file.name
    with open(INPUT_FILE, "wb") as f:
        f.write(uploaded_file.read())

    OUTPUT_DIR = "output"
    VOCALS_FILE = os.path.join(OUTPUT_DIR, "vocals_clean.wav")

    st.info(" Separating vocals and background...")
    separator = Separator("spleeter:2stems")
    separator.separate_to_file(INPUT_FILE, OUTPUT_DIR)

    vocals_path = os.path.join(
        OUTPUT_DIR,
        os.path.splitext(os.path.basename(INPUT_FILE))[0],
        "vocals.wav"
    )

    if os.path.exists(vocals_path):
        st.info(" Loading vocals...")
        y, sr = librosa.load(vocals_path, sr=None)

        st.info(" Reducing background noise...")
        y_reduced = nr.reduce_noise(y=y, sr=sr)

        st.success(" Vocals cleaned successfully!")

        sf.write(VOCALS_FILE, y_reduced, sr)

        st.audio(VOCALS_FILE, format="audio/wav")
        with open(VOCALS_FILE, "rb") as f:
            st.download_button("⬇ Download Clean Vocals", f, file_name="vocals_clean.wav")
    else:
        st.error(" Could not find vocals.wav from Spleeter output.")
