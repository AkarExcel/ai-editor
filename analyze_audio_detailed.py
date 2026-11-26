import json
import subprocess
import re
import numpy as np
import av

def analyze_audio_track(reel_id):
    print(f"\n================ AUDIO TRACK: {reel_id} ================")
    path = f"references/{reel_id}.mp4"
    container = av.open(path)
    audio_stream = next(s for s in container.streams if s.type == 'audio')
    
    # Read audio samples
    samples = []
    sample_rate = audio_stream.rate
    for frame in container.decode(audio_stream):
        arr = frame.to_ndarray()
        if arr.ndim > 1:
            arr = np.mean(arr, axis=0) # convert to mono
        samples.append(arr)
    
    full_audio = np.concatenate(samples).astype(np.float32)
    max_val = np.max(np.abs(full_audio))
    if max_val > 0:
        full_audio /= max_val
        
    rms = np.sqrt(np.mean(full_audio**2))
    rms_db = 20 * np.log10(rms + 1e-9)
    print(f"Sample Rate: {sample_rate}Hz, Total Length: {len(full_audio)/sample_rate:.2f}s, Overall RMS: {rms_db:.2f} dB")
    
    # Analyze loudness in silent vs speech segments
    with open("references/analysis_summary.json", "r", encoding="utf-8") as f:
        summary = json.load(f)
    
    transcription = summary.get(reel_id, {}).get("transcription", [])
    # Find gaps > 0.3s
    speech_intervals = []
    for seg in transcription:
        for w in seg.get("words", []):
            speech_intervals.append((w["start"], w["end"]))
            
    # Sample non-speech audio (music floor)
    non_speech_samples = []
    speech_samples = []
    for t_sec in np.arange(0, len(full_audio)/sample_rate - 0.1, 0.1):
        idx = int(t_sec * sample_rate)
        chunk = full_audio[idx:idx+int(0.1*sample_rate)]
        is_speech = any(st <= t_sec <= en for st, en in speech_intervals)
        if is_speech:
            speech_samples.extend(chunk)
        else:
            non_speech_samples.extend(chunk)
            
    if speech_samples:
        s_rms = np.sqrt(np.mean(np.array(speech_samples)**2))
        s_db = 20 * np.log10(s_rms + 1e-9)
    else:
        s_db = -99
        
    if non_speech_samples:
        ns_rms = np.sqrt(np.mean(np.array(non_speech_samples)**2))
        ns_db = 20 * np.log10(ns_rms + 1e-9)
    else:
        ns_db = -99
        
    print(f"Speech RMS: {s_db:.2f} dB | Music/Ambience Floor RMS: {ns_db:.2f} dB | Ducking delta: {s_db - ns_db:.2f} dB")

for r in ["Dd99MeNtlIm", "DfXw7sSoYPu", "Dey3OVUkWzO"]:
    analyze_audio_track(r)
