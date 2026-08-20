import os, json, re

dl_dir = r"D:\1HTMLPPT\assets\themes\_oh-my-ppt-import"
themes_dir = r"D:\1HTMLPPT\assets\themes"

def extract_all_hex(skill_md):
    """Extract ALL hex colors from SKILL.md"""
    return re.findall(r'#([0-9a-fA-F]{3,8})', skill_md)

def classify_colors(all_hex):
    """Classify into bg/fg/accent/neutral with robust fallbacks"""
    seen = set()
    unique = []
    for c in all_hex:
        cu = c.upper()
        if cu not in seen:
            seen.add(cu)
            unique.append('#' + cu)
    
    bg = []
    fg = []
    accent = []
    neutral = []
    
    for c in unique:
        r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
        lum = (r * 299 + g * 587 + b * 114) / 1000
        sat = max(r, g, b) - min(r, g, b)
        
        if lum > 240 and sat < 40:
            bg.append(c)
        elif lum < 50:
            fg.append(c)
        elif sat > 100:
            accent.append(c)
        elif sat < 30:
            neutral.append(c)
        elif lum > 180:
            bg.append(c)
        elif lum < 100:
            fg.append(c)
        else:
            accent.append(c)
    
    # Ensure minimums
    while len(bg) < 2:
        bg.append(bg[0] if bg else '#ffffff')
    while len(fg) < 2:
        fg.append(fg[0] if fg else '#222222')
    while len(neutral) < 2:
        neutral.append('#888888')
    if not accent:
        if bg:
            r, g, b = int(bg[0][1:3], 16), int(bg[0][3:5], 16), int(bg[0][5:7], 16)
            accent = [
                f'#{max(0,r-80):02x}{max(0,g-80):02x}{max(0,b-80):02x}',
                f'#{min(255,r+60):02x}{min(255,g+60):02x}{min(255,b+60):02x}',
                f'#{max(0,r-40):02x}{max(0,g-120):02x}{max(0,b-40):02x}'
            ]
        else:
            accent = ['#3366ff', '#6699ff', '#3366ff']
    
    return bg, fg, accent, neutral

def generate_css(style_name, zh_name, desc, category, skill_md):
    all_hex = extract_all_hex(skill_md)
    if not all_hex:
        return None
    
    bg, fg, accent, neutral = classify_colors(all_hex)
    
    bg_val = bg[0]
    bg_soft = bg[1]
    surface = bg_val
    surface_2 = neutral[0]
    
    text_1 = fg[0]
    text_2 = fg[1]
    text_3 = neutral[1]
    
    accent_1 = accent[0]
    accent_2 = accent[1]
    accent_3 = accent[2]
    
    is_dark = int(bg_val[1:], 16) < 0x888888
    
    lines = []
    lines.append(f'/* theme: {style_name} — {zh_name} */')
    if desc:
        lines.append(f'/* {desc[:80]} */')
    if category:
        lines.append(f'/* {category} */')
    lines.append(':root{')
    
    for var, val in [
        ('--bg', bg_val), ('--bg-soft', bg_soft), ('--surface', surface),
        ('--surface-2', surface_2), ('--text-1', text_1), ('--text-2', text_2),
        ('--text-3', text_3), ('--accent', accent_1), ('--accent-2', accent_2),
        ('--accent-3', accent_3), ('--good', accent_1), ('--warn', accent_2),
        ('--bad', accent_1),
    ]:
        lines.append(f'  {var}:{val};')
    
    lines.append(f'  --grad:linear-gradient(135deg,{accent_1},{accent_2} 55%,{accent_3});')
    lines.append(f'  --grad-soft:linear-gradient(135deg,{bg_soft},{surface});')
    
    if is_dark:
        lines.append(f'  --shadow:0 4px 12px rgba(0,0,0,.4);')
        lines.append(f'  --shadow-lg:0 12px 30px rgba(0,0,0,.6);')
        lines.append(f'  --border:rgba(255,255,255,.12);')
        lines.append(f'  --border-strong:rgba(255,255,255,.24);')
    else:
        lines.append(f'  --shadow:0 4px 12px rgba(0,0,0,.1);')
        lines.append(f'  --shadow-lg:0 12px 30px rgba(0,0,0,.15);')
        lines.append(f'  --border:rgba(0,0,0,.1);')
        lines.append(f'  --border-strong:rgba(0,0,0,.22);')
    
    lines.append(f'  --radius:12px;--radius-sm:8px;--radius-lg:20px;')
    
    font_sans = "'Inter','Noto Sans SC',sans-serif"
    font_display = "'Noto Sans SC','Inter',sans-serif"
    
    if any(kw in skill_md for kw in ['宋体', '思源宋体', '方正清刻本', '楷体', '行楷', '书法', '水墨', '宣纸']):
        font_sans = "'Noto Serif SC','Songti SC','STSong',serif"
        font_display = "'Noto Serif SC','STKaiti','Songti SC',serif"
    elif any(kw in skill_md for kw in ['等宽', 'monospace', 'terminal']):
        font_sans = "'Fira Code','JetBrains Mono','Noto Sans SC',monospace"
        font_display = "'Space Mono','Fira Code',monospace"
    elif any(kw in skill_md for kw in ['手写', '手绘', '手账', '草书', '可爱', '童趣', '绘本', '水彩']):
        font_display = "'ZCOOL XiaoWei','Ma Shan Zheng','Noto Sans SC',cursive"
    elif any(kw in skill_md for kw in ['衬线', 'serif', 'editorial', 'magazine']):
        font_sans = "'Playfair Display','Noto Serif SC',serif"
        font_display = "'Playfair Display','Noto Serif SC',serif"
    
    lines.append(f'  --font-sans:{font_sans};')
    lines.append(f'  --font-display:{font_display};')
    lines.append('}')
    lines.append('')
    
    return '\n'.join(lines), is_dark

success = 0
errors = 0
for style_name in sorted(os.listdir(dl_dir)):
    skill_path = os.path.join(dl_dir, style_name, "SKILL.md")
    style_json_path = os.path.join(dl_dir, style_name, "style.json")
    
    if not os.path.exists(skill_path):
        continue
    
    with open(skill_path, 'r', encoding='utf-8') as f:
        skill_md = f.read()
    
    style_meta = {}
    if os.path.exists(style_json_path):
        with open(style_json_path, 'r', encoding='utf-8') as f:
            try:
                style_meta = json.loads(f.read())
            except:
                pass
    
    zh_name = style_meta.get('name', {}).get('zh', style_name)
    desc = style_meta.get('description', '')
    category = style_meta.get('category', '')
    
    try:
        result = generate_css(style_name, zh_name, desc, category, skill_md)
        if result is None:
            print(f"SKIP {style_name}: no hex colors")
            errors += 1
            continue
        
        css, is_dark = result
        out_path = os.path.join(themes_dir, f"{style_name}.css")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(css)
        success += 1
        marker = 'DARK' if is_dark else 'OK  '
        bg_val = css.split('--bg:')[1].split(';')[0]
        txt_val = css.split('--text-1:')[1].split(';')[0]
        acc_val = css.split('--accent:')[1].split(';')[0]
        print(f"{marker} {style_name}: bg={bg_val} text={txt_val} acc={acc_val}")
    except Exception as e:
        print(f"FAIL {style_name}: {e}")
        errors += 1

print(f"\nSuccess: {success}, Errors: {errors}")
