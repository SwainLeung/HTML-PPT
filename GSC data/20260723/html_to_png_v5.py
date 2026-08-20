#!/usr/bin/env python3
"""
抖音竖屏PPT多图生成器 v5 — 逐页独立渲染（修正版）
每页提取为独立HTML，直接设置1080x1920尺寸，用Chrome headless精确截图。
无裁剪、无缩放、无变形。
Usage: python html_to_png_v5.py <input.html> [output_dir] [--scale N]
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


def extract_slides(html_path):
    """Extract each .slide div as standalone HTML."""
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    slides = []
    i = 0
    while i < len(content):
        pos = content.find('class="slide theme-', i)
        if pos == -1:
            break
        
        div_start = content.rfind('<div ', max(0, pos - 20), pos + 1)
        if div_start == -1:
            div_start = content.rfind('<div', max(0, pos - 20), pos + 1)
        if div_start == -1:
            i = pos + 1
            continue
        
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
                elif rest.startswith('<div ') or rest == '<div>':
                    depth += 1
            j += 1
        
        if close_pos == -1:
            i = pos + 1
            continue
        
        slides.append(content[div_start:close_pos])
        i = close_pos
    
    return slides


def build_isolated_slide(slide_html, width=1080, height=1920):
    """Build standalone HTML — no transform, no scaling. Direct pixel-perfect rendering."""
    
    # Detect theme from class
    theme_match = re.search(r'theme-(dark-gold|warm|contrast)', slide_html)
    theme = theme_match.group(1) if theme_match else 'dark-gold'
    
    bg_colors = {
        'dark-gold': '#0d0d14',
        'warm': '#fdf8f0',
        'contrast': '#000000',
    }
    
    # The original HTML has inline styles via <style> blocks in the full page.
    # We need to extract and inline all relevant CSS rules.
    # Since the original HTML has a <style> block at the top, copy that too.
    
    # Extract the <style> block from the original HTML
    style_match = re.search(r'<style>(.*?)</style>', slide_html, re.DOTALL)
    css_from_slide = style_match.group(1) if style_match else ''
    
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  
  html, body {{
    width: {width}px;
    height: {height}px;
    overflow: hidden;
    background: {bg_colors[theme]};
  }}
  
  .slide {{
    width: {width}px;
    height: {height}px;
    position: relative;
    overflow: hidden;
    font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", "Helvetica Neue", sans-serif;
  }}
  
  /* Override the original .slide size from the full-page stylesheet */
  .slide {{
    width: {width}px !important;
    height: {height}px !important;
  }}
  
  /* Ensure text renders at readable sizes */
  .slide * {{
    text-rendering: optimizeLegibility;
    -webkit-font-smoothing: antialiased;
  }}
  
  {css_from_slide}
</style>
</head>
<body>
{slide_html}
</body>
</html>"""
    
    return html


def main():
    if len(sys.argv) < 2:
        print("Usage: python html_to_png_v5.py <input.html> [output_dir] [--scale N]")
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
    
    total_slides = len(extract_slides(html_path))
    
    print(f"Input: {os.path.abspath(html_path)}")
    print(f"Output: {abs_output}")
    print(f"Scale: {scale}x → viewport: {1080*scale}x{1920*scale}px")
    print(f"Slides: {total_slides}")
    print(f"Browser: {os.path.basename(BROWSER)}")
    print()

    slides = extract_slides(html_path)
    
    W = 1080 * scale
    H = 1920 * scale
    
    for i, slide_html in enumerate(slides):
        slide_num = i + 1
        out_path = os.path.join(abs_output, f"douyin_{slide_num:02d}.png")
        
        # Build isolated HTML with exact dimensions
        isolated = build_isolated_slide(slide_html, W, H)
        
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
        if w == W and h == H and size > 5000:
            ok_count += 1
            print(f"  ✓ {f}: {w}x{h}, {size:,} bytes")
        else:
            print(f"  ✗ {f}: {w}x{h}, {size:,} bytes (PROBLEM)")
    
    print()
    print(f"Result: {ok_count}/{len(png_files)} slides correct")


if __name__ == "__main__":
    main()
