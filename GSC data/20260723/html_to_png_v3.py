#!/usr/bin/env python3
"""
抖音竖屏PPT多图生成器 — HTML 转 PNG 批量导出 (v3)
Strategy: Batch screenshot — split slides into groups to avoid Chrome viewport limits.
Each batch screenshots a subset, then crops individual slides.
Usage: python html_to_png_v3.py <input.html> [output_dir] [--scale 2] [--batch 5]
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


def screenshot_batch(html_path, start_slide, end_slide, output_path, scale=2):
    """Screenshot a batch of slides (start_slide to end_slide, 0-indexed)."""
    SLIDE_W_CSS = 540
    SLIDE_H_CSS = 960
    num_slides = end_slide - start_slide + 1
    
    W = int(SLIDE_W_CSS * scale)
    H = int(SLIDE_H_CSS * scale * num_slides)
    
    file_url = Path(os.path.abspath(html_path)).as_uri()
    abs_output = os.path.abspath(output_path).replace("\\", "/")
    
    cmd = [
        BROWSER,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--window-size={W},{H}",
        f"--device-scale-factor={scale}",
        f"--screenshot={abs_output}",
        file_url,
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return os.path.exists(abs_output) and os.path.getsize(abs_output) > 1000
    except subprocess.TimeoutExpired:
        return False


def crop_batch(full_path, output_dir, start_slide, slide_count, scale=2):
    """Crop individual slides from a batch screenshot."""
    from PIL import Image
    
    img = Image.open(full_path)
    img_w, img_h = img.size
    
    crop_w = img_w
    crop_h = img_h // slide_count
    
    results = []
    for i in range(slide_count):
        slide_num = start_slide + i + 1
        y_start = i * crop_h
        y_end = (i + 1) * crop_h
        
        cropped = img.crop((0, y_start, crop_w, y_end))
        out_path = os.path.join(output_dir, f"douyin_{slide_num:02d}.png")
        cropped.save(out_path, "PNG")
        
        size = os.path.getsize(out_path)
        results.append((slide_num, size, cropped.size))
    
    return results


def main():
    if len(sys.argv) < 2:
        print("Usage: python html_to_png_v3.py <input.html> [output_dir] [--scale N] [--batch N]")
        sys.exit(1)

    html_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "."
    scale = 2
    batch_size = 5  # default batch size
    if "--scale" in sys.argv:
        idx = sys.argv.index("--scale")
        scale = int(sys.argv[idx + 1])
    if "--batch" in sys.argv:
        idx = sys.argv.index("--batch")
        batch_size = int(sys.argv[idx + 1])

    if not os.path.exists(html_path):
        print(f"Error: {html_path} not found")
        sys.exit(1)

    total_slides = count_slides(html_path)
    abs_output = os.path.abspath(output_dir)
    os.makedirs(abs_output, exist_ok=True)
    
    print(f"Input: {os.path.abspath(html_path)}")
    print(f"Output: {abs_output}")
    print(f"Scale: {scale}x | Batch: {batch_size} slides/batch")
    print(f"Total slides: {total_slides}")
    print(f"Batches needed: {(total_slides + batch_size - 1) // batch_size}")
    print()

    batch_num = 0
    all_results = []
    
    for start in range(0, total_slides, batch_size):
        end = min(start + batch_size, total_slides)
        batch_num += 1
        
        batch_output = os.path.join(abs_output, f"_batch_{batch_num:02d}.png")
        print(f"Batch {batch_num}: slides {start+1:02d}-{end:02d}")
        
        if screenshot_batch(html_path, start, end - 1, batch_output, scale):
            results = crop_batch(batch_output, abs_output, start, end - start, scale)
            all_results.extend(results)
            
            for slide_num, size, dims in results:
                status = "OK" if size > 10000 else "SMALL"
                print(f"  {slide_num:02d}: {status} ({size:,}b, {dims[0]}x{dims[1]})")
        else:
            print(f"  FAILED to capture batch")
            # Try with scale=1
            print(f"  Retrying at scale=1...")
            if screenshot_batch(html_path, start, end - 1, batch_output, 1):
                results = crop_batch(batch_output, abs_output, start, end - start, 1)
                all_results.extend(results)
                for slide_num, size, dims in results:
                    status = "OK" if size > 10000 else "SMALL"
                    print(f"  {slide_num:02d}: {status} ({size:,}b, {dims[0]}x{dims[1]}) [scale=1]")
            else:
                print(f"  STILL FAILED at scale=1")
        
        # Clean up batch temp file
        try:
            os.remove(batch_output)
        except:
            pass
        
        print()
    
    print("=" * 50)
    ok_count = sum(1 for _, s, _ in all_results if s > 10000)
    print(f"Done! {ok_count}/{total_slides} slides exported to {abs_output}/")
    
    # Summary
    small_slides = [(n, s) for n, s, _ in all_results if s <= 10000]
    if small_slides:
        print(f"\nWARNING: {len(small_slides)} slides may be incomplete:")
        for n, s in small_slides:
            print(f"  Slide {n:02d}: {s:,} bytes")


if __name__ == "__main__":
    main()
