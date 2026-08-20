#!/usr/bin/env python3
"""
抖音竖屏PPT多图生成器 v9 — 精确提取.slide div
修复：直接定位 <div class="slide theme-..." 而非回退到外层 .slide-group。
Usage: python html_to_png_v9.py <input.html> [output_dir] [--scale N]
"""

import subprocess
import sys
import os
import re
from pathlib import Path

BROWSER = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(BROWSER):
    BROWSER = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
if not os.path.exists(BROWSER):
    print("ERROR: No Edge or Chrome found.")
    sys.exit(1)


def extract_slides(html_path):
    """Extract each .slide div as standalone HTML, matching the EXACT opening tag."""
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    slides = []
    # Find all occurrences of <div class="slide theme-...">
    pattern = re.compile(r'<div\s+class="slide theme-[^"]*"[^>]*>')
    
    for match in pattern.finditer(content):
        div_start = match.start()
        # Find closing </div> by tracking depth
        depth = 0
        j = div_start
        close_pos = -1
        
        while j < len(content):
            if content[j] == '<':
                rest = content[j:j+10]
                if rest.startswith('</div'):
                    depth -= 1
                    if depth == 0:
                        close_pos = j + 6
                        break
                elif rest.startswith('<div ') or rest == '<div>' or rest == '<div ':
                    depth += 1
            j += 1
        
        if close_pos != -1:
            slides.append(content[div_start:close_pos])
    
    return slides


def extract_css(html_path):
    """Extract all <style> blocks from the original HTML."""
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    styles = re.findall(r'<style[^>]*>(.*?)</style>', content, re.DOTALL)
    return '\n'.join(styles)


def build_isolated_slide(slide_html, full_css, width=1080, height=1920):
    """Build standalone HTML with full CSS + overrides."""
    
    theme_match = re.search(r'theme-(dark-gold|warm|contrast)', slide_html)
    theme = theme_match.group(1) if theme_match else 'dark-gold'
    
    bg_colors = {
        'dark-gold': '#0d0d14',
        'warm': '#fdf8f0',
        'contrast': '#000000',
    }
    
    override_css = f"""
  body {{
    display: block !important;
    background: {bg_colors[theme]} !important;
    padding: 0 !important;
    margin: 0 !important;
    min-height: initial !important;
    overflow: hidden !important;
  }}
  
  .slide {{
    width: {width}px !important;
    height: {height}px !important;
    overflow: visible !important;
  }}
  
  h1.page-title, .controls, .theme-switcher, .group-label, .export-hint {{
    display: none !important;
  }}
  
  .slide-group {{
    display: block !important;
    margin: 0 !important;
    padding: 0 !important;
  }}
  
  .cover-content, .step-content, .summary-content {{
    padding-top: calc(var(--safe-top, 80px) + 40px) !important;
    padding-left: var(--safe-left, 60px) !important;
    padding-right: var(--safe-right, 60px) !important;
  }}
"""
    
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
{full_css}
{override_css}
</style>
</head>
<body>
{slide_html}
</body>
</html>"""
    
    return html


def main():
    if len(sys.argv) < 2:
        print("Usage: python html_to_png_v9.py <input.html> [output_dir] [--scale N]")
        sys.exit(1)

    html_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "."
    scale = 1
    if "--scale" in sys.argv:
        idx = sys.argv.index("--scale")
        scale = int(sys.argv[idx + 1])

    if not os.path.exists(html_path):
        print(f"Error: {html_path} not found")
        sys.exit(1)

    abs_output = os.path.abspath(output_dir)
    os.makedirs(abs_output, exist_ok=True)
    
    full_css = extract_css(html_path)
    print(f"CSS extracted: {len(full_css)} chars")
    
    slides = extract_slides(html_path)
    total = len(slides)
    
    print(f"Input: {os.path.abspath(html_path)}")
    print(f"Output: {abs_output}")
    print(f"Scale: {scale}x → viewport: {1080*scale}x{1920*scale}px")
    print(f"Slides: {total}")
    print(f"Browser: {os.path.basename(BROWSER)}")
    print()

    W = 1080 * scale
    H = 1920 * scale
    
    for i, slide_html in enumerate(slides):
        slide_num = i + 1
        out_path = os.path.join(abs_output, f"douyin_{slide_num:02d}.png")
        
        isolated = build_isolated_slide(slide_html, full_css, W, H)
        
        temp_html = os.path.join(abs_output, f"_temp_{slide_num:02d}.html")
        with open(temp_html, 'w', encoding='utf-8') as f:
            f.write(isolated)
        
        file_url = Path(os.path.abspath(temp_html)).as_uri()
        
        cmd = [
            BROWSER,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--window-size={W},{H}",
            f"--device-scale-factor={scale}",
            f"--screenshot={out_path}",
            file_url,
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if os.path.exists(out_path):
                size = os.path.getsize(out_path)
                status = "OK" if size > 5000 else "SMALL"
                print(f"  {slide_num:02d}: {status} ({size:,}b)")
            else:
                print(f"  {slide_num:02d}: FAIL (no output)")
        except subprocess.TimeoutExpired:
            print(f"  {slide_num:02d}: TIMEOUT")
        except Exception as e:
            print(f"  {slide_num:02d}: ERROR {e}")
        
        try:
            os.remove(temp_html)
        except:
            pass
    
    print()
    print("-" * 50)
    
    # Verify
    ok_count = 0
    from PIL import Image
    png_files = sorted([f for f in os.listdir(abs_output) if f.startswith("douyin_") and f.endswith(".png")])
    for f in png_files:
        path = os.path.join(abs_output, f)
        img = Image.open(path)
        w, h = img.size
        size = os.path.getsize(path)
        
        pixels = img.load()
        max_bright = 0
        white = 0
        gold = 0
        total_sampled = 0
        
        for y in range(0, h, 4):
            for x in range(0, w, 4):
                r, g, b = pixels[x, y][:3]
                total_sampled += 1
                bright = r + g + b
                if bright > max_bright:
                    max_bright = bright
                if r > 200 and g > 200 and b > 200:
                    white += 1
                if r > 180 and g > 140 and b < 100:
                    gold += 1
        
        is_correct_size = w == W and h == H and size > 10000
        has_content = max_bright > 500 and (white / total_sampled > 0.01 or gold / total_sampled > 0.005)
        
        if is_correct_size and has_content:
            ok_count += 1
            print(f"  ✓ {f}: {w}x{h}, {size:,}b, max_bright={max_bright}/765, white={(white/total_sampled*100):.1f}%, gold={(gold/total_sampled*100):.1f}%")
        else:
            print(f"  ✗ {f}: {w}x{h}, {size:,}b, max_bright={max_bright}/765 (PROBLEM)")
    
    print()
    print(f"Result: {ok_count}/{len(png_files)} slides rendered correctly")


if __name__ == "__main__":
    main()
