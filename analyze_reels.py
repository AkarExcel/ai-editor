import os
import sys
import json
import subprocess
import re
from pathlib import Path
from faster_whisper import WhisperModel

FFMPEG_PATH = r"C:\Users\there\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
FFPROBE_PATH = r"C:\Users\there\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffprobe.exe"

reels = [
    "references/Dd99MeNtlIm.mp4",
    "references/DfXw7sSoYPu.mp4",
    "references/Dey3OVUkWzO.mp4"
]

results = {}

print("Initializing WhisperModel (base)...")
whisper_model = WhisperModel("base", device="cpu", compute_type="int8")

for reel in reels:
    reel_path = Path(reel)
    if not reel_path.exists():
        print(f"File not found: {reel}")
        continue
    
    reel_id = reel_path.stem
    print(f"\n================ Analyzing {reel_id} ================")
    
    # 1. FFprobe metadata
    cmd_probe = [
        FFPROBE_PATH, "-v", "error",
        "-show_entries", "format=duration,size,bit_rate:stream=width,height,r_frame_rate,codec_name",
        "-of", "json", str(reel_path)
    ]
    res_probe = subprocess.run(cmd_probe, capture_output=True, text=True)
    probe_data = json.loads(res_probe.stdout) if res_probe.stdout else {}
    
    # 2. Extract frames for visual analysis
    frames_dir = Path(f"references/frames_{reel_id}")
    frames_dir.mkdir(parents=True, exist_ok=True)
    
    # Extract first 3 seconds at 2 fps (0s, 0.5s, 1.0s, 1.5s, 2.0s, 2.5s, 3.0s)
    cmd_extract_hook = [
        FFMPEG_PATH, "-y", "-ss", "0", "-t", "3.2",
        "-i", str(reel_path),
        "-vf", "fps=2",
        str(frames_dir / "hook_%02d.jpg")
    ]
    subprocess.run(cmd_extract_hook, capture_output=True)
    
    # Extract 1 frame per 2 seconds throughout whole video
    cmd_extract_body = [
        FFMPEG_PATH, "-y",
        "-i", str(reel_path),
        "-vf", "fps=0.5",
        str(frames_dir / "body_%03d.jpg")
    ]
    subprocess.run(cmd_extract_body, capture_output=True)
    
    # 3. Scene cuts detection
    cmd_scenes = [
        FFMPEG_PATH, "-i", str(reel_path),
        "-filter:v", "select='gt(scene,0.25)',showinfo",
        "-f", "null", "-"
    ]
    res_scenes = subprocess.run(cmd_scenes, capture_output=True, text=True)
    scene_matches = re.findall(r"pts_time:([0-9\.]+)", res_scenes.stderr)
    scene_cuts = sorted(list(set([float(x) for x in scene_matches])))
    
    # 4. Silence detection
    cmd_silence = [
        FFMPEG_PATH, "-i", str(reel_path),
        "-af", "silencedetect=noise=-30dB:d=0.15",
        "-f", "null", "-"
    ]
    res_silence = subprocess.run(cmd_silence, capture_output=True, text=True)
    silence_starts = [float(x) for x in re.findall(r"silence_start: ([0-9\.]+)", res_silence.stderr)]
    silence_ends = [float(x) for x in re.findall(r"silence_end: ([0-9\.]+)", res_silence.stderr)]
    silence_durations = [float(x) for x in re.findall(r"silence_duration: ([0-9\.]+)", res_silence.stderr)]
    
    # 5. Whisper transcription with word timestamps
    segments, info = whisper_model.transcribe(str(reel_path), word_timestamps=True)
    transcription = []
    total_words = 0
    word_gaps = []
    prev_word_end = None
    
    for seg in segments:
        seg_data = {
            "start": seg.start,
            "end": seg.end,
            "text": seg.text.strip(),
            "words": []
        }
        for w in seg.words:
            total_words += 1
            if prev_word_end is not None:
                gap = w.start - prev_word_end
                if gap > 0:
                    word_gaps.append(gap)
            prev_word_end = w.end
            seg_data["words"].append({
                "word": w.word.strip(),
                "start": round(w.start, 2),
                "end": round(w.end, 2),
                "duration": round(w.end - w.start, 2)
            })
        transcription.append(seg_data)
    
    duration = float(probe_data.get("format", {}).get("duration", 0))
    wpm = (total_words / (duration / 60.0)) if duration > 0 else 0
    
    # Calculate shot lengths
    shot_lengths = []
    if scene_cuts:
        prev = 0.0
        for cut in scene_cuts:
            shot_lengths.append(round(cut - prev, 2))
            prev = cut
        if duration > prev:
            shot_lengths.append(round(duration - prev, 2))
    elif duration > 0:
        shot_lengths.append(round(duration, 2))
    
    avg_shot_length = round(sum(shot_lengths) / len(shot_lengths), 2) if shot_lengths else 0
    avg_word_gap = round(sum(word_gaps) / len(word_gaps), 3) if word_gaps else 0
    max_word_gap = round(max(word_gaps), 3) if word_gaps else 0
    
    results[reel_id] = {
        "probe": probe_data,
        "duration": duration,
        "scene_cuts_count": len(scene_cuts),
        "scene_cuts_timestamps": scene_cuts,
        "shot_lengths": shot_lengths,
        "avg_shot_length": avg_shot_length,
        "silence_events_count": len(silence_durations),
        "silence_durations": silence_durations,
        "total_words": total_words,
        "wpm": round(wpm, 1),
        "avg_word_gap_seconds": avg_word_gap,
        "max_word_gap_seconds": max_word_gap,
        "transcription": transcription
    }
    
    print(f"Duration: {duration:.2f}s | Total Words: {total_words} | WPM: {wpm:.1f}")
    print(f"Scene cuts detected: {len(scene_cuts)} | Avg shot length: {avg_shot_length}s")
    print(f"Avg pause between words: {avg_word_gap}s | Max pause: {max_word_gap}s")

with open("references/analysis_summary.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("\nAnalysis complete! Saved to references/analysis_summary.json")
