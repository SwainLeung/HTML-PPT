#!/usr/bin/env python3
"""
Carousel Content Generator v2 — Markdown → HTML
Reads series specification markdown files and generates HTML carousel slides.
Fixed: properly parses fenced code blocks with [Field] syntax.
Usage: python carousel_generator.py <series.md> [--theme dark-gold|warm|contrast] [--output file.html]
"""

import sys
import os
import re
from pathlib import Path


THEMES = {
    'dark-gold': {
        'bg': '#0d0d14',
        'surface': '#12151a',
        'ink': '#f0efe8',
        'muted': '#8a8a96',
        'accent': '#e8c547',
        'badge_bg': 'rgba(232,197,71,0.15)',
        'accent_border': 'rgba(232,197,71,0.3)',
        'frame_bg': 'rgba(255,255,255,0.08)',
        'example_bg': 'rgba(255,255,255,0.03)',
        'footer_border': 'rgba(255,255,255,0.06)',
        'deco_border': 'rgba(255,255,255,0.04)',
        'insight_bg': 'rgba(232,197,71,0.08)',
        'insight_border': 'rgba(232,197,71,0.2)',
        'highlight': '#e8c547',
    },
    'warm': {
        'bg': '#fdf8f0',
        'surface': '#ffffff',
        'ink': '#2c2420',
        'muted': '#6b5e55',
        'accent': '#8b5e3c',
        'badge_bg': 'rgba(139,94,60,0.12)',
        'accent_border': 'rgba(139,94,60,0.3)',
        'frame_bg': 'rgba(139,94,60,0.10)',
        'example_bg': 'rgba(139,94,60,0.04)',
        'footer_border': 'rgba(44,36,32,0.08)',
        'deco_border': 'rgba(44,36,32,0.06)',
        'insight_bg': 'rgba(139,94,60,0.06)',
        'insight_border': 'rgba(139,94,60,0.2)',
        'highlight': '#8b5e3c',
    },
    'contrast': {
        'bg': '#000000',
        'surface': '#111111',
        'ink': '#ffffff',
        'muted': '#888888',
        'accent': '#ffd700',
        'badge_bg': 'rgba(255,215,0,0.20)',
        'accent_border': 'rgba(255,215,0,0.4)',
        'frame_bg': 'rgba(255,255,255,0.10)',
        'example_bg': 'rgba(255,255,255,0.05)',
        'footer_border': 'rgba(255,255,255,0.10)',
        'deco_border': 'rgba(255,255,255,0.08)',
        'insight_bg': 'rgba(255,215,0,0.10)',
        'insight_border': 'rgba(255,215,0,0.3)',
        'highlight': '#ffd700',
    }
}


def parse_field_block(text):
    """Parse a [Field] value block from text (handles fenced code blocks)."""
    # Strip fenced code blocks
    text = re.sub(r'```[\s\S]*?```', lambda m: m.group(0)[3:-3], text)
    
    def extract(pattern):
        m = re.search(pattern, text)
        return m.group(1).strip() if m else ''
    
    return {
        'series_tag': extract(r'\[Series tag\]\s*(.+)'),
        'title': extract(r'\[Title\]\s*(.+?)(?=\n\[)'),
        'subtitle': extract(r'\[Subtitle\]\s*(.+?)(?=\n\[)'),
        'badge': extract(r'\[Badge\]\s*(.+)'),
        'insight': extract(r'\[Insight\]\s*(.+?)(?=\n\[|\Z)'),
        'bullets': extract(r'\[Bullets\]\s*([\s\S]*?)(?=\n\[|\Z)'),
        'example': extract(r'\[Example\]\s*(.+)'),
        'hook_quote': extract(r'\[Hook quote\]\s*(.+)'),
        'frames': extract(r'\[Frames\]\s*([\s\S]*?)(?=\n\[|\Z)'),
        'chain': extract(r'\[Chain\]\s*([\s\S]*?)(?=\n\[|\Z)'),
        'cta': extract(r'\[CTA\]\s*(.+)'),
    }


