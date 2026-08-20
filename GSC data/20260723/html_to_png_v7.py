#!/usr/bin/env python3
"""
抖音竖屏PPT多图生成器 v7 — 内容提取+重包装渲染
从原HTML提取.slide的内部内容，包装进新的1080x1920容器，直接渲染。
不依赖原CSS中的尺寸规则，从零构建正确的视口。
Usage: python html_to_png_v7.py <input.html> [output_dir] [--scale N]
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


def extract_slide_content(html_path):
    """Extract just the inner content of each .slide (without the outer wrapper)."""
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    results = []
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
        
        full_slide = content[div_start:close_pos]
        
        # Extract theme class
        theme_match = re.search(r'theme-(dark-gold|warm|contrast)', full_slide)
        theme = theme_match.group(1) if theme_match else 'dark-gold'
        
        # Extract inner content (everything between outer <div class="slide..."> and </div>)
        # Find first child div after the opening tag
        inner_start = full_slide.index('>') + 1
        inner_end = full_slide.rindex('<') 
        inner_content = full_slide[inner_start:inner_end].strip()
        
        results.append({
            'theme': theme,
            'full_html': full_slide,
            'inner': inner_content,
        })
        
        i = close_pos
    
    return results


# Color schemes for each theme
THEMES = {
    'dark-gold': {
        'bg': '#0d0d14',
        'ink': '#f0efe8',
        'muted': '#8a8a96',
        'accent': '#e8c547',
        'surface': '#12151a',
        'border': '#222',
    },
    'warm': {
        'bg': '#fdf8f0',
        'ink': '#2c2420',
        'muted': '#6b5e55',
        'accent': '#8b5e3c',
        'surface': '#ffffff',
        'border': '#d4c4b0',
    },
    'contrast': {
        'bg': '#000000',
        'ink': '#ffffff',
        'muted': '#888888',
        'accent': '#ffd700',
        'surface': '#111111',
        'border': '#333',
    }
}


def build_isolated_slide(slide_data, width=1080, height=1920):
    """Build a pixel-perfect standalone HTML from extracted slide content."""
    theme_name = slide_data['theme']
    theme = THEMES[theme_name]
    inner = slide_data['inner']
    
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
    background: {theme['bg']};
    color: {theme['ink']};
    font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", "Helvetica Neue", sans-serif;
  }}
  
  .slide {{
    width: {width}px;
    height: {height}px;
    position: relative;
    overflow: visible;
    padding: 80px 60px 80px 60px;
  }}
  
  /* Theme-specific overrides */
  .slide.theme-{theme_name} {{
    background: {'linear-gradient(165deg, #0d0d14 0%, #1a1510 50%, #0d0d14 100%)' if theme_name == 'dark-gold' else '#fdf8f0' if theme_name == 'warm' else '#000'};
  }}
  
  /* Scale up text sizes for the larger viewport */
  /* Original was designed for 540px width, we're rendering at 1080px (2x) */
  .slide * {{
    font-size: inherit;
  }}
  
  /* Ensure all child elements render properly */
  .slide > * {{
    width: 100%;
  }}
  
  /* Override specific positioning */
  .slide-header, .cover-content, .step-content, .summary-content {{
    padding-top: 120px !important;
    padding-left: 60px !important;
    padding-right: 60px !important;
  }}
  
  .slide-footer {{
    position: absolute;
    bottom: 80px;
    left: 60px;
    right: 60px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 13px;
    color: {theme['muted']};
  }}
  
  .slide-number {{
    font-size: 48px;
    font-weight: 800;
    opacity: 0.15;
    line-height: 1;
  }}
  
  .slide-tag {{
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: {theme['muted']};
  }}
  
  /* Cover specific */
  .cover-series {{
    font-size: 12px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: {theme['muted']};
    margin-bottom: 20px;
  }}
  
  .cover-main-title {{
    font-size: 42px;
    font-weight: 800;
    line-height: 1.25;
    margin-bottom: 16px;
  }}
  
  .cover-subtitle {{
    font-size: 20px;
    color: {theme['muted']};
    line-height: 1.5;
    margin-bottom: 40px;
  }}
  
  .cover-frames {{
    display: flex;
    flex-direction: column;
    gap: 12px;
    margin-top: auto;
    margin-bottom: 40px;
  }}
  
  .cover-frame {{
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 15px;
    color: {theme['muted']};
  }}
  
  .cover-frame-num {{
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: rgba(255,255,255,0.08);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 700;
    flex-shrink: 0;
  }}
  
  .theme-warm .cover-frame-num {{
    background: rgba(139,94,60,0.12);
    color: {theme['accent']};
  }}
  
  .cover-hook {{
    font-size: 16px;
    font-style: italic;
    color: {theme['accent']};
    padding: 16px;
    border-left: 3px solid {theme['accent']};
    background: rgba(232,197,71,0.05);
    border-radius: 0 8px 8px 0;
    line-height: 1.5;
  }}
  
  /* Step specific */
  .step-badge {{
    display: inline-block;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
    width: fit-content;
    margin-bottom: 20px;
    background: rgba(232,197,71,0.15);
    color: {theme['accent']};
    border: 1px solid rgba(232,197,71,0.3);
  }}
  
  .step-title {{
    font-size: 32px;
    font-weight: 800;
    line-height: 1.3;
    margin-bottom: 12px;
  }}
  
  .step-insight {{
    font-size: 18px;
    color: {theme['muted']};
    line-height: 1.6;
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
  }}
  
  .step-points {{
    display: flex;
    flex-direction: column;
    gap: 18px;
    margin-bottom: 30px;
  }}
  
  .step-point {{
    display: flex;
    gap: 14px;
    align-items: flex-start;
  }}
  
  .step-point-icon {{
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
  }}
  
  .step-point-text {{
    font-size: 16px;
    line-height: 1.6;
    color: {theme['ink']};
  }}
  
  .step-point-label {{
    font-weight: 700;
    display: block;
    margin-bottom: 2px;
  }}
  
  .step-point-desc {{
    color: {theme['muted']};
    font-size: 14px;
  }}
  
  .step-example {{
    margin-top: auto;
    padding: 18px;
    background: rgba(255,255,255,0.03);
    border-radius: 12px;
    border-left: 3px solid {theme['accent']};
  }}
  
  .step-example-label {{
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: {theme['muted']};
    margin-bottom: 6px;
  }}
  
  .step-example-text {{
    font-size: 15px;
    line-height: 1.5;
    color: {theme['ink']};
    font-style: italic;
  }}
  
  /* Summary specific */
  .summary-title {{
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 30px;
  }}
  
  .summary-chain {{
    display: flex;
    flex-direction: column;
    gap: 0;
    margin-bottom: 30px;
  }}
  
  .summary-step-row {{
    display: flex;
    align-items: center;
    gap: 16px;
  }}
  
  .summary-step-num {{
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
  }}
  
  .summary-step-info {{ flex: 1; }}
  
  .summary-step-label {{
    font-size: 13px;
    color: {theme['muted']};
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 2px;
  }}
  
  .summary-step-keyword {{
    font-size: 20px;
    font-weight: 700;
  }}
  
  .summary-arrow {{
    text-align: center;
    color: {theme['muted']};
    font-size: 20px;
    padding: 4px 0;
  }}
  
  .summary-insight {{
    padding: 24px;
    border-radius: 12px;
    margin-bottom: 24px;
    background: rgba(232,197,71,0.08);
    border: 1px solid rgba(232,197,71,0.2);
  }}
  
  .summary-insight-label {{
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: {theme['muted']};
    margin-bottom: 10px;
  }}
  
  .summary-insight-text {{
    font-size: 22px;
    font-weight: 700;
    line-height: 1.4;
  }}
  
  .cta-section {{
    margin-top: auto;
    text-align: center;
    padding: 24px;
    border-top: 1px solid rgba(255,255,255,0.06);
  }}
  
  .cta-text {{
    font-size: 16px;
    color: {theme['accent']};
    font-weight: 600;
    margin-bottom: 8px;
  }}
  
  .cta-sub {{
    font-size: 13px;
    color: {theme['muted']};
  }}
  
  /* Decorative */
  .deco-circle {{
    position: absolute;
    border-radius: 50%;
    border: 1px solid rgba(255,255,255,0.04);
    pointer-events: none;
  }}
  
  .deco-circle-1 {{
    width: 300px; height: 300px;
    top: -100px; right: -100px;
  }}
  
  .deco-circle-2 {{
    width: 200px; height: 200px;
    bottom: 100px; left: -80px;
  }}
  
  .deco-dots {{
    position: absolute;
    bottom: 120px;
    right: 60px;
    display: grid;
    grid-template-columns: repeat(5, 8px);
    gap: 8px;
    opacity: 0.15;
    pointer-events: none;
  }}
  
  .deco-dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: {theme['ink']};
  }}
  
  .highlight {{
    color: {theme['accent']};
  }}
  
  .accent-line {{
    height: 3px;
    width: 60px;
    border-radius: 2px;
    margin: 16px 0;
    background: {theme['accent']};
  }}
</style>
</head>
<body>
<div class="slide theme-{theme_name}">
{inner}
</div>
</body>
</html>"""
    
    return html


