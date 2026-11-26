import json
import subprocess
import re
from pathlib import Path
from PIL import Image, ImageStat

FFMPEG_PATH = r"C:\Users\there\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"

reels = ["Dd99MeNtlIm", "DfXw7sSoYPu", "Dey3OVUkWzO"]

with open("references/analysis_summary.json", "r", encoding="utf-8") as f:
    summary = json.load(f)

for reel_id in reels:
    print(f"\n================ STUDY: {reel_id} ================")
    reel_path = f"references/{reel_id}.mp4"
    
    # 1. Audio loudness and dynamics (EBU R128)
    cmd_lufs = [
        FFMPEG_PATH, "-i", reel_path,
        "-filter_complex", "ebur128=peak=true",
        "-f", "null", "-"
    ]
    res_lufs = subprocess.run(cmd_lufs, capture_output=True, text=True)
    lufs_i = re.findall(r"I:\s+([-\d\.]+)\s+LUFS", res_lufs.stderr)
    lufs_lra = re.findall(r"LRA:\s+([-\d\.]+)\s+LU", res_lufs.stderr)
    true_peak = re.findall(r"Peak:\s+([-\d\.]+)\s+dBFS", res_lufs.stderr)
    
    print(f"Loudness: Integrated {lufs_i[-1] if lufs_i else 'N/A'} LUFS | LRA: {lufs_lra[-1] if lufs_lra else 'N/A'} LU | True Peak: {true_peak[-1] if true_peak else 'N/A'} dBFS")
    
    # 2. Visual analysis from frames
    frames_dir = Path(f"references/frames_{reel_id}")
    hook_frames = sorted(list(frames_dir.glob("hook_*.jpg")))
    body_frames = sorted(list(frames_dir.glob("body_*.jpg")))
    
    # Sample brightness, contrast, color saturation
    brightness_list = []
    rgb_means = []
    for f in body_frames[:15]:
        im = Image.open(f).convert("RGB")
        stat = ImageStat.Stat(im)
        rgb_means.append(stat.mean)
        # Perceived brightness formula
        r, g, b = stat.mean
        lum = 0.299 * r + 0.587 * g + 0.114 * b
        brightness_list.append(lum)
    
    avg_lum = sum(brightness_list) / len(brightness_list) if brightness_list else 0
    print(f"Perceived Luminance (0-255): {avg_lum:.1f}")
    if rgb_means:
        avg_r = sum(m[0] for m in rgb_means) / len(rgb_means)
        avg_g = sum(m[1] for m in rgb_means) / len(rgb_means)
        avg_b = sum(m[2] for m in rgb_means) / len(rgb_means)
        print(f"Mean RGB: R={avg_r:.1f}, G={avg_g:.1f}, B={avg_b:.1f}")
        
    # Check subtitle region (typically lower third: y from 60% to 85%) vs center
    sample_sub_var = []
    for f in hook_frames + body_frames[:6]:
        im = Image.open(f).convert("L")
        w, h = im.size
        # Lower-mid crop where subtitles usually appear: 55% to 80% height, middle 70% width
        crop_box = (int(w * 0.15), int(h * 0.55), int(w * 0.85), int(h * 0.82))
        cropped = im.crop(crop_box)
        stat = ImageStat.Stat(cropped)
        sample_sub_var.append(stat.var[0])
    
    print(f"Subtitle zone contrast variance: avg {sum(sample_sub_var)/len(sample_sub_var):.1f}")
    
    # 3. First 3 seconds analysis from transcript
    transcription = summary.get(reel_id, {}).get("transcription", [])
    first_3s_words = []
    for seg in transcription:
        for w in seg.get("words", []):
            if w["start"] <= 3.2:
                first_3s_words.append(w)
    
    print(f"First 3 seconds word count: {len(first_3s_words)}")
    print(f"First 3 seconds words: {' '.join([w['word'] for w in first_3s_words])}")
    if first_3s_words:
        print(f"Lead-in delay (speech start): {first_3s_words[0]['start']}s")