def parse_series_md(md_path):
    """Parse the series specification markdown into structured data."""
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    result = {}
    
    # Extract metadata from Design Notes section
    dn_match = re.search(r'## Design Notes\s*\n(.*)$', content, re.DOTALL)
    if dn_match:
        dn_text = dn_match.group(1)
        tm = re.search(r'Theme:\s*(\w+-?\w*)', dn_text)
        result['theme'] = tm.group(1) if tm else 'dark-gold'
        tf = re.search(r'Title formula:\s*(.+)', dn_text)
        result['title_formula'] = tf.group(1).strip() if tf else ''
        gq = re.search(r'Golden quote:\s*(.+)', dn_text)
        result['golden_quote'] = gq.group(1).strip() if gq else ''
        hq = re.search(r'Hook quote:\s*(.+)', dn_text)
        result['hook_quote'] = hq.group(1).strip() if hq else ''
        sn = re.search(r'Series number:\s*(#\d+)', dn_text)
        result['series_num'] = sn.group(1) if sn else '#01'
    
    # Parse Cover section
    cover_section = re.search(r'## Cover \(Pages 1-3\)(.*?)(?=## Step|$)', content, re.DOTALL)
    if cover_section:
        text = cover_section.group(1)
        page_blocks = re.findall(r'### Page \d+.*?(?=### Page \d+|$)', text, re.DOTALL)
        result['cover_p1'] = parse_field_block(page_blocks[0]) if len(page_blocks) > 0 else {}
        result['cover_p2'] = parse_field_block(page_blocks[1]) if len(page_blocks) > 1 else {}
        result['cover_p3'] = parse_field_block(page_blocks[2]) if len(page_blocks) > 2 else {}
    
    # Parse Steps
    steps = []
    step_pattern = r'## Step (\d+): (.+?) \(Pages (\d+-\d+)\)((?:(?!## Step ).)*)'
    for sm in re.finditer(step_pattern, content, re.DOTALL):
        step_num = int(sm.group(1))
        step_name = sm.group(2).strip()
        pages = sm.group(3).strip()
        step_content = sm.group(4)
        
        # Find exactly 3 page blocks per step
        page_blocks = re.findall(r'### Page \d+.*?(?=### Page \d+|$)', step_content, re.DOTALL)
        page_blocks = page_blocks[:3]  # Safety limit
        
        step = {
            'num': step_num,
            'name': step_name,
            'pages': pages,
            'p_insight': parse_field_block(page_blocks[0]) if len(page_blocks) > 0 else {},
            'p_bullets': parse_field_block(page_blocks[1]) if len(page_blocks) > 1 else {},
            'p_example': parse_field_block(page_blocks[2]) if len(page_blocks) > 2 else {},
        }
        steps.append(step)
    result['steps'] = steps
    
    # Parse Summary
    summary_section = re.search(r'## Summary \(Pages 13-15\)(.*)', content, re.DOTALL)
    if summary_section:
        text = summary_section.group(1)
        page_blocks = re.findall(r'### Page \d+.*?(?=### Page \d+|$)', text, re.DOTALL)
        result['summary_p13'] = parse_field_block(page_blocks[0]) if len(page_blocks) > 0 else {}
        result['summary_p14'] = parse_field_block(page_blocks[1]) if len(page_blocks) > 1 else {}
        result['summary_p15'] = parse_field_block(page_blocks[2]) if len(page_blocks) > 2 else {}
    
    return result


