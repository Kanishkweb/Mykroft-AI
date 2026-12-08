# Copyright 2022 David Scripka
# Apache License 2.0

import pyaudio
import numpy as np
from openwakeword.model import Model
import time

# =======================
# CONFIGURATION
# =======================
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK = 640                 # Smaller = faster detection
THRESHOLD = 0.4             # Adjust (0.3–0.6)
COOLDOWN_SECONDS = 2        # Prevent multiple triggers

# =======================
# AUDIO STREAM
# =======================
audio = pyaudio.PyAudio()
mic_stream = audio.open(
    format=FORMAT,
    channels=CHANNELS,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

# =======================
# LOAD hey_mycroft MODEL
# =======================
owwModel = Model(
    wakeword_models=["hey_mycroft"],
    inference_framework="tflite"
)

print("\n" + "#" * 60)
print("🎤 Listening for wakeword: 'Hey Mycroft'")
print("#" * 60 + "\n")

last_trigger_time = 0

# =======================
# MAIN LOOP
# =======================
while True:
    # Read microphone
    audio_data = np.frombuffer(
        mic_stream.read(CHUNK, exception_on_overflow=False),
        dtype=np.int16
    )

    # Predict wakeword
    owwModel.predict(audio_data)

    # Get score
    score = owwModel.prediction_buffer["hey_mycroft"][-1]
    current_time = time.time()

    # Wakeword detected
    if score >= THRESHOLD and (current_time - last_trigger_time) > COOLDOWN_SECONDS:
        last_trigger_time = current_time

        print(f"🔥 WAKEWORD DETECTED | Score: {score:.3f}")
        print("👉 Ready for command...\n")

        # ---------------------------------
        # NEXT STEP PLACEHOLDER
        # ---------------------------------
        # Start speech recognition here
        # play beep
        # call LLM
        # ---------------------------------
