import os, json, re

dl_dir = r"D:\1HTMLPPT\assets\themes\_oh-my-ppt-import"
themes_dir = r"D:\1HTMLPPT\assets\themes"

def parse_explicit_colors(skill_md):
    colors = {}
    pattern = r'(主色|副色|背景|文字|强调)[：:]((?:[^#]*?))#([0-9a-fA-F]{3,8})'
    matches = re.findall(pattern, skill_md)
    for role, _, hex_val in matches:
        c = '#' + hex_val.upper()
        if role not in colors:
            colors[role] = []
        if c not in colors[role]:
            colors[role].append(c)
    return colors

def smart_fill(colors, skill_md):
    all_colors = []
    for v in colors.values():
        all_colors.extend(v)
    
    by_lum = sorted(all_colors, key=lambda c: int(c[1:], 16))
    
    if '背景' not in colors and all_colors:
        brightest = max(all_colors, key=lambda c: int(c[1:], 16))
        colors['背景'] = [brightest]
    
    if '文字' not in colors and by_lum:
        colors['文字'] = [by_lum[0]]
    
    if '副色' not in colors and len(all_colors) >= 2:
        mid = by_lum[len(by_lum)//2] if by_lum else '#888888'
        colors['副色'] = [mid]
    
    if '强调' not in colors and len(all_colors) >= 2:
        colors['强调'] = [all_colors[1]]
    
    return colors

def generate_css(style_name, zh_name, desc, category, skill_md):
    explicit = parse_explicit_colors(skill_md)
    filled = smart_fill(explicit, skill_md)
    
    all_colors = []
    for v in filled.values():
        all_colors.extend(v)
    
    bg = filled.get('背景', [max(all_colors, key=lambda c: int(c[1:], 16))])[0]
    bg_soft = bg
    surface = bg
    surface_2 = filled.get('副色', [bg])[0]
    
    text_1 = filled.get('文字', [min(all_colors, key=lambda c: int(c[1:], 16))])[0]
    text_2 = text_1
    text_3 = filled.get('副色', [text_1])[0]
    
    accent_list = filled.get('主色', filled.get('强调', []))
    accent = accent_list[0] if accent_list else bg
    accent_2 = filled.get('强调', [accent])[0]
    accent_3 = accent
    
    if accent == bg:
        accent = filled.get('强调', ['#3366ff'])[0]
    
    is_dark = int(bg[1:], 16) < 0x888888
    
    lines = []
    lines.append(f'/* theme: {style_name} — {zh_name} */')
    if desc:
        lines.append(f'/* {desc[:80]} */')
    if category:
        lines.append(f'/* {category} */')
    lines.append(':root{')
    
    for var, val in [
        ('--bg', bg), ('--bg-soft', bg_soft), ('--surface', surface),
        ('--surface-2', surface_2), ('--text-1', text_1), ('--text-2', text_2),
        ('--text-3', text_3), ('--accent', accent), ('--accent-2', accent_2),
        ('--accent-3', accent_3), ('--good', accent), ('--warn', accent_2),
        ('--bad', accent),
    ]:
        lines.append(f'  {var}:{val};')
    
    lines.append(f'  --grad:linear-gradient(135deg,{accent},{accent_2} 55%,{accent_3});')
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
        css, is_dark = generate_css(style_name, zh_name, desc, category, skill_md)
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
