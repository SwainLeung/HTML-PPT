#!/usr/bin/env python3
"""
抖音竖屏PPT多图生成器 — HTML 转 PNG 批量导出
Strategy: screenshot full page with Chrome headless, crop with PIL
Usage: python html_to_png.py <input.html> [output_dir] [--scale N]
"""

import subprocess
import sys
import os
import re
from pathlib import Path

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

BROWSER = CHROME if os.path.exists(CHROME) else EDGE
if not os.path.exists(BROWSER):
    print("ERROR: No Chrome or Edge found.")
    sys.exit(1)


def count_slides(html_path):
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    return len(re.findall(r'class="slide theme-', content))


def main():
    if len(sys.argv) < 2:
        print("Usage: python html_to_png.py <input.html> [output_dir] [--scale N]")
        sys.exit(1)

    html_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "."
    scale = 2
    if "--scale" in sys.argv:
        idx = sys.argv.index("--scale")
        scale = int(sys.argv[idx + 1])

    if not os.path.exists(html_path):
        print(f"Error: {html_path} not found")
        sys.exit(1)

    total_slides = count_slides(html_path)
    abs_output = os.path.abspath(output_dir)
    os.makedirs(abs_output, exist_ok=True)
    
    print(f"Input: {os.path.abspath(html_path)}")
    print(f"Output: {abs_output}")
    print(f"Scale: {scale}x")
    print(f"Slides: {total_slides}")
    print()

    file_url = Path(os.path.abspath(html_path)).as_uri()
    
    SLIDE_W_CSS = 540
    SLIDE_H_CSS = 960
    FULL_W = int(SLIDE_W_CSS * scale)
    FULL_H = int(SLIDE_H_CSS * scale * total_slides)
    
    full_output = os.path.join(abs_output, "douyin_full.png").replace("\\", "/")
    
    print(f"Step 1: Full-page screenshot ({FULL_W}x{FULL_H}px)...")
    
    # Use absolute path with forward slashes for Chrome
    cmd = [
        BROWSER,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--window-size={FULL_W},{FULL_H}",
        f"--device-scale-factor={scale}",
        f"--screenshot={full_output}",
        file_url,
    ]
    
    print(f"Command: {' '.join(cmd[:4])} ...")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        print("Chrome TIMED OUT. Trying scale=1...")
        scale = 1
        FULL_W = int(SLIDE_W_CSS * scale)
        FULL_H = int(SLIDE_H_CSS * scale * total_slides)
        full_output = os.path.join(abs_output, "douyin_full_s1.png").replace("\\", "/")
        
        cmd = [
            BROWSER,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--window-size={FULL_W},{FULL_H}",
            f"--device-scale-factor={scale}",
            f"--screenshot={full_output}",
            file_url,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    
    if not os.path.exists(full_output):
        print(f"FAILED: Output not created")
        print(f"stderr tail: {result.stderr[-500:] if result.stderr else 'none'}")
        sys.exit(1)
    
    full_size = os.path.getsize(full_output)
    print(f"Full page saved: {full_output} ({full_size:,} bytes)")
    
    # Step 2: Crop
    from PIL import Image
    
    print(f"\nStep 2: Cropping {total_slides} slides...")
    print("-" * 50)
    
    img = Image.open(full_output)
    img_w, img_h = img.size
    print(f"Full image: {img_w}x{img_h}px")
    
    crop_w = img_w
    crop_h = img_h // total_slides
    print(f"Each slide: {crop_w}x{crop_h}px")
    print()
    
    for i in range(total_slides):
        slide_num = i + 1
        y_start = i * crop_h
        y_end = (i + 1) * crop_h
        
        cropped = img.crop((0, y_start, crop_w, y_end))
        out_path = os.path.join(abs_output, f"douyin_{slide_num:02d}.png")
        cropped.save(out_path, "PNG")
        
        size = os.path.getsize(out_path)
        status = "OK" if size > 1000 else "SMALL"
        print(f"  {slide_num:02d}: {status} ({size:,}b, {cropped.size[0]}x{cropped.size[1]})")
    
    print()
    print("-" * 50)
    print(f"Done! {total_slides} PNG files in {abs_output}/")


if __name__ == "__main__":
    main()
