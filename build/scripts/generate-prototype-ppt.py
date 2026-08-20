#!/usr/bin/env python3
"""
generate-prototype-ppt.py — 原型建站体系 PPT

参照 ppt-b 的结构和 CSS class 体系。
主题: neo-brutalism
内容: 抽象化 Prototype 概念, 不列具体站名, 只说 "14 个实测站点"
"""
import os, shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT = os.path.join(ROOT, "output", "prototype-ai-ppt")
ASM = os.path.join(ROOT, "assets")

os.makedirs(OUT, exist_ok=True)
assets_out = os.path.join(OUT, "assets")
os.makedirs(assets_out, exist_ok=True)

# Copy assets into ./assets/ like ppt-b
for name, dst in [
    ("themes/neo-brutalism.css", "theme.css"),
    ("base.css", "base.css"),
    ("animations/animations.css", "animations/animations.css"),
]:
    src = os.path.join(ASM, name)
    if os.path.exists(src):
        target = os.path.join(assets_out, dst)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copy2(src, target)

# Copy runtime.js + fonts.css from ppt-b
for f in ["runtime.js", "fonts.css"]:
    src = os.path.join(OUT, "..", "ppt-b", "assets", f)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(assets_out, f))

# ── Slide fragments ──────────────────────────────────────

def cover(title, kicker, lede, notes):
    return f'''  <section class="slide center tc" data-title="{title}">
    <h1 class="h1 anim-fade-up" data-anim="fade-up">{title}</h1>
    <p class="kicker" style="margin-top:16px">{kicker}</p>
    <p class="lede" style="margin-top:12px">{lede}</p>
    <div class="notes">{notes}</div>
  </section>'''

def chapter(title, lede, notes):
    return f'''  <section class="slide center tc" data-title="{title}">
    <p class="kicker">{title}</p>
    <h1 class="h1" style="font-size:44px">{lede}</h1>
    <div class="notes">{notes}</div>
  </section>'''

def slide_h2(kicker, h2, body, notes):
    return f'''  <section class="slide" data-title="{h2}">
    <p class="kicker">{kicker}</p>
    <h2 class="h2">{h2}</h2>
    {body}
    <div class="notes">{notes}</div>
  </section>'''

def stack_cards(items, cls="card-accent"):
    """items: [(h4, dim_text), ...]"""
    parts = []
    for h, d in items:
        parts.append(f'<div class="card {cls} mb-m"><h4>{h}</h4><p class="dim">{d}</p></div>')
    return '<div class="stack mt-l anim-stagger-list" data-anim-target>' + ''.join(parts) + '</div>'

def vs_card(left_h, left_ul, right_h, right_ul):
    arrow = chr(8594)
    return f'''<div class="vs mt-l">
  <div class="card bad-side side anim-fade-left" data-anim="fade-left">
    <h3>{left_h}</h3>
    <ul>{"".join(f"<li>{x}</li>" for x in left_ul)}</ul>
  </div>
  <div class="mid">{arrow}</div>
  <div class="card good-side side anim-fade-right" data-anim="fade-right">
    <h3>{right_h}</h3>
    <ul>{"".join(f"<li>{x}</li>" for x in right_ul)}</ul>
  </div>
</div>'''

def grid_cards(items):
    """items: [(h4, ul_items), ...]"""
    parts = []
    for h, uls in items:
        lis = "".join(f"<li>{u}</li>" for u in uls)
        parts.append(f'<div class="card"><h4>{h}</h4><ul>{lis}</ul></div>')
    nl = "\n"
    return f'<div class="grid g2 mt-l">{nl}' + f'{nl}'.join(parts) + f'{nl}</div>'

def steps_grid(steps):
    """steps: [(num, h4, p), ...]"""
    parts = []
    for n, h, p in steps:
        parts.append(f'<div class="step"><div class="num">{n}</div><h4>{h}</h4><p>{p}</p></div>')
    return f'<div class="steps anim-stagger-list" data-anim-target style="grid-template-columns:repeat({len(steps)},1fr)">' + ''.join(parts) + '</div>'

# ── Build slides ─────────────────────────────────────────

slides = []

# Slide 1: Cover
slides.append(cover(
    "原型建站体系",
    "PROTOTYPE SITE-BUILDING SYSTEM",
    "一个人、一套模板、14 个站点",
    "从\"手工建站\"到\"肌肉记忆\"的范式转移。"
))

# Slide 2: Chapter 01
slides.append(chapter(
    "CHAPTER 01",
    "为什么需要原型建站体系",
    "每次建站都是从零开始的冒险。"
))

# Slide 3: Problem — vs card
slides.append(slide_h2(
    "问题",
    "没有体系 = 每次建站都是灾难",
    vs_card(
        "没有体系",
        ["每次建站从零开始，没有模板", "知识存在脑子里，换人就忘", "内容质量靠灵感，不稳定", "发布靠手动操作，易出错", "踩过的坑下次再踩"],
        "痛点",
        ["没有体系的问题"]
    ),
    "没有体系之前，每个站点都是一次从零开始的冒险。"
))

