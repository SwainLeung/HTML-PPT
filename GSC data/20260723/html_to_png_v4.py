#!/usr/bin/env python3
"""
抖音竖屏PPT多图生成器 v4 — 逐页独立渲染
每页提取为独立HTML，用Chrome headless以1080x1920精确截图，不裁剪。
Usage: python html_to_png_v4.py <input.html> [output_dir] [--scale 1]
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
    """Extract each .slide div as a standalone HTML document with inline styles."""
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    slides = []
    i = 0
    while i < len(content):
        pos = content.find('class="slide theme-', i)
        if pos == -1:
            break
        
        # Find the opening <div that contains this class
        div_start = content.rfind('<div ', max(0, pos - 20), pos + 1)
        if div_start == -1:
            div_start = content.rfind('<div', max(0, pos - 20), pos + 1)
        if div_start == -1:
            i = pos + 1
            continue
        
        # Find matching </div> by counting depth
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
        
        slide_html = content[div_start:close_pos]
        slides.append(slide_html)
        i = close_pos
    
    return slides


def build_isolated_slide(slide_html, width=1080, height=1920):
    """Build a standalone HTML that renders exactly one slide at 1080x1920."""
    
    # Extract the theme class to determine base colors
    theme_match = re.search(r'theme-(dark-gold|warm|contrast)', slide_html)
    theme = theme_match.group(1) if theme_match else 'dark-gold'
    
    # Color schemes
    themes = {
        'dark-gold': {
            'bg': '#0d0d14',
            'ink': '#f0efe8',
            'muted': '#8a8a96',
            'accent': '#e8c547',
            'surface': '#12151a',
        },
        'warm': {
            'bg': '#fdf8f0',
            'ink': '#2c2420',
            'muted': '#6b5e55',
            'accent': '#8b5e3c',
            'surface': '#ffffff',
        },
        'contrast': {
            'bg': '#000000',
            'ink': '#ffffff',
            'muted': '#888888',
            'accent': '#ffd700',
            'surface': '#111111',
        }
    }
    
    c = themes[theme]
    
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  
  body {{
    width: {width}px;
    height: {height}px;
    background: {c['bg']};
    color: {c['ink']};
    font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", "Helvetica Neue", sans-serif;
    overflow: hidden;
    display: flex;
  }}
  
  .slide-wrapper {{
    width: {width}px;
    height: {height}px;
    position: relative;
    overflow: hidden;
  }}
  
  /* Scale up the extracted slide content */
  .slide-wrapper > * {{
    transform-origin: top left;
  }}
  
  /* Inline all the extracted slide's internal styles */
  {get_inline_styles()}
</style>
</head>
<body>
<div class="slide-wrapper">
{slide_html}
</div>
</body>
</html>"""
    
    return html


