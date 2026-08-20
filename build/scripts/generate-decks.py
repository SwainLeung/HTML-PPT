#!/usr/bin/env python3
"""
Generate two HTML PPT decks from raw markdown content.
Pure Python, no LLM. Manual slide construction for precision.

Output:
  output/ppt-a/index.html  — 电商运营视角 (corporate-clean, ~22 slides)
  output/ppt-b/index.html  — Agent架构视角 (tokyo-night, ~18 slides)
"""

import os
import re


def note_block(notes):
    """Always emit a notes block so the structural quality gate can reason about it."""
    text = notes or "请在交付前补充本页的讲解重点、转场和人工验收要点。"
    return f'    <div class="notes">{text}</div>\n'


def mkslide(num, total, kicker, title, subtitle="", body="", anim="", notes=""):
    """Build a single slide HTML block."""
    parts = []
    parts.append(f'  <section class="slide" data-title="{title}">\n')
    if kicker:
        parts.append(f'    <p class="kicker">{kicker}</p>\n')
    if anim:
        parts.append(f'    <h2 class="h2 anim-{anim}" data-anim="{anim}">{title}</h2>\n')
    else:
        parts.append(f'    <h2 class="h2">{title}</h2>\n')
    if subtitle:
        parts.append(f'    <p class="lede" style="margin-top:8px">{subtitle}</p>\n')
    if body:
        parts.append(f'    {body}\n')
    parts.append(note_block(notes))
    parts.append(f'    <div class="deck-footer"><span class="dim2">从"嘴"到"手"</span><span class="slide-number" data-current="{num}" data-total="{total}"></span></div>\n')
    parts.append('  </section>\n')
    return ''.join(parts)


def mkcover(total, kicker, title, subtitle="", notes=""):
    """Build a cover slide."""
    parts = []
    parts.append(f'  <section class="slide center tc" data-title="Cover">\n')
    if kicker:
        parts.append(f'    <p class="kicker">{kicker}</p>\n')
    parts.append(f'    <h1 class="h1 anim-fade-up" data-anim="fade-up" style="font-size:42px">{title}</h1>\n')
    if subtitle:
        parts.append(f'    <p class="lede" style="margin-top:16px">{subtitle}</p>\n')
    parts.append(note_block(notes))
    parts.append(f'    <div class="deck-footer"><span class="dim2">从"嘴"到"手"</span><span class="slide-number" data-current="1" data-total="{total}"></span></div>\n')
    parts.append('  </section>\n')
    return ''.join(parts)


def mksection(total, kicker, title, subtitle="", notes=""):
    """Build a section divider slide."""
    parts = []
    parts.append(f'  <section class="slide center tc" data-title="{title}">\n')
    parts.append(f'    <p class="kicker">{kicker}</p>\n')
    parts.append(f'    <h1 class="h1" style="font-size:44px">{title}</h1>\n')
    if subtitle:
        parts.append(f'    <p class="lede" style="margin-top:12px">{subtitle}</p>\n')
    parts.append(note_block(notes))
    parts.append(f'    <div class="deck-footer"><span class="dim2">从"嘴"到"手"</span><span class="slide-number" data-current="1" data-total="{total}"></span></div>\n')
    parts.append('  </section>\n')
    return ''.join(parts)


def mkthanks(total, title, subtitle="", notes=""):
    """Build a thanks slide."""
    parts = []
    parts.append(f'  <section class="slide center tc" data-title="Thanks">\n')
    parts.append(f'    <h1 class="h1" style="font-size:48px">{title}</h1>\n')
    if subtitle:
        parts.append(f'    <p class="lede" style="margin-top:16px">{subtitle}</p>\n')
    parts.append(note_block(notes))
    parts.append(f'    <div class="deck-footer"><span class="dim2">从"嘴"到"手"</span><span class="slide-number" data-current="{total}" data-total="{total}"></span></div>\n')
    parts.append('  </section>\n')
    return ''.join(parts)


