# wakeword_server.py
import time
import threading
from flask import Flask, jsonify
import numpy as np
import pyaudio
from openwakeword.model import Model
import requests

# =============================
# CONFIGURATION
# =============================
RATE = 16000
CHUNK = 640
WAKEWORD_MODEL = "hey_mycroft"     # your wakeword model
WAKEWORD_THRESHOLD = 0.4            # threshold for detection
COOLDOWN_SECONDS = 2.0              # minimum seconds between triggers
NODEJS_SERVER_URL = "http://localhost:5000/api/wake/"  # Node.js endpoint

# =============================
# INITIALIZE FLASK SERVER
# =============================
app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({"status": "OpenWakeWord server running"})

# =============================
# INITIALIZE MICROPHONE STREAM
# =============================
audio_interface = pyaudio.PyAudio()
mic_stream = audio_interface.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

# =============================
# LOAD OPENWAKEWORD MODEL
# =============================
wakeword_model = Model(
    wakeword_models=[WAKEWORD_MODEL],
    inference_framework="tflite"
)

# =============================
# WAKEWORD LISTENING LOOP
# =============================
last_trigger_time = 0

def listen_loop():
    global last_trigger_time
    print("🎤 Listening for wakeword...")

    while True:
        # Read audio chunk
        audio_data = np.frombuffer(mic_stream.read(CHUNK, exception_on_overflow=False), dtype=np.int16)
        wakeword_model.predict(audio_data)

        # Get current prediction score
        score = wakeword_model.prediction_buffer[WAKEWORD_MODEL][-1]
        current_time = time.time()

        # Trigger only if threshold passed and cooldown elapsed
        if score > WAKEWORD_THRESHOLD and (current_time - last_trigger_time > COOLDOWN_SECONDS):
            last_trigger_time = current_time
            print("🔥 Wakeword detected!")

            # Send POST to Node.js backend
            try:
                requests.post(NODEJS_SERVER_URL, json={"wakeword": True}, timeout=1)
            except requests.exceptions.RequestException as e:
                print("Error sending to Node.js:", e)

# =============================
# START LISTEN LOOP IN BACKGROUND THREAD
# =============================
threading.Thread(target=listen_loop, daemon=True).start()

# =============================
# START FLASK SERVER
# =============================
if __name__ == "__main__":
    app.run(port=4000)
