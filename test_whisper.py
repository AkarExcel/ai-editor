import time
from faster_whisper import WhisperModel

print("Loading WhisperModel (tiny)...")
model = WhisperModel("tiny", device="cpu", compute_type="int8")

print("Transcribing raw/test_speech_5s.wav with word_timestamps=True...")
segments, info = model.transcribe("raw/test_speech_5s.wav", word_timestamps=True)

print(f"Detected language: {info.language} with probability {info.language_probability:.2f}")

for segment in segments:
    print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")
    for word in segment.words:
        print(f"   word: {word.word:<15} [{word.start:.2f}s -> {word.end:.2f}s] (prob: {word.probability:.2f})")

print("faster-whisper transcription successful!")
