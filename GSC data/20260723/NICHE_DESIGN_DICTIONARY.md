# Douyin Vertical Carousel — Niche × Design Dictionary

## Core Principle

- **Same niche, same design system** → reuse the same theme across a content series for brand recognition
- **Different niche, different design system** → switch color palette and visual language to signal topic change
- Users scroll fast; consistent design = instant topic identification

---

## Theme Dictionary

| Theme ID | Name | Background | Text Color | Accent | Best For |
|----------|------|-----------|------------|--------|----------|
| `dark-gold` | Professional Dark | `#0d0d14` → `#1a1510` gradient | `#f0efe8` (warm white) | `#e8c547` (gold) | 个人提升 / 职业管理 / 内在成长 — any serious, reflective content |
| `warm` | Warm Beige | `#fdf8f0` → `#f5ebe0` gradient | `#2c2420` (dark brown) | `#8b5e3c` (brown-gold) | 生活美学 / 情感关系 / 阅读分享 — warm, approachable topics |
| `contrast` | High Contrast | `#000000` pure black | `#ffffff` pure white | `#ffd700` (bright gold) | 观点输出 / 争议话题 / 强态度内容 — maximum impact |

### Theme Selection Rules

1. **Series consistency**: All slides in one carousel use the SAME theme
2. **Niche mapping**:
   - 个人提升 → `dark-gold` (serious, introspective)
   - 职业管理 → `dark-gold` (professional, strategic)
   - 内在成长 → `dark-gold` (deep, psychological)
   - 情感关系 → `warm` (emotional, approachable)
   - 生活美学 → `warm` (visual, lifestyle)
   - 观点输出 → `contrast` (bold, unapologetic)
3. **Cross-niche series**: If covering multiple niches in one post, pick ONE dominant theme that matches the primary audience

---

## Content Entity Dictionary

Each carousel follows a fixed structure of 15 pages:

### Cover Slides (Pages 1-3)

| Page | Type | Content | Design Element |
|------|------|---------|----------------|
| 1 | Main Cover | Series title + hook quote | Large bold title, accent-colored key phrase |
| 2 | Framework Preview | Three pillars listed with numbers | Minimal list, muted text |
| 3 | Hook Quote | One-line provocative statement | Gold border box, italic text |

### Step Slides (Pages 4-12)

Each step gets 3 pages:

| Page | Content |
|------|---------|
| 4/7/10 | Step title + core insight paragraph |
| 5/8/11 | Three bullet points with icons |
| 6/9/12 | Real-world example or data point |

Step page structure:
```
[STEP badge] STEP N / 3
[Title] 步骤标题
[Insight] 核心观点段落（1-2句）
[Bullets]
  • [Icon] 要点1 — 解释
  • [Icon] 要点2 — 解释
  • [Icon] 要点3 — 解释
[Example box] 案例/数据/引用
```

### Summary Slides (Pages 13-15)

| Page | Content |
|------|---------|
| 13 | Keyword chain recap (Step 1 → Step 2 → Step 3) |
| 14 | Golden insight box (larger, more impactful) |
| 15 | CTA — "收藏这篇" + follow prompt |

Summary page structure:
```
[Title] 一句话回顾
[Chain]
  Step 1 → [关键词]
    ↓
  Step 2 → [关键词]
    ↓
  Step 3 → [关键词]
[Insight box] 核心洞察（金色边框）
[CTA] 继续前行，完成自我重塑
     可扫码，获取更多行动指南 →
```

---

## Title Formulas

| Formula | Template | Example |
|---------|----------|---------|
| Number+Pain+Solution | N个[痛点]的[N]个解法 | "3个习惯，让你年薪翻倍" |
| Counter-intuitive | [反常识]+[结果] | "越努力越穷？因为你缺了这1个认知" |
| Identity+Promise | 给[N岁/身份]的[N]条忠告 | "给25岁前职场人的3条忠告" |
| Contrast+Choice | 普通人vs高手：差在哪 | "普通人和高手的区别，只差这2步" |
| Time+Result | 每天[N分钟]，[时间]后你会感谢自己 | "每天30分钟，半年后你会感谢自己" |

---

## Golden Quotes Library

### 个人提升
- "成长不是加法，是减法——去掉那些不该做的"
- "你不需要更努力，你需要更聪明地努力"
- "自律的最高境界，是让自律变得不自律"
- "时间不会说话，但结果会告诉你"

### 职业管理
- "职场没有怀才不遇，只有不会表达"
- "你的薪资不是由能力决定的，是由稀缺性决定的"
- "跳槽不是逃离，是投资"
- "明确边界才不累，分寸才能走远"

### 内在成长
- "真正的成熟，是和自己的平凡和解"
- "内耗的根源，是想要的太多，能做的太少"
- "你不需要变得更好才开始，你需要开始才能变得更好"
- "内在力量不是天生的，是可以训练的"

---

## Topic Matrix by Niche

### 个人提升 (Personal Growth)
| High-Traffic | Differentiated |
|-------------|----------------|
| 时间管理 | 精力管理 |
| 早起习惯 | 微习惯系统 |
| 读书方法 | 心流状态 |
| 目标设定 | 习惯拆解 |

### 职业管理 (Career Management)
| High-Traffic | Differentiated |
|-------------|----------------|
| 简历技巧 | 向上管理 |
| 面试攻略 | 个人品牌 |
| 薪资谈判 | 不可替代性 |
| 跳槽时机 | 决策成本 |

### 内在成长 (Inner Development)
| High-Traffic | Differentiated |
|-------------|----------------|
| 自律坚持 | 自我接纳 |
| 情绪管理 | 边界感建立 |
| 正念冥想 | 内在评分卡 |
| 焦虑缓解 | 具体化思维 |

---

## Rendering Pipeline

### File Structure
```
output-{version}/
├── douyin_01.png   (Main cover)
├── douyin_02.png   (Framework preview)
├── douyin_03.png   (Hook quote)
├── douyin_04.png   (Step 1 - insight)
├── douyin_05.png   (Step 1 - bullets)
├── douyin_06.png   (Step 1 - example)
├── ...
├── douyin_13.png   (Summary - keyword chain)
├── douyin_14.png   (Summary - golden insight)
└── douyin_15.png   (Summary - CTA)
```

### Technical Specs
- Resolution: 1080 × 1920 px (9:16)
- Format: PNG
- Each slide rendered independently (NO batch crop)
- Full CSS injection required
- Browser: Edge headless preferred (more stable than Chrome)
- Safe zones: top/bottom 80px, left/right 60px

### Key Rendering Rules
1. Extract each `.slide` div individually from source HTML
2. Inject complete CSS from original HTML into standalone page
3. Override body layout: `display: block`, remove flex stacking
4. Force `.slide` dimensions to 1080×1920
5. Set `overflow: visible` on slide container
6. Render at exact viewport size — NO scaling, NO cropping
