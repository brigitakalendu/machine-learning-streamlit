import os
import math
import wave
import struct
import pandas as pd
import streamlit as st

st.title("st.audio - Wholesale Customer B2B")

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)

candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

audio_path = os.path.join(base_dir, "notifikasi_b2b.wav")

if not os.path.exists(audio_path):
    sample_rate = 22050
    duration = 1.5
    freq = 440.0
    n_samples = int(sample_rate * duration)
    with wave.open(audio_path, "w") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        for i in range(n_samples):
            value = int(16000 * math.sin(2 * math.pi * freq * (i / sample_rate)))
            wav_file.writeframes(struct.pack("<h", value))

st.subheader("1. Pemutar Audio Notifikasi Evaluasi B2B")
st.audio(audio_path, format="audio/wav")

if csv_path is not None:
    st.subheader("2. Pratinjau Dataset B2B")
    df = pd.read_csv(csv_path)
    st.dataframe(df.head(5), width="stretch")