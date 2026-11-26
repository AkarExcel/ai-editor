import os
import glob
from pathlib import Path
from PIL import Image

def inspect_reel(reel_id):
    print(f"\n--- Frame inspection for {reel_id} ---")
    hook_frames = sorted(glob.glob(f"references/frames_{reel_id}/hook_*.jpg"))
    body_frames = sorted(glob.glob(f"references/frames_{reel_id}/body_*.jpg"))
    print(f"Hook frames: {len(hook_frames)}, Body frames: {len(body_frames)}")
    
    # Check dimensions
    if body_frames:
        im = Image.open(body_frames[0])
        print(f"Frame size: {im.size}")
        
    # Analyze differences between consecutive frames in hook (to detect motion/cuts in the first 3s)
    for i in range(len(hook_frames) - 1):
        im1 = Image.open(hook_frames[i]).convert("L")
        im2 = Image.open(hook_frames[i+1]).convert("L")
        # diff
        from PIL import ImageChops, ImageStat
        diff = ImageChops.difference(im1, im2)
        stat = ImageStat.Stat(diff)
        print(f"Hook diff frame {i} -> {i+1} (at ~{(i+1)*0.5}s): mean pixel delta = {stat.mean[0]:.2f}")

for r in ["Dd99MeNtlIm", "DfXw7sSoYPu", "Dey3OVUkWzO"]:
    inspect_reel(r)