def get_inline_styles():
    """Return the key CSS rules needed for the slides."""
    return """
  .slide {
    width: 540px;
    height: 960px;
    position: relative;
    overflow: hidden;
  }
  
  .cover-content, .step-content, .summary-content {
    width: 100%;
    height: 100%;
    position: relative;
  }
  
  /* Cover styles */
  .cover-series {
    font-size: 12px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted, #8a8a96);
    margin-bottom: 20px;
  }
  
  .cover-main-title {
    font-size: 42px;
    font-weight: 800;
    line-height: 1.25;
    letter-spacing: -0.5px;
    margin-bottom: 16px;
  }
  
  .cover-subtitle {
    font-size: 20px;
    color: var(--muted, #8a8a96);
    line-height: 1.5;
    margin-bottom: 40px;
  }
  
  .cover-frames {
    display: flex;
    flex-direction: column;
    gap: 12px;
    margin-top: auto;
    margin-bottom: 40px;
  }
  
  .cover-frame {
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 15px;
    color: var(--muted, #8a8a96);
  }
  
  .cover-frame-num {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: rgba(255,255,255,0.08);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 700;
    color: var(--ink, #f0efe8);
    flex-shrink: 0;
  }
  
  .cover-hook {
    font-size: 16px;
    font-style: italic;
    color: var(--accent, #e8c547);
    padding: 16px;
    border-left: 3px solid var(--accent, #e8c547);
    background: rgba(232,197,71,0.05);
    border-radius: 0 8px 8px 0;
    line-height: 1.5;
  }
  
  /* Step styles */
  .step-badge {
    display: inline-block;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
    width: fit-content;
    margin-bottom: 20px;
  }
  
  .step-title {
    font-size: 32px;
    font-weight: 800;
    line-height: 1.3;
    margin-bottom: 12px;
  }
  
  .step-insight {
    font-size: 18px;
    color: var(--muted, #8a8a96);
    line-height: 1.6;
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
  }
  
  .step-points {
    display: flex;
    flex-direction: column;
    gap: 18px;
    margin-bottom: 30px;
  }
  
  .step-point {
    display: flex;
    gap: 14px;
    align-items: flex-start;
  }
  
  .step-point-icon {
    width: 32px;
    height: 32px;
    border-radius: 8px;
    background: rgba(255,255,255,0.06);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    flex-shrink: 0;
    margin-top: 2px;
  }
  
  .step-point-text {
    font-size: 16px;
    line-height: 1.6;
    color: var(--ink, #f0efe8);
  }
  
  .step-point-label {
    font-weight: 700;
    display: block;
    margin-bottom: 2px;
  }
  
  .step-point-desc {
    color: var(--muted, #8a8a96);
    font-size: 14px;
  }
  
  .step-example {
    margin-top: auto;
    padding: 18px;
    background: rgba(255,255,255,0.03);
    border-radius: 12px;
    border-left: 3px solid var(--accent, #e8c547);
  }
  
  .step-example-label {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: var(--muted, #8a8a96);
    margin-bottom: 6px;
  }
  
  .step-example-text {
    font-size: 15px;
    line-height: 1.5;
    color: var(--ink, #f0efe8);
    font-style: italic;
  }
  
  /* Summary styles */
  .summary-title {
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 30px;
  }
  
  .summary-chain {
    display: flex;
    flex-direction: column;
    gap: 0;
    margin-bottom: 30px;
  }
  
  .summary-step-row {
    display: flex;
    align-items: center;
    gap: 16px;
  }
  
  .summary-step-num {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: rgba(255,255,255,0.06);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    font-weight: 800;
    flex-shrink: 0;
  }
  
  .summary-step-info { flex: 1; }
  
  .summary-step-label {
    font-size: 13px;
    color: var(--muted, #8a8a96);
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 2px;
  }
  
  .summary-step-keyword {
    font-size: 20px;
    font-weight: 700;
  }
  
  .summary-arrow {
    text-align: center;
    color: var(--muted, #8a8a96);
    font-size: 20px;
    padding: 4px 0;
  }
  
  .summary-insight {
    padding: 24px;
    border-radius: 12px;
    margin-bottom: 24px;
  }
  
  .summary-insight-label {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: var(--muted, #8a8a96);
    margin-bottom: 10px;
  }
  
  .summary-insight-text {
    font-size: 22px;
    font-weight: 700;
    line-height: 1.4;
  }
  
  .cta-section {
    margin-top: auto;
    text-align: center;
    padding: 24px;
    border-top: 1px solid rgba(255,255,255,0.06);
  }
  
  .cta-text {
    font-size: 16px;
    color: var(--accent, #e8c547);
    font-weight: 600;
    margin-bottom: 8px;
  }
  
  .cta-sub {
    font-size: 13px;
    color: var(--muted, #8a8a96);
  }
  
  /* Footer */
  .slide-footer {
    position: absolute;
    bottom: 80px;
    left: 60px;
    right: 60px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 13px;
    color: var(--muted, #8a8a96);
  }
  
  .slide-number {
    font-size: 48px;
    font-weight: 800;
    opacity: 0.15;
    line-height: 1;
  }
  
  .slide-tag {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: var(--muted, #8a8a96);
  }
  
  /* Accent line */
  .accent-line {
    height: 3px;
    width: 60px;
    border-radius: 2px;
    margin: 16px 0;
  }
  
  /* Decorative */
  .deco-circle {
    position: absolute;
    border-radius: 50%;
    border: 1px solid rgba(255,255,255,0.04);
    pointer-events: none;
  }
  
  .deco-dots {
    position: absolute;
    bottom: 120px;
    right: 60px;
    display: grid;
    grid-template-columns: repeat(5, 8px);
    gap: 8px;
    opacity: 0.15;
    pointer-events: none;
  }
  
  .deco-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--ink, #f0efe8);
  }
  
  .highlight {
    color: var(--accent, #e8c547);
  }
  
  .summary-card {
    background: rgba(232,197,71,0.08);
    border: 1px solid rgba(232,197,71,0.2);
  }
"""


def main():
    if len(sys.argv) < 2:
        print("Usage: python html_to_png_v4.py <input.html> [output_dir] [--scale N]")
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
    
    print(f"Input: {os.path.abspath(html_path)}")
    print(f"Output: {abs_output}")
    print(f"Scale: {scale}x → viewport: {1080*scale}x{1920*scale}px per page")
    print(f"Browser: {os.path.basename(BROWSER)}")
    print()

    # Extract slides
    slides = extract_slides(html_path)
    total = len(slides)
    print(f"Extracted {total} slides from HTML")
    print("-" * 50)
    
    W = 1080 * scale
    H = 1920 * scale
    
    for i, slide_html in enumerate(slides):
        slide_num = i + 1
        out_path = os.path.join(abs_output, f"douyin_{slide_num:02d}.png")
        
        # Build isolated HTML for this single slide
        temp_html = os.path.join(abs_output, f"_temp_{slide_num:02d}.html")
        
        # Scale factor for the content inside the slide wrapper
        # Original HTML slide is 540x960 CSS px
        # We want it rendered at 1080x1920 (or scaled by --scale)
        css_scale = (W / 540)  # e.g., 2x = 4x scaling of CSS pixels
        
        isolated = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ 
    width: {W}px; 
    height: {H}px; 
    overflow: hidden;
    background: {'#0d0d14' if 'dark-gold' in slide_html else '#fdf8f0' if 'warm' in slide_html else '#000'};
  }}
  body {{
    display: flex;
    align-items: flex-start;
    justify-content: center;
  }}
  .slide-container {{
    width: {W}px;
    height: {H}px;
    transform: scale({css_scale});
    transform-origin: top left;
    position: relative;
  }}
  {get_inline_styles()}
</style>
</head>
<body>
<div class="slide-container">
{slide_html}
</div>
</body>
</html>"""
        
        with open(temp_html, 'w', encoding='utf-8') as f:
            f.write(isolated)
        
        # Screenshot with Chrome headless at exact viewport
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
        
        # Clean up temp file
        try:
            os.remove(temp_html)
        except:
            pass
    
    print()
    print("-" * 50)
    
    # Verify
    png_files = sorted([f for f in os.listdir(abs_output) if f.startswith("douyin_") and f.endswith(".png")])
    ok_count = 0
    from PIL import Image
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
    print(f"Result: {ok_count}/{len(png_files)} slides exported correctly")


if __name__ == "__main__":
    main()