# Slide 4: Problem detail — grid cards
slides.append(slide_h2(
    "痛点",
    "四个核心问题",
    grid_cards([
        ("重复造轮子", [
            "每个新站都重新搭目录结构",
            "写模板、配 CSS、连 GSC",
            "每次都是第一次"
        ]),
        ("上下文污染", [
            "14 个站点的凭证、ID、规则混在一起",
            "容易搞错站点和配置",
            "调试成本极高"
        ]),
        ("内容质量不稳定", [
            "没有 K-RULE 和 Hemingway 门禁",
            "AI 写出来的东西参差不齐",
            "今天深明天浅"
        ]),
        ("新站启动慢", [
            "没有模板，从零搭建需要一周以上",
            "CSS 变量、字体、配色全靠猜",
            "实体推演要重新做"
        ]),
    ]),
    "这四个问题，原型建站体系逐一解决。"
))

# Slide 5: Insight
slides.append(slide_h2(
    "核心洞察",
    "建站 = 打字",
    vs_card(
        "传统建站",
        ["把建站当编程，从零写代码", "每个站点都是新项目", "知识存在于个人脑中", "换个人就要重新教一遍", "无法规模化"],
        "原型建站",
        ["把建站当排版，模板是键盘布局", "新建站 = 换手指位置", "知识存在于文件里", "AI Agent 按 SOP 执行", "14 个站点验证可行"]
    ),
    "QWERTY 键盘学一次就能打所有语言。原型模板建一次就能复制 N 个站点。"
))

# Slide 6: Chapter 02
slides.append(chapter(
    "CHAPTER 02",
    "原型建站体系是什么",
    "一套让 AI Agent 能独立完成建站的方法论。"
))

# Slide 7: What — 3-tier architecture
slides.append(slide_h2(
    "架构",
    "三层架构支撑 14 个站点",
    grid_cards([
        ("P0 Core — 规则与人格", [
            "README.md — 完整 SOP 体系入口",
            "SOUL.md — 站点创作灵魂",
            "MEMORY.md — 持久记忆 (~2KB)",
            "P0 强制规则：Bridge 转换、内容层级、内链策略"
        ]),
        ("P1 Synergy — 全站协同", [
            "build/scripts/ — 通用脚本",
            "build/rules/ — 规则文件",
            "templates/ — 全站通用模板",
            "P1 推荐规则：WP REST API 首选、CSS 变量规范"
        ]),
        ("P2 Site — 站点实例", [
            "{domain}/ — 站点根目录",
            "build/dict/ — 实体词典",
            "build/pages/ — 页面内容",
            "P2 站点规则：实体推演结果、内容日历"
        ]),
    ]),
    "三层架构让 14 个站点共享同一套规则，同时保持各自的个性。"
))

# Slide 8: What detail — lazy loading
slides.append(slide_h2(
    "技术",
    "懒加载契约 — 每轮 <200 tokens",
    stack_cards([
        ("读顶层 MEMORY", "项目事实：站点状态、凭证路径、页面 ID"),
        ("读 SOUL", "创作灵魂：Persona、口吻规则、K-RULE"),
        ("检测信号", "路径名/利基名/关键词 → 决定加载哪个子系统"),
        ("按需 skill_view", "内容写作 → site-publish-pipeline；建站 → prototype-builder"),
    ]),
    "不撞墙不加载文件。这是 Prototype 体系能支撑 14 个站点的核心技术。"
))

# Slide 9: Chapter 03
slides.append(chapter(
    "CHAPTER 03",
    "怎么用 AI Agent 做建站",
    "六步 SOP，从复制模板到自动发布。"
))

# Slide 10: 6-step SOP
slides.append(slide_h2(
    "流程",
    "新建站 6 步 SOP",
    steps_grid([
        ("1", "复制原型模板", "从 prototype-sites 复制完整目录结构，3 秒完成"),
        ("2", "站点定制", "CSS 变量 + 字体 + 配色，暖白/琥珀色 for 中医，冷蓝/绿色 for 灌溉"),
        ("3", "实体推演", "entities.json + page-structure.json，确定 T1/T2/T3 页面层级"),
        ("4", "内容生成", "读模板 + K-RULE v2 写 HTML，每篇间隔 2 秒 POST"),
        ("5", "Bridge 转换", "POST draft → /hermes/v1/to-blocks，验证 block_count > 1"),
        ("6", "POST 发布", "按 T1→T2→T3 优先级发布，记录 ID 和 slug"),
    ]),
    "六步形成一个闭环。完成一个站点后，下一站的起点就是上一次的终点。"
))

# Slide 11: Content quality
slides.append(slide_h2(
    "质量",
    "K-RULE v2 内容质量门禁",
    stack_cards([
        ("H2 必须是问句", "用户真实搜索问题，不是\"X 指南\"而是\"What Is X?\""),
        ("40 词答案", "每个 H2 后的首段在 36-44 词内直接回答问题"),
        ("Hub-Spoke 内链", "每 1000 词 3-5 个内链，锚文本含实体名"),
        ("EAV 覆盖", "每个声明带具体可验证数值，禁止模糊形容词"),
        ("SPO 句式", "禁止模糊动词：use→operate, handle→contain"),
    ]),
    "K-RULE v2 不是格式要求，是内容质量的保证。"
))