def mkcomparison(total, kicker, title, left_title, left_items, right_title, right_items, notes=""):
    """Build a comparison slide (A vs B)."""
    left_ul = ''.join(f'<li>{i}</li>' for i in left_items)
    right_ul = ''.join(f'<li>{i}</li>' for i in right_items)
    body = f'''<div class="vs mt-l">
  <div class="card bad-side side anim-fade-left" data-anim="fade-left">
    <h3>{left_title}</h3>
    <ul>{left_ul}</ul>
  </div>
  <div class="mid">→</div>
  <div class="card good-side side anim-fade-right" data-anim="fade-right">
    <h3>{right_title}</h3>
    <ul>{right_ul}</ul>
  </div>
</div>'''
    return mkslide(total, total, kicker, title, body=body, notes=notes)


def mkbullets(total, kicker, title, items, notes=""):
    """Build a bulleted list slide."""
    cards = ''
    for bold, desc in items:
        cards += f'<div class="card card-accent mb-m"><h4>{bold}</h4><p class="dim">{desc}</p></div>\n'
    body = f'<div class="stack mt-l anim-stagger-list" data-anim-target>{cards}</div>'
    return mkslide(total, total, kicker, title, body=body, anim="stagger-list", notes=notes)


def mksteps(total, kicker, title, steps, notes=""):
    """Build a process steps slide."""
    n = len(steps)
    cols = min(n, 4)
    step_html = ''
    for s in steps:
        step_html += f'<div class="step"><div class="num">{s["num"]}</div><h4>{s["title"]}</h4><p>{s["desc"]}</p></div>'
    body = f'<div class="steps anim-stagger-list" data-anim-target style="grid-template-columns:repeat({cols},1fr)">{step_html}</div>'
    return mkslide(total, total, kicker, title, body=body, notes=notes)


def mktoc(total, kicker, title, items, notes=""):
    """Build a TOC slide."""
    cards = ''
    for i, (num, label, desc) in enumerate(items, 1):
        cards += f'<div class="card"><h4>{num}</h4><p><b>{label}</b><br><span class="dim">{desc}</span></p></div>'
    body = f'<div class="grid g2 mt-l anim-stagger-list" data-anim-target>{cards}</div>'
    return mkslide(total, total, kicker, title, body=body, notes=notes)


def mktable(total, kicker, title, header, rows, notes=""):
    """Build a table slide."""
    thead = '<tr>' + ''.join(f'<th>{h}</th>' for h in header) + '</tr>'
    tbody = ''
    for row in rows:
        tbody += '<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>'
    body = f'<div class="card mt-l" style="padding:4px 12px"><table class="t"><thead><tr>{"".join(f"<th>{h}</th>" for h in header)}</tr></thead><tbody>{tbody}</tbody></table></div>'
    return mkslide(total, total, kicker, title, body=body, notes=notes)


def mktwocols(total, kicker, title, left_title, left_items, right_title, right_items, notes=""):
    """Build a two-column slide."""
    left_ul = ''.join(f'<li>{i}</li>' for i in left_items)
    right_ul = ''.join(f'<li>{i}</li>' for i in right_items)
    body = f'''<div class="grid g2 mt-l">
  <div class="card"><h4>{left_title}</h4><ul>{left_ul}</ul></div>
  <div class="card"><h4>{right_title}</h4><ul>{right_ul}</ul></div>
</div>'''
    return mkslide(total, total, kicker, title, body=body, notes=notes)


def generate_deck(output_path, slides, theme, data_themes):
    """Generate complete HTML deck from slide blocks."""
    total = len(slides)
    
    html = f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="{theme}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>从"嘴"到"手" — {slides[0].get('subtitle', 'PPT')}</title>
<link rel="stylesheet" href="../../assets/fonts.css">
<link rel="stylesheet" href="../../assets/base.css">
<link rel="stylesheet" id="theme-link" href="../../assets/themes/{theme}.css">
<link rel="stylesheet" href="../../assets/animations/animations.css">
</head>
<body data-themes="{data_themes}" data-theme-base="../assets/themes/">
<div class="deck">
'''
    
    for s in slides:
        html += s['html']
    
    html += '''</div>