def escape_html(text):
    return (text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def build_slide_html(page_data, slide_num, theme_colors):
    """Build HTML for a single slide."""
    accent = theme_colors['accent']
    ink = theme_colors['ink']
    muted = theme_colors['muted']
    deco_border = theme_colors.get('deco_border', 'rgba(255,255,255,0.04)')
    footer_border = theme_colors.get('footer_border', 'rgba(255,255,255,0.06)')
    badge_bg = theme_colors.get('badge_bg', 'rgba(232,197,71,0.15)')
    badge_border = theme_colors.get('accent_border', 'rgba(232,197,71,0.3)')
    frame_bg = theme_colors.get('frame_bg', 'rgba(255,255,255,0.08)')
    example_bg = theme_colors.get('example_bg', 'rgba(255,255,255,0.03)')
    insight_bg = theme_colors.get('insight_bg', 'rgba(232,197,71,0.08)')
    
    inner = '<div class="slide-inner">\n'
    
    # Series tag
    st = page_data.get('series_tag', '')
    if st:
        inner += f'  <div class="series-tag">{escape_html(st)}</div>\n'
    
    # Badge
    bd = page_data.get('badge', '')
    if bd:
        inner += f'  <div class="step-badge">{escape_html(bd)}</div>\n'
    
    # Title
    title = page_data.get('title', '')
    if title:
        inner += f'  <div class="main-title">{escape_html(title)}</div>\n'
    
    # Subtitle
    sub = page_data.get('subtitle', '')
    if sub:
        inner += f'  <div class="subtitle">{escape_html(sub)}</div>\n'
    
    # Insight
    ins = page_data.get('insight', '')
    if ins:
        inner += f'  <div class="insight-text">{escape_html(ins)}</div>\n'
    
    # Frames (cover pages)
    frames = page_data.get('frames', '')
    if frames:
        lines = [l.strip().lstrip('- ').strip() for l in frames.split('\n') if l.strip()]
        inner += '  <div class="frames-list">\n'
        for i, line in enumerate(lines[:3], 1):
            inner += f'    <div class="frame-item"><span class="frame-num">{i}</span><span>{escape_html(line)}</span></div>\n'
        inner += '  </div>\n'
    
    # Bullets
    bullets = page_data.get('bullets', '')
    if bullets:
        lines = [l.strip().lstrip('• - ').strip() for l in bullets.split('\n') if l.strip()]
        inner += '  <div class="bullet-list">\n'
        for line in lines:
            if line:
                inner += f'    <div class="bullet-item">{escape_html(line)}</div>\n'
        inner += '  </div>\n'
    
    # Example box
    ex = page_data.get('example', '')
    if ex:
        inner += f'  <div class="example-box"><div class="example-label">示例</div><div>{escape_html(ex)}</div></div>\n'
    
    # Hook quote
    hq = page_data.get('hook_quote', '')
    if hq:
        inner += f'  <div class="hook-quote">{escape_html(hq)}</div>\n'
    
    # Chain
    chain = page_data.get('chain', '')
    if chain:
        lines = [l.strip() for l in chain.split('\n') if l.strip()]
        inner += '  <div class="chain-list">\n'
        for line in lines:
            if '→' in line or '↓' in line:
                cls = 'chain-arrow' if '↓' in line else 'chain-step'
                inner += f'    <div class="{cls}">{escape_html(line)}</div>\n'
        inner += '  </div>\n'
    
    # CTA
    cta = page_data.get('cta', '')
    if cta:
        inner += f'  <div class="cta-section"><div class="cta-text">{escape_html(cta)}</div></div>\n'
    
    inner += '</div>\n'
    
    # Decorations
    deco = f'''  <div class="deco deco-circle deco-circle-1"></div>
  <div class="deco deco-circle deco-circle-2"></div>
  <div class="deco deco-dots"></div>'''
    
    # Footer
    footer = f'''  <div class="slide-footer">
    <div class="slide-number">{slide_num}</div>
    <div class="slide-tag">系列一 · 个人成长</div>
  </div>'''
    
    return f'''<div class="slide theme-dark-gold" data-slide="{slide_num}">
{deco}
{inner}
{footer}
</div>'''


def build_css(theme_colors):
    accent = theme_colors['accent']
    ink = theme_colors['ink']
    muted = theme_colors['muted']
    surface = theme_colors['surface']
    deco_border = theme_colors.get('deco_border', 'rgba(255,255,255,0.04)')
    footer_border = theme_colors.get('footer_border', 'rgba(255,255,255,0.06)')
    badge_bg = theme_colors.get('badge_bg', 'rgba(232,197,71,0.15)')
    badge_border = theme_colors.get('accent_border', 'rgba(232,197,71,0.3)')
    frame_bg = theme_colors.get('frame_bg', 'rgba(255,255,255,0.08)')
    example_bg = theme_colors.get('example_bg', 'rgba(255,255,255,0.03)')
    insight_bg = theme_colors.get('insight_bg', 'rgba(232,197,71,0.08)')
    
    return f""":root {{
  --bg: {theme_colors['bg']};
  --surface: {surface};
  --ink: {ink};
  --muted: {muted};
  --accent: {accent};
  --radius: 12px;
  --safe-top: 80px;
  --safe-bottom: 80px;
  --safe-left: 60px;
  --safe-right: 60px;
}}

* {{ margin: 0; padding: 0; box-sizing: border-box; }}

body {{
  background: var(--bg);
  color: var(--ink);
  font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40px 20px;
  gap: 60px;
}}

.slide {{
  width: 540px;
  height: 960px;
  background: var(--surface);
  border-radius: var(--radius);
  position: relative;
  overflow: hidden;
  flex-shrink: 0;
  border: 1px solid #222;
}}

.slide-inner {{
  padding: calc(var(--safe-top) + 40px) var(--safe-left) 0 var(--safe-left);
  height: 100%;
  display: flex;
  flex-direction: column;
}}

.series-tag {{
  font-size: 12px;
  letter-spacing: 3px;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 20px;
}}

.step-badge {{
  display: inline-block;
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 1px;
  width: fit-content;
  margin-bottom: 20px;
  background: {badge_bg};
  color: var(--accent);
  border: 1px solid {badge_border};
}}

.main-title {{
  font-size: 42px;
  font-weight: 800;
  line-height: 1.25;
  margin-bottom: 16px;
}}

.main-title .highlight {{
  color: {accent};
}}

.subtitle {{
  font-size: 20px;
  color: var(--muted);
  line-height: 1.5;
  margin-bottom: 40px;
}}

.insight-text {{
  font-size: 18px;
  color: var(--muted);
  line-height: 1.6;
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 1px solid rgba(255,255,255,0.06);
}}

.frames-list {{
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: auto;
  margin-bottom: 40px;
}}

.frame-item {{
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 15px;
  color: var(--muted);
}}

.frame-num {{
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: {frame_bg};
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  flex-shrink: 0;
}}

.bullet-list {{
  display: flex;
  flex-direction: column;
  gap: 18px;
  margin-bottom: 30px;
}}

.bullet-item {{
  font-size: 16px;
  line-height: 1.6;
  color: var(--ink);
}}

.example-box {{
  margin-top: auto;
  padding: 18px;
  background: {example_bg};
  border-radius: 12px;
  border-left: 3px solid {accent};
}}

.example-label {{
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: var(--muted);
  margin-bottom: 6px;
}}

.hook-quote {{
  font-size: 16px;
  font-style: italic;
  color: {accent};
  padding: 16px;
  border-left: 3px solid {accent};
  background: {insight_bg};
  border-radius: 0 8px 8px 0;
  line-height: 1.5;
  margin-top: auto;
  margin-bottom: 40px;
}}

.chain-list {{
  display: flex;
  flex-direction: column;
  gap: 0;
  margin-bottom: 30px;
}}

.chain-step {{
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 8px 0;
}}

.chain-arrow {{
  text-align: center;
  color: var(--muted);
  font-size: 20px;
  padding: 4px 0;
}}

.cta-section {{
  margin-top: auto;
  text-align: center;
  padding: 24px;
  border-top: 1px solid {footer_border};
}}

.cta-text {{
  font-size: 16px;
  color: var(--accent);
  font-weight: 600;
  margin-bottom: 8px;
}}

.slide-footer {{
  position: absolute;
  bottom: var(--safe-bottom);
  left: var(--safe-left);
  right: var(--safe-right);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 13px;
  color: var(--muted);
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
  color: var(--muted);
}}

.deco {{ pointer-events: none; }}

.deco-circle {{
  position: absolute;
  border-radius: 50%;
  border: 1px solid {deco_border};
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
  bottom: 120px; right: var(--safe-left);
  display: grid;
  grid-template-columns: repeat(5, 8px);
  gap: 8px;
  opacity: 0.15;
}}

.deco-dot {{
  width: 8px; height: 8px;
  border-radius: 50%;
  background: var(--ink);
}}

.highlight {{ color: {accent}; }}
"""


def main():
    if len(sys.argv) < 2:
        print("Usage: python carousel_generator.py <series.md> [--theme THEME] [--output FILE]")
        sys.exit(1)
    
    md_path = sys.argv[1]
    theme = 'dark-gold'
    output = None
    
    if '--theme' in sys.argv:
        idx = sys.argv.index('--theme')
        theme = sys.argv[idx + 1]
    if '--output' in sys.argv:
        idx = sys.argv.index('--output')
        output = sys.argv[idx + 1]
    
    if not os.path.exists(md_path):
        print(f"Error: {md_path} not found")
        sys.exit(1)
    
    spec = parse_series_md(md_path)
    actual_theme = spec.get('theme', theme)
    colors = THEMES.get(actual_theme, THEMES['dark-gold'])
    
    print(f"Parsed: theme={actual_theme}, {len(spec.get('steps', []))} steps")
    
    css = build_css(colors)
    
    slides = []
    slide_num = 1
    
    # Cover pages
    for pk in ['cover_p1', 'cover_p2', 'cover_p3']:
        if pk in spec and spec[pk]:
            slides.append(build_slide_html(spec[pk], slide_num, colors))
            slide_num += 1
    
    # Step pages
    for step in spec.get('steps', []):
        for pk in ['p_insight', 'p_bullets', 'p_example']:
            if pk in step and step[pk]:
                slides.append(build_slide_html(step[pk], slide_num, colors))
                slide_num += 1
    
    # Summary pages
    for pk in ['summary_p13', 'summary_p14', 'summary_p15']:
        if pk in spec and spec[pk]:
            slides.append(build_slide_html(spec[pk], slide_num, colors))
            slide_num += 1
    
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
{css}
</style>
</head>
<body>
{'\n'.join(slides)}
</body>
</html>"""
    
    if output is None:
        base = Path(md_path).stem
        output = f"carousel-{base}-{actual_theme}.html"
    
    with open(output, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"Generated: {output} ({len(slides)} slides)")


if __name__ == "__main__":
    main()