# Slide 12: Content engine
slides.append(slide_h2(
    "引擎",
    "实体词典驱动内容生产",
    grid_cards([
        ("entities.json", [
            "每个实体定义：name, keywords, priority",
            "3-5 个主实体，每个 3-5 个子实体",
            "避免关键词蚕食：重叠 ≥70% 不写"
        ]),
        ("page-structure.json", [
            "T1 枢纽页 → T2 深度指南 → T3 单点贴士",
            "按优先级排序，T1 先发布",
            "内链关系预定义，T2 预留 T3 内链位"
        ]),
    ]),
    "实体词典是站点的 DNA。它定义了站点要覆盖的知识范围和内容层级。"
))

# Slide 13: Automation pipeline
slides.append(slide_h2(
    "管线",
    "从实体到发布，全自动",
    stack_cards([
        ("输入：站点主题", "输出：实体词典 + 页面结构，耗时 <30 秒"),
        ("输入：实体词典", "输出：T1/T2/T3 HTML，验证：K-RULE v2 检查清单"),
        ("输入：HTML", "输出：Gutenberg blocks，验证：block_count > 1"),
        ("输入：blocks", "输出：WP 发布内容，间隔：每篇 2 秒"),
    ]),
    "Prototype 的自动化不是\"一键建站\"，而是在每个关键环节嵌入 Agent 辅助。"
))

# Slide 14: Results — big numbers
slides.append(slide_h2(
    "成果",
    "14 个实测站点验证",
    f'''<div class="center tc mt-l">
  <div class="grid g3" style="width:100%">
    <div class="card" style="text-align:center;padding:32px">
      <h1 class="h1" style="font-size:64px;color:var(--accent)">14</h1>
      <p class="dim" style="margin-top:8px">个活跃站点</p>
      <p class="dim2" style="font-size:13px;margin-top:4px">从 SEO 工具站到中医科普、到节水灌溉</p>
    </div>
    <div class="card" style="text-align:center;padding:32px">
      <h1 class="h1" style="font-size:64px;color:var(--accent)">500+</h1>
      <p class="dim" style="margin-top:8px">篇已发布文章</p>
      <p class="dim2" style="font-size:13px;margin-top:4px">分布在 50+ 个分类中</p>
    </div>
    <div class="card" style="text-align:center;padding:32px">
      <h1 class="h1" style="font-size:64px;color:var(--accent)">&lt;30s</h1>
      <p class="dim" style="margin-top:8px">新站启动时间</p>
      <p class="dim2" style="font-size:13px;margin-top:4px">复制模板 → 定制 → 推演 → 生成</p>
    </div>
  </div>
</div>''',
    "一个人，不雇人。靠的是管线自动化，不是加班。"
))

# Slide 15: Summary
slides.append(slide_h2(
    "总结",
    "Prototype 是什么？",
    stack_cards([
        ("一套方法论，不是工具", "把建站变成打字：模板是键盘布局"),
        ("三层架构，14 个站点验证", "P0 Core / P1 Synergy / P2 Site"),
        ("六步 SOP", "复制 → 定制 → 推演 → 生成 → 转换 → 发布"),
        ("K-RULE v2", "从模板驱动升级为语义驱动"),
        ("懒加载契约", "每轮 <200 tokens，不撞墙不加载文件"),
    ]),
    "Prototype 体系 = 把隐性知识变成显性文件，把重复劳动变成自动管线。"
))

# Slide 16: CTA
slides.append(slide_h2(
    "开始",
    "你的第一个原型站点",
    grid_cards([
        ("第一步", [
            "复制 prototype-sites 模板",
            "3 秒完成目录结构",
            "无需手动创建任何文件"
        ]),
        ("第二步", [
            "填写站点 SOUL.md",
            "定义写作口吻和内容规格",
            "AI Agent 会严格遵守"
        ]),
        ("第三步", [
            "运行实体推演",
            "输入站点主题，输出实体词典",
            "3-5 个主实体，3-5 个子实体"
        ]),
        ("第四步", [
            "开始生成内容",
            "T1 → T2 → T3，按优先级发布",
            "每篇间隔 2 秒"
        ]),
    ]),
    "从一个站点开始，见证从手动到自动的范式转移。"
))

# ── Assemble HTML ────────────────────────────────────────

body = "\n".join(slides)

html = f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="neo-brutalism">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>原型建站体系 — Prototype Site-Building System</title>
<link rel="stylesheet" href="./assets/fonts.css">
<link rel="stylesheet" href="./assets/base.css">
<link rel="stylesheet" id="theme-link" href="./assets/theme.css">
<link rel="stylesheet" href="./assets/animations/animations.css">
</head>
<body data-themes="neo-brutalism" data-theme-base="./assets/themes/">
<div class="deck">
{body}
</div>
<script src="./assets/runtime.js"></script>
</body></html>
"""

with open(os.path.join(OUT, "index.html"), 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Generated: {os.path.join(OUT, 'index.html')}")
print(f"Theme: neo-brutalism")
print(f"Slides: {len(slides)}")