def main():
    if len(sys.argv) < 2:
        print("Usage: python html_to_png_v7.py <input.html> [output_dir] [--scale N]")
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
    
    slide_data_list = extract_slide_content(html_path)
    total = len(slide_data_list)
    
    print(f"Input: {os.path.abspath(html_path)}")
    print(f"Output: {abs_output}")
    print(f"Scale: {scale}x → viewport: {1080*scale}x{1920*scale}px")
    print(f"Slides: {total}")
    print(f"Browser: {os.path.basename(BROWSER)}")
    print()

    W = 1080 * scale
    H = 1920 * scale
    
    for i, data in enumerate(slide_data_list):
        slide_num = i + 1
        out_path = os.path.join(abs_output, f"douyin_{slide_num:02d}.png")
        
        isolated = build_isolated_slide(data, W, H)
        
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
    
    # Verify with pixel analysis
    ok_count = 0
    from PIL import Image
    png_files = sorted([f for f in os.listdir(abs_output) if f.startswith("douyin_") and f.endswith(".png")])
    for f in png_files:
        path = os.path.join(abs_output, f)
        img = Image.open(path)
        w, h = img.size
        size = os.path.getsize(path)
        
        pixels = img.load()
        unique_colors = set()
        white_pixels = 0
        total_sampled = 0
        
        for y in range(0, h, 10):
            for x in range(0, w, 10):
                c = pixels[x, y][:3]
                unique_colors.add(c)
                total_sampled += 1
                if c[0] > 150 or c[1] > 150 or c[2] > 150:
                    white_pixels += 1
        
        has_content = len(unique_colors) > 20 and white_pixels / total_sampled > 0.01
        is_correct_size = w == W and h == H and size > 5000
        
        if is_correct_size and has_content:
            ok_count += 1
            pct = white_pixels / total_sampled * 100
            print(f"  ✓ {f}: {w}x{h}, {size:,}b, {len(unique_colors)} colors, {pct:.1f}% light")
        else:
            print(f"  ✗ {f}: {w}x{h}, {size:,}b, {len(unique_colors)} colors, {white_pixels/total_sampled*100:.1f}% light")
    
    print()
    print(f"Result: {ok_count}/{len(png_files)} slides rendered correctly")


if __name__ == "__main__":
    main()
