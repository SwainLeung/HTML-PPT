# HTML PPT Studio — 静态演示文稿项目体系

> 做 PPT 像搭积木：36 主题 × 31 布局 × 47 动画 × 15 全 deck 模板，纯静态 HTML/CSS/JS，零构建步骤。

**前置阅读：** 本 README 定义 P0 规则。任何操作前先检查 P0 规则，不违反。P1-P2 规则按需引用。

---

## 整体架构

```
1HTMLPPT/                    # 项目根目录（P1 全站协同）
├── README.md                # 本文件：完整 SOP 入口
├── SOUL.md                  # PPT 创作灵魂 — 口吻、风格、边界
├── build/                   # 全站通用构建模板
│   ├── scripts/             # 通用脚本（new-deck.sh, render.sh 等）
│   ├── rules/               # 规则文件
│   │   └── harness-rules.yaml
│   └── templates/           # PPT 专属模板（从 html-ppt-skill 提取）
│       ├── deck.html                    # 最小 6-slide 启动模板
│       ├── theme-showcase.html          # 36 主题展示
│       ├── layout-showcase.html         # 31 布局展示
│       ├── animation-showcase.html      # 47 动画展示
│       ├── full-decks-index.html        # 15 全 deck 画廊
│       ├── full-decks/<name>/           # 15 全 deck 模板
│       └── single-page/*.html           # 31 单页布局
├── .hermes/
│   └── MEMORY.md              # PPT 协同记忆
├── assets/                    # 共享资源（从 html-ppt-skill 提取）
│   ├── base.css               # Token + 原语 — 不每个 deck 编辑
│   ├── fonts.css              # Webfont 导入
│   ├── runtime.js             # 键盘 + presenter + overview + 主题切换
│   ├── themes/*.css           # 36 主题 token 覆盖
│   └── animations/
│       ├── animations.css     # 27 个 CSS 入场动画
│       ├── fx-runtime.js      # [data-fx] 自动初始化
│       └── fx/*.js            # 20 个 Canvas FX 模块
├── examples/                  # 完整示例 deck
│   └── demo-deck/
├── references/                # 详细目录（按需加载）
│   ├── themes.md              # 36 主题 + 适用场景
│   ├── layouts.md             # 31 布局类型
│   ├── animations.md          # 27 CSS + 20 Canvas FX
│   ├── full-decks.md          # 15 全 deck 模板
│   ├── presenter-mode.md      # 演讲者模式 + 逐字稿指南
│   └── authoring-guide.md     # 完整工作流
└── skills/                    # Agent Skill（从 html-ppt-skill 提取）
    └── html-ppt/
        ├── SKILL.md           # 主 skill 文档
        └── (关联文件)
```

---

## P0 规则

### 1. 模板优先
- **永远从模板起步。** 不要从零写幻灯片 — 先从 `templates/single-page/` 复制最接近的布局，再替换内容。
- 全 deck 模板用 `templates/full-decks/<name>/`，每个文件夹自包含 scoped CSS。

### 2. Token 驱动设计
- **用 CSS 变量，不用硬编码颜色。** 每个颜色、圆角、阴影来自 `assets/base.css` 定义并在 `assets/themes/*.css` 中被覆盖。
- ✅ `color: var(--text-1)`  
- ❌ `color: #111`

### 3. 键盘优先运行时
- 每个 deck 必须包含 `<script src="../assets/runtime.js"></script>`，支持 ← → / T / A / F / S / O / hash 深链。

### 4. 一页一 Slide
- `runtime.js` 让 `.slide.is-active` 可见，其余隐藏。
- 每个逻辑页面 = 一个 `<section class="slide">`。

### 5. 提供逐字稿
- 每页笔记包裹在 `<div class="notes">…</div>` 内。
- **Presenter-only 文本绝不放在幻灯片上。** 描述性文字（"这一页展示了……"）必须放 `<div class="notes">`，不在可见 `<p>/<span>` 中。

### 6. 内容决定形式（Content → Template Matching）
- 根据用户提供的信息类型，自动选择最匹配的 layout 模板。
- 完整映射表见 `skills/html-ppt/SKILL.md` → "Content-to-Template Matching" 章节。
- 核心原则：一页只做一个事。如果内容有 3 种表达需求，拆成 3 页。

### 7. 演讲者模式（如需要）
- 用户提到 **演讲 / 分享 / 讲稿 / 逐字稿 / speaker notes / presenter view** → 使用 `presenter-mode-reveal` 全 deck 模板。
- 每页写 150–300 字逐字稿，遵循三条规则：
  1. **不是讲稿，是提示信号** — 加粗核心词 + 过渡句独立成段
  2. **每页 150–300 字** — 2–3 分钟/页
  3. **用口语，不用书面语** — "因此"→"所以"，"该方案"→"这个方案"

---

## P1 规则

### 7. 主题选择策略
根据内容类型推荐主题：
| 场景 | 推荐主题 |
|------|---------|
| 商业 / 融资 | `pitch-deck-vc`, `corporate-clean`, `swiss-grid` |
| 技术分享 | `tokyo-night`, `dracula`, `catppuccin-mocha`, `terminal-green`, `blueprint` |
| 小红书图文 | `xiaohongshu-white`, `soft-pastel`, `rainbow-gradient`, `magazine-bold` |
| 学术 / 报告 | `academic-paper`, `editorial-serif`, `minimal-white` |
| 潮流 / 发布 | `cyberpunk-neon`, `vaporwave`, `y2k-chrome`, `neo-brutalism` |

### 8. 动画使用
- CSS 动画：`data-anim="fade-up"` 或 `class="anim-fade-up"`
- 列表序列：`<ul>` 上用 `anim-stagger-list`
- Canvas FX：`<div data-fx="knowledge-graph">` + `fx-runtime.js`