<script src="../../assets/runtime.js"></script>
</body></html>
'''
    
    # Write atomically so a failed generation never leaves a half-written deck.
    temp_path = output_path + '.tmp'
    with open(temp_path, 'w', encoding='utf-8') as f:
        f.write(html)
    os.replace(temp_path, output_path)
    
    print(f'  [ok] {output_path} ({total} slides)')


# ============================================================
# VERSION A: 电商运营视角
# ============================================================
def build_version_a():
    """Build the e-commerce operations deck."""
    slides = []
    total = 22
    
    # 1. Cover
    slides.append({
        'html': mkcover(total, '', 
            '从"嘴"到"手"',
            '对话式AI → 可执行Agent<br>一场从"问答案"到"交结果"的生产力革命',
            '开场：今天聊的是AI在电商公司的落地。不是聊技术，是聊工作方式的变化。')
    })
    
    # 2. TOC
    slides.append({
        'html': mktoc(total, 'Agenda', '今天要讲的', [
            ('01', '五个核心转变', '思维→观念→操作→能力→安全'),
            ('02', '管理者与员工行动', '三件事 + 三种能力'),
            ('03', '角色×Agent匹配', '不看技术名词，看任务-系统-人'),
            ('04', '五步法落地案例', '以运营周报为例'),
        ], '四个章节，从认知转变到具体行动，再到选型方法和落地案例。')
    })
    
    # 3. Section 1
    slides.append({
        'html': mksection(total, 'Chapter 01', '五个核心转变', 
            '从"提问-获取"到"委托-交付"',
            '第一个转变是思维层面的。你以前把AI当顾问问问题，现在要把AI当助理交任务。')
    })
    
    # 4. 转变1: 思维转变 (comparison)
    slides.append({
        'html': mkcomparison(total, '转变 1/5', '思维转变：从"提问-获取"到"委托-交付"',
            '旧模式（嘴）',
            ['脑中要有清晰的问题', '把AI当百科/顾问', '交互终点是一段文字答案'],
            '新模式（手）',
            ['想的是"要完成什么任务"', '把AI当有执行力的助理', '交互终点是已完成的操作/文件/数据'],
            '这是最根本的转变。以前你要学会"怎么问"，现在你要学会"怎么交代"。')
    })
    
    # 5. 转变2: 观念转变 (twocols)
    slides.append({
        'html': mktwocols(total, '转变 2/5', '观念转变：从"辅助工具"到"可信协作者"',
            '管理者',
            ['Agent不是省成本的客服机器人', '可以端到端扛起流程', '建立"授权-监督-考核"观念'],
            '员工',
            ['不是来抢饭碗的', '帮你甩掉重复性劳动', '角色升级为"指挥官+审核官"'],
            '管理者要建立授权和监督的观念，员工要接受从执行者到指挥官的角色升级。')
    })
    
    # 6. 转变3: 操作模式转变 (comparison)
    slides.append({
        'html': mkcomparison(total, '转变 3/5', '操作模式转变：从"单轮对话"到"多步编排"',
            '旧操作',
            ['打开网页', '输入提示词', '等待回复', '不满意再改提示词'],
            '新操作',
            ['设计或配置工作流', '定义触发条件和执行步骤', '工具调用和异常处理'],
            '从反复对话到一个流程设计。这要求你具备"搭积木式流程设计"的能力。')
    })
    
    # 7. 转变4: 能力要求转变 (bullets)
    slides.append({
        'html': mkbullets(total, '转变 4/5', '能力要求转变：从"会提问"到"懂流程、会拆解"', [
            ('任务拆解能力', '把"每周一生成竞品分析报告"拆成数据抓取、清洗、对比、图表、排版、发送'),
            ('流程设计能力', '知道哪些步骤交给Agent、哪些步骤需要人确认'),
            ('提示词工程到流程工程', '过去看重把问题描述清楚，现在看重把任务拆解清楚'),
        ], '过去的核心竞争力是会提问，现在的核心竞争力是会拆解任务。')
    })
    
    # 8. 转变5: 安全与边界 (steps)
    slides.append({
        'html': mksteps(total, '转变 5/5', '安全与边界：从"数据隔离"到"权限精细治理"', [
            {'num': '1', 'title': '最小权限原则', 'desc': '什么Agent能改库存、能发退款，需要精细划分'},
            {'num': '2', 'title': '操作留痕审计', 'desc': '所有Agent操作必须有日志可追溯'},
            {'num': '3', 'title': '人机验证节点', 'desc': '敏感操作必须加入人工确认环节'},
            {'num': '4', 'title': '风险熔断机制', 'desc': '异常时自动停止并通知负责人'},
        ], 'Agent要动手操作后台系统，权限治理必须像管理员工一样精细。')
    })
    
    # 9. Section 2
    slides.append({
        'html': mksection(total, 'Chapter 02', '管理者与员工',
            '如何适应这场变迁',
            '转变认知之后，具体到每个角色要做什么。')
    })
    
    # 10. 管理者三件事 (bullets)
    slides.append({
        'html': mkbullets(total, '管理者', '管理者要做的三件事', [
            ('定义人-Agent协作边界', '画出核心流程，标出哪些必须人决策、哪些可全权委托、哪些需Agent执行+人确认'),
            ('搭建低代码Agent试验田', '选1-2个高频、规则清晰、后果可控的流程快速跑通，用Dify/Coze/影刀'),
            ('建立新的绩效观', '考核从"工时"转向"人机协同产出"，奖励成功交出重复劳动的员工'),
        ], '管理者首先要定义边界，然后搭建试验田，最后改变绩效考核方式。')
    })
    
    # 11. 员工三种能力 (bullets)
    slides.append({
        'html': mkbullets(total, '员工', '员工要升级的三种能力', [
            ('任务工程化能力', '用流程图思维画日常工作，识别输入、处理规则、输出、异常分支'),
            ('工具编排能力', '掌握至少一种Agent搭建平台，理解API、插件、知识库、LLM节点的组合'),
            ('人机审核与训练能力', '看执行日志判断为何出错，用"批注+修正案例"持续调优'),
        ], '员工要从执行者变成指挥官。核心能力是任务拆解、工具编排和人机审核。')
    })
    
    # 12. Section 3
    slides.append({
        'html': mksection(total, 'Chapter 03', '角色×Agent匹配',
            '不看技术名词，看"任务-系统-人"三要素',
            '不同角色面对不同的重复任务，需要不同类型的Agent。')
    })
    
    # 13. 匹配表 (table)
    slides.append({
        'html': mktable(total, '选型', '如何选择适合自己的 Agent',
            ['角色', '典型重复任务', '推荐Agent形态', '适合的工具/平台'],
            [
                ['运营', '日报生成/活动页搭建/商品上下架', '数据+操作型', '影刀RPA+LLM / Coze / Dify'],
                ['客服主管', '工单分类/退款处理/评价回复', '对话+工单型', '店小智智能流程版 / Coze+OMS'],
                ['美工/内容', '批量主图/详情页文案/视频字幕', '多模态创作型', '阿里鹿班 / Canva AI / Coze'],
                ['供应链/仓储', '库存预警补货/物流异常查询', '后端自动化型', '钉钉多维表格 / Dify+API'],
                ['普通员工', '会议纪要/多语种标题/邮件草拟', '个人助理型', 'Copilot / Dify工作流'],
            ],
            '选型逻辑：不看技术名词，看任务-系统-人三要素。运营需要强操作能力，客服需要对话理解，美工需要多模态。')
    })
    
    # 14. 自测清单 (checklist)
    slides.append({
        'html': mkbullets(total, '自测', '选择Agent的三问', [
            ('这个任务有清晰的SOP吗？', '规则模糊就先不要Agent化，先理清流程'),
            ('操作软件有API或RPA可行性吗？', '封闭老系统选能模拟键鼠操作的RPA+LLM方案'),
            ('敏感操作可设人机验证节点吗？', '涉及金额和高危权限的操作必须加人工确认'),
        ], '选Agent之前先自测这三个问题。SOP不清、接口不通、无人机验证的，先别急着上Agent。')
    })
    
    # 15. Section 4
    slides.append({
        'html': mksection(total, 'Chapter 04', '五步法落地案例',
            '以"每周一生成渠道销售周报"为例',
            '用一个真实场景来展示Agent增强怎么落地。')
    })
    
    # 16-20. 五步法详解 (5 steps, one per slide)
    steps_data = [
        ('动作拆解', '从"做周报"拆成→登录生意参谋导出数据→Excel清洗计算→与上周/去年对比→生成带解读的PPT→邮件群发'),
        ('能力映射', '数据导出用RPA插件，计算清洗用代码节点，对比解读用大模型节点，PPT生成用插件，邮件发送用API节点'),
        ('工作流编排', '在Dify/Coze中拖拉拽编排，设定每周一9:00自动触发，插入"人工确认"节点处理异常数据'),
        ('试跑与防呆', '先用过去两周数据跑一次，设置规则：数据源获取失败自动重试3次，仍失败则通知并停止流程'),
        ('移交与进化', '稳定运行一个月后交给新人使用，你只需每周一花5分钟审核异常数据，省下的时间分析增长机会'),
    ]
    
    for i, (title, desc) in enumerate(steps_data):
        slides.append({
            'html': mkslide(total, total, f'步骤 {i+1}/5', title, subtitle=desc,
                notes=f'第{i+1}步。拆解到映射到编排到试跑到移交。每一步都要做到位，不能跳步。')
        })
    
    # 21. 结语 (quote)
    slides.append({
        'html': mkslide(total, total, '结语', '拥抱"手"的时代',
            '<div class="card mt-l" style="padding:40px;text-align:center"><p class="lede" style="font-size:28px;text-align:center;margin:0 auto"><b>"不再问AI能给我什么答案，而是说——Agent，请把这个结果交给我。"</b></p></div>',
            notes='最后这句话，希望大家记住。从问答案到交结果，这就是生产力的革命。')
    })
    
    # 22. Thanks
    slides.append({
        'html': mkthanks(total, '谢谢',
            '那些最先把自己工作中重复部分"外包"给Agent的人，\n将成为新一轮效率红利中最强的领跑者。',
            '谢谢大家。')
    })
    
    return slides


# ============================================================
# VERSION B: Agent架构视角
# ============================================================
def build_version_b():
    """Build the TUI/GUI Agent architecture deck."""
    slides = []
    total = 18
    
    # 1. Cover
    slides.append({
        'html': mkcover(total, '',
            '从"嘴"到"手"',
            '人机协作关系的一次重构<br>从顾问到数字员工',
            '开场：你用的"嘴"和"手"的比喻，精准地抓住了AI应用的范式转移。')
    })
    
    # 2. 核心比喻 (comparison)
    slides.append({
        'html': mkcomparison(total, '范式转移', '顾问 → 数字员工',
            'QA模式（嘴）',
            ['页面版AI', '像问一个聪明的顾问', '只能给建议，执行靠人', '交互终点：一段文字答案'],
            'I/O模式（手）',
            ['TUI/GUI版Agent', '像给AI装上"手"', '直接操作软件、调用API、读写数据库', '交互终点：一个闭环任务'],
            '这个变化不只是技术升级，是人机协作关系的重构。')
    })
    
    # 3. Section 1
    slides.append({
        'html': mksection(total, 'Chapter 01', '三大转变',
            '思维 · 观念 · 操作',
            '管理者和员工需要在三个维度上彻底转变。')
    })
    
    # 4. 思维转变 (twocols)
    slides.append({
        'html': mktwocols(total, '思维转变', '从"提问思维"到"流程与指令思维"',
            '管理者',
            ['旧：AI能帮我回答什么？', '新：AI能替我执行哪段流程？', '关注业务流自动化，而非信息获取'],
            '员工',
            ['旧：怎么问，AI答案才准？', '新：怎么描述，Agent才能跑完？', '从信息消费者→流程编排者'],
            '管理者的思维从"找答案"变成"管流程"，员工从"写提示词"变成"搭流程"。')
    })
    
    # 5. 观念转变 (twocols)
    slides.append({
        'html': mktwocols(total, '观念转变', '重新理解"可靠"、"负责"与"能力"',
            '管理者',
            ['Agent是非确定性的，可能成功也可能犯错', '从"零Bug"转向"高成功率+可解释的失败"', '建立人工复核和风险熔断机制'],
            '员工',
            ['把Agent当"勤奋但会犯傻的实习生"', '逐步建立信任，核实关键步骤产出', '重复操作技能贬值，流程设计能力升值'],
            '管理者要接受Agent的不确定性，员工要认识到自己的核心价值在升级。')
    })
    
    # 6. 操作转变 (comparison)
    slides.append({
        'html': mkcomparison(total, '操作转变', '从"动手点鼠标"到"动口做调度"',
            '旧操作',
            ['管理者：看报表→发现问题→开会布置', '员工：打开A系统→复制→粘贴→确认→生成→发送'],
            '新操作',
            ['管理者：配置Agent目标/权限/时段/报警', '员工：用自然语言编排步骤，监控屏幕回放'],
            '操作方式的转变是最直观的。管理者从"看报表"变成"配Agent"，员工从"点点点"变成"编排流程"。')
    })
    
    # 7. Section 2
    slides.append({
        'html': mksection(total, 'Chapter 02', '渐进式放权',
            '建立新的人机协作SOP',
            '适应这个变迁，本质上是建立新的人机协作SOP。')
    })
    
    # 8. 试点选择 (bullets)
    slides.append({
        'html': mkbullets(total, '试点', '找到"最佳试点"，快速见效', [
            ('客服售后', '自动抓取退款单号→ERP查物流→回复买家'),
            ('运营监控', '监控竞品店铺→价格/主图变化→自动截图推企微'),
            ('供应链', '销量+库存深度→自动生成采购建议→邮件审批'),
        ], '不要全面铺开。选一个高频、规则清晰、跨系统、容错率高的任务，打穿它。')
    })
    
    # 9. 技能升级 (bullets)
    slides.append({
        'html': mkbullets(total, '培训', '全员升级：学习"管理"和"训练"Agent', [
            ('提示词2.0', '不再学单轮问答，学编写包含角色/目标/工具/约束的System Prompt'),
            ('流程拆解工作坊', '让员工画出核心流程图，找出决策点和操作点'),
            ('异常处理演练', '训练Agent出错时如何快速止损、回溯原因、修正指令'),
        ], '培训体系要从"怎么问"升级到"怎么管"。')
    })
    
    # 10. 渐进放权三步 (steps)
    slides.append({
        'html': mksteps(total, '放权', '"建议-确认-执行"渐进式放权', [
            {'num': '1', 'title': '影子模式', 'desc': 'Agent后台运行，只推送决策建议，人不确认不生效'},
            {'num': '2', 'title': '半自动', 'desc': 'Agent执行操作，最后一步暂停需人工点击确认'},
            {'num': '3', 'title': '全自动', 'desc': '置信度>95%的任务授予完全自主权，人类抽样审计'},
        ], '不要一上来就给最终执行权。三步放权，逐步建立信任。')
    })
    
    # 11. Section 3
    slides.append({
        'html': mksection(total, 'Chapter 03', '任务类型×Agent匹配',
            '按IO复杂度分类，匹配Agent能力',
            '选择Agent不能只看宣传，要看任务特征。')
    })
    
    # 12. IO复杂度三分 (comparison)
    slides.append({
        'html': mkcomparison(total, '分类', '三种任务IO复杂度',
            '信息搬运型',
            ['从A系统拿X，处理后搬到B系统', '例：钉钉审批→千牛退款操作', '需要：跨系统操控、稳定可靠'],
            '结构化报告型',
            ['多源拿数据，清洗分析，生成报告', '例：生意参谋+直通车→周报PPT', '需要：数据处理、代码执行、多模态'],
        )
    })
    
    # 13. 能力匹配表 (table)
    slides.append({
        'html': mktable(total, '匹配', '依据任务类型匹配Agent能力',
            ['任务类型', '关键能力', '考察点', '推荐形态'],
            [
                ['信息搬运型', '跨系统操控', '支持的软件/连接器/异常处理', 'RPA+AI（影刀）'],
                ['结构化报告型', '数据处理', '代码解释器/数据源/输出格式', '代码执行Agent（Dify/Coze）'],
                ['策略执行型', '逻辑判断', '工作流引擎/人工干预/置信度', '工作流平台（Coze/Dify）'],
            ],
            '每种任务类型对应不同的能力需求和Agent形态。')
    })
    
    # 14. 验证清单 (bullets)
    slides.append({
        'html': mkbullets(total, '验证', '个人实操验证四步法', [
            ('描述清晰度测试', '用自然语言写任务目标/步骤/工具/规则，看Agent理解是否准确'),
            ('5次稳定性测试', '同一任务跑5次，看输出是否稳定，平均耗时和出错点在哪'),
            ('教会它一个"例外"', '故意制造规则外情况，看Agent是乱执行还是停住求助'),
            ('评估投资回报', '跑一次省多少分钟？月重复多少次？省下的时间做什么更有价值？'),
        ], '选定平台后，用一个小任务做这四个测试。')
    })
    
    # 15. 结语 (quote)
    slides.append({
        'html': mkslide(total, total, '结语', '学会做一名合格的"数字管理者"',
            '<div class="card mt-l" style="padding:40px;text-align:center"><p class="lede" style="font-size:26px;text-align:center;margin:0 auto"><b>从"嘴"到"手"的进化，是逐步交出"操作权"，换取更高层"决策权"的过程。</b></p></div>',
            notes='适应它，不是学会用一个新工具，而是学会成为一名合格的数字管理者。')
    })
    
    # 16. 互动提问
    slides.append({
        'html': mkslide(total, total, '互动', '你最消耗精力的重复任务是什么？',
            '<div class="grid g2 mt-l">\n  <div class="card"><h4>想想看</h4><p class="dim">每天/每周重复做的事<br>规则清晰的环节<br>跨系统的操作</p></div>\n  <div class="card"><h4>我们一起看</h4><p class="dim">它适不适合Agent化改造<br>适合哪种Agent形态<br>五步法怎么落地</p></div>\n</div>',
            notes='互动环节。问问大家最头疼的重复任务是什么，现场分析适不适合Agent化。')
    })
    
    # 17. Thanks
    slides.append({
        'html': mkthanks(total, '谢谢',
            '从"问答案"到"交结果"\n从"信息消费者"到"流程编排者"',
            '谢谢大家。')
    })
    
    # 18. Final slide
    slides.append({
        'html': mkslide(total, total, '', 'Agent，请把结果交给我',
            '<div class="center tc mt-l"><p class="lede" style="font-size:32px;text-align:center"><b>从"嘴"到"手"</b></p><p class="dim mt-m" style="text-align:center">人机协作关系的重构</p></div>',
            notes='最后一张，定格在这句话上。')
    })
    
    return slides


# ============================================================
# MAIN
# ============================================================
def main():
    base = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.normpath(os.path.join(base, '..', '..'))  # D:\1HTMLPPT
    output_dir = os.path.join(project_root, 'output')
    
    print('=== Building Version A (电商运营) ===')
    slides_a = build_version_a()
    os.makedirs(os.path.join(output_dir, 'ppt-a'), exist_ok=True)
    generate_deck(os.path.join(output_dir, 'ppt-a', 'index.html'), slides_a, 'corporate-clean',
                  'minimal-white,corporate-clean,swiss-grid,academic-paper,pitch-deck-vc')
    
    print('\n=== Building Version B (Agent架构) ===')
    slides_b = build_version_b()
    os.makedirs(os.path.join(output_dir, 'ppt-b'), exist_ok=True)
    generate_deck(os.path.join(output_dir, 'ppt-b', 'index.html'), slides_b, 'tokyo-night',
                  'minimal-white,tokyo-night,dracula,catppuccin-mocha,terminal-green,blueprint')
    
    print('\n[ok] Done!')
    print(f'  A: {output_dir}\\ppt-a\\index.html  ({len(slides_a)} slides, corporate-clean)')
    print(f'  B: {output_dir}\\ppt-b\\index.html  ({len(slides_b)} slides, tokyo-night)')


if __name__ == '__main__':
    main()
