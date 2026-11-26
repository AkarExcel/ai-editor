import os
import glob
from PIL import Image, ImageStat
import numpy as np

def detect_visual_features(reel_id):
    print(f"\n================ VISUAL ANALYSIS: {reel_id} ================")
    frames = sorted(glob.glob(f"references/frames_{reel_id}/*.jpg"))
    
    # Subtitle detection: look for high-contrast text regions in lower half and center
    # Also look for colored text (yellow, green, cyan) vs pure white
    colors_detected = []
    
    for idx, f in enumerate(frames[:10]):
        im = Image.open(f).convert("RGB")
        arr = np.array(im)
        h, w, _ = arr.shape
        
        # Lower third region (y: 60% to 85%)
        lower_third = arr[int(h*0.6):int(h*0.85), int(w*0.1):int(w*0.9)]
        
        # Center region (y: 40% to 60%)
        center = arr[int(h*0.4):int(h*0.6), int(w*0.1):int(w*0.9)]
        
        # Upper third region (y: 10% to 35%)
        upper = arr[int(h*0.1):int(h*0.35), int(w*0.1):int(w*0.9)]
        
        # Check for bright text pixels (> 220 in all channels -> white text)
        white_pixels_lt = np.sum((lower_third[:,:,0] > 220) & (lower_third[:,:,1] > 220) & (lower_third[:,:,2] > 220))
        white_pixels_c = np.sum((center[:,:,0] > 220) & (center[:,:,1] > 220) & (center[:,:,2] > 220))
        white_pixels_u = np.sum((upper[:,:,0] > 220) & (upper[:,:,1] > 220) & (upper[:,:,2] > 220))
        
        # Check for yellow highlight text (R > 200, G > 180, B < 80)
        yellow_pixels_lt = np.sum((lower_third[:,:,0] > 200) & (lower_third[:,:,1] > 180) & (lower_third[:,:,2] < 80))
        yellow_pixels_c = np.sum((center[:,:,0] > 200) & (center[:,:,1] > 180) & (center[:,:,2] < 80))
        
        # Check for cyan / neon green highlight
        green_pixels_c = np.sum((center[:,:,1] > 200) & (center[:,:,0] < 120) & (center[:,:,2] < 120))
        
        print(f"Frame {os.path.basename(f)}: White Pixels [Upper: {white_pixels_u}, Center: {white_pixels_c}, Lower: {white_pixels_lt}] | Yellow [Center: {yellow_pixels_c}, Lower: {yellow_pixels_lt}]")

for r in ["Dd99MeNtlIm", "DfXw7sSoYPu", "Dey3OVUkWzO"]:
    detect_visual_features(r)