### 9. Chrome 渲染导出
```bash
./scripts/render.sh templates/single-page/kpi-grid.html        # 单页
./scripts/render.sh examples/my-talk/index.html 8 out-dir      # 多页
```

---

## 新建 Deck 6 步 SOP

```
新建 Deck = 复制模板 → 选主题 → 填充内容 → 加动画 → 验证 → 导出
   ↑                                                              ↓
   └────── 下一 deck ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ← ←┘
```

### 步骤 1：确认三个要素
1. **内容与受众** — 什么主题？多少页？谁看（工程师 / 高管 / 小红书读者 / 学生）？
2. **风格/主题** — 从 36 主题中选一个。不确定时推荐 2-3 个候选。
3. **起点** — 从 15 全 deck 模板之一开始，还是从零？

### 步骤 2：搭建骨架
```bash
./scripts/new-deck.sh my-talk
open examples/my-talk/index.html
```

### 步骤 3：选择主题
- 打开 deck 按 `T` 循环切换
- 或硬编码：`<link rel="stylesheet" id="theme-link" href="../assets/themes/tokyo-night.css">`

### 步骤 4：填充内容
- 从 `templates/single-page/` 复制 `<section class="slide">` 块
- 替换 demo 数据
- 添加逐字稿到 `<div class="notes">`

### 步骤 5：添加动画
- 元素加 `data-anim="fade-up"`
- Canvas FX 加 `<div data-fx="knowledge-graph">`

### 步骤 6：验证
- 键盘导航测试（← → / T / S / F）
- 逐字稿检查（每页 150-300 字）
- 导出 PNG（如需要）

---

## 键盘快捷键速查

```
←  →  Space  PgUp  PgDn  Home  End    导航
F                                       全屏
S                                       打开演讲者窗口（magnetic cards: current/next/script/timer）
N                                       快速笔记抽屉（底部覆盖）
R                                       重置计时器（演讲者窗口内）
?preview=N                              URL 参数 — 仅预览模式（单页，无 chrome）
O                                       幻灯片概览网格
T                                       循环主题（读取 data-themes 属性）
A                                       循环当前页演示动画
#/N in URL                              深链到第 N 页
Esc                                     关闭所有覆盖层
```

---

## 模板文件索引

| 文件 | 路径 | 用途 |
|------|------|------|
| deck.html | `templates/deck.html` | 最小 6-slide 启动模板 |
| theme-showcase.html | `templates/theme-showcase.html` | 36 主题展示 |
| layout-showcase.html | `templates/layout-showcase.html` | 31 布局展示 |
| animation-showcase.html | `templates/animation-showcase.html` | 47 动画展示 |
| full-decks-index.html | `templates/full-decks-index.html` | 15 全 deck 画廊 |
| presenter-mode-reveal/ | `templates/full-decks/presenter-mode-reveal/` | 演讲者模式专用 |
| tech-sharing/ | `templates/full-decks/tech-sharing/` | 技术分享 |
| pitch-deck/ | `templates/full-decks/pitch-deck/` | 融资路演 |
| weekly-report/ | `templates/full-decks/weekly-report/` | 周报 |
| xhs-white-editorial/ | `templates/full-decks/xhs-white-editorial/` | 小红书编辑风 |

---

## 规则层级

```
P0 (1HTMLPPT/build/rules/)         ← 必须遵守
  └─ template-first
  └─ token-driven-design
  └─ keyboard-first-runtime
  └─ one-slide-per-page
  └─ provide-notes
  └─ presenter-mode-if-needed

P1 (1HTMLPPT/)                     ← 进入 PPT 子系统时检查
  └─ theme-selection-strategy
  └─ animation-guidelines
  └─ chrome-render-export

P2 (参考)
  └─ themes.md
  └─ layouts.md
  └─ animations.md
```

---

## Skill 懒加载策略

所有 skills 遵循 prototype-sites 通用懒加载规则（见 `D:\prototype-sites\.hermes\MEMORY.md`）。
PPT 专属 skill `html-ppt` 位于 `skills/html-ppt/SKILL.md`。

---

## 许可证

MIT. Copyright (c) 2026 lewis <sudolewis@gmail.com>.

---

## 执行链加固

本项目把一次 PPT 任务视为一个可追溯闭环：输入约束 → 模板选择 → 内容生成 → 结构验证 → 浏览器渲染 → 人工验收 → 交付反馈。脚本退出码为 0 只代表某个进程结束，不代表 deck 可交付。

新增质量门和运行记录：

```powershell
python .\build\scripts\validate_deck.py `
  .\templates\single-page\kpi-grid.html `
  --report .\output\.pipeline\kpi-grid.validation.json

python .\build\scripts\pipeline.py --generate
```

`validate_deck.py` 检查 HTML 结构、slide 数量、`.notes`、`runtime.js` 和本地资源；`pipeline.py` 增加单运行锁、阶段日志、失败 manifest、原子 JSON 写入和通过后的 SHA-256 摘要。

系统边界、恢复方式和未解决风险见 [SYSTEM_HARDENING.md](SYSTEM_HARDENING.md)，日常执行使用 [CHECKLIST.md](CHECKLIST.md)，变更记录见 [CHANGELOG.md](CHANGELOG.md)。

## 安全留白区标准

所有 16:9 deck 默认采用“背景可出血，内容不出血”的安全区规则。以 1920×1080 为基准，左右各保留 `160px`，上下各保留 `96px`；文字、图片、图表、图标和交互元素只能放入安全区 `x=160..1760, y=96..984`。

推荐使用 `.safe-zone` 容器，并使用 `inset: 8.89vh 8.33vw` 实现响应式留白。完整规则见 [references/safe-area.md](references/safe-area.md)。
