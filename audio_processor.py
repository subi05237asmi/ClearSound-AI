
import io
import time

import librosa
import noisereduce as nr
import numpy as np
import soundfile as sf


def process_audio(audio_bytes, noise_strength=0.8):

    start_time = time.time()

    # Load audio
    audio, sample_rate = librosa.load(
        io.BytesIO(audio_bytes),
        sr=None,
        mono=True
    )

    if len(audio) == 0:
        raise ValueError("Uploaded audio is empty.")

    # Validate noise reduction strength
    noise_strength = float(
        np.clip(noise_strength, 0.0, 1.0)
    )

    # Apply noise reduction
    cleaned_audio = nr.reduce_noise(
        y=audio,
        sr=sample_rate,
        prop_decrease=noise_strength
    )

    # Save cleaned audio in memory
    output = io.BytesIO()

    sf.write(
        output,
        cleaned_audio,
        sample_rate,
        format="WAV"
    )

    output.seek(0)

    processing_time = time.time() - start_time

    # Calculate audio measurements
    original_rms = float(
        np.sqrt(np.mean(audio ** 2))
    )

    cleaned_rms = float(
        np.sqrt(np.mean(cleaned_audio ** 2))
    )

    duration = len(audio) / sample_rate

    return {
        "original_audio": audio,
        "audio": cleaned_audio,
        "sample_rate": sample_rate,
        "wav_bytes": output.getvalue(),
        "duration": duration,
        "processing_time": processing_time,
        "original_rms": original_rms,
        "cleaned_rms": cleaned_rms
    }
