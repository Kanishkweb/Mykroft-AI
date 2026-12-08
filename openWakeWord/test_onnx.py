# test_onnx.py - Using ONNX models for Windows
from openwakeword.model import Model
import sounddevice as sd
import numpy as np

# Force the use of ONNX models
model = Model(wakeword_models=[], inference_framework='onnx')

print("✅ ONNX Model loaded successfully!")
print(f"🎯 Available wake words: {list(model.models.keys())}")
print("\n🎧 Starting microphone... Speak 'hey mycroft', 'timer', or 'weather'")
print("Press Ctrl+C to stop\n")

def callback(indata, frames, time_info, status):
    audio = indata[:, 0].astype(np.float32)
    pred = model.predict(audio)
    for word, score in pred.items():
        if score > 0.5:
            print(f"🔔 Detected: {word} (score: {score:.3f})")

try:
    with sd.InputStream(callback=callback, channels=1, samplerate=16000, blocksize=1280):
        sd.sleep(1000000)
except KeyboardInterrupt:
    print("\n🛑 Stopped by user")