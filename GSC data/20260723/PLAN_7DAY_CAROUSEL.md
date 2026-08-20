# Douyin Vertical Carousel — 7-Day Implementation Plan

## Overview

Build a repeatable pipeline for generating 15-page vertical carousels (1080×1920 PNG) for any niche. Each carousel follows: Cover (3 pages) → Step 1-3 (9 pages) → Summary (3 pages).

## Day 1: Foundation ✅

**Goal:** Rendering pipeline working, dictionary created.

Done:
- [x] `html_to_png_v9.py` — per-slide rendering with full CSS injection
- [x] `NICHE_DESIGN_DICTIONARY.md` — theme mapping, content templates, golden quotes
- [x] `douyin-vertical-carousel` skill updated to v2
- [x] First batch: 15 images (个人提升/职业管理/内在成长)

Remaining:
- [ ] Generate 2 more series (45 total images) for validation
- [ ] Test publishing workflow on Douyin

---

## Day 2: Content Generation Script

**Goal:** Automated markdown → HTML converter.

Tasks:
1. Create `carousel_generator.py` that reads a YAML/JSON content spec
2. Output: `carousel-{topic}-{theme}.html` ready for rendering
3. Support all 3 themes: dark-gold, warm, contrast
4. Include title formula selector and golden quote picker

Input format example:
```yaml
topic: "精力管理"
niche: "个人提升"
theme: "dark-gold"
title_formula: "Number+Pain+Solution"
title: "3个精力陷阱，让你越努力越累"
series: "个人成长系列 #02"
steps:
  - name: "识别陷阱"
    insight: "大多数人把精力浪费在..."
    bullets:
      - icon: "⚡"
        label: "决策疲劳"
        desc: "每天做太多选择消耗意志力"
      - icon: "🔄"
        label: "节奏断裂"
        desc: "连续工作不休息导致效率骤降"
      - icon: "📱"
        label: "数字干扰"
        desc: "消息通知碎片化注意力"
    example: "MIT研究表明：高质量决策上限约20个/天"
  ...
golden_quote: "精力不是时间管理的敌人，是时间管理的前提"
cta: "收藏这篇，下次疲惫时翻看"
```

---

## Day 3: Theme Variants

**Goal:** Template variants for warm and contrast themes.

Tasks:
1. Create `template-warm.html` — beige background, brown text
2. Create `template-contrast.html` — pure black, white text
3. Update `carousel_generator.py` to accept `--theme` flag
4. Verify rendering for all 3 themes

Theme differences:
- Background gradient colors
- Text color (#f0efe8 vs #2c2420 vs #ffffff)
- Accent color (#e8c547 vs #8b5e3c vs #ffd700)
- Border/shadow styles

---

## Day 4: Batch Production

**Goal:** Generate 10 new series (150 images).

Tasks:
1. Define 10 new topics across niches:
   - 个人提升: 精力管理, 微习惯, 心流, 习惯拆解
   - 职业管理: 向上管理, 个人品牌, 不可替代性, 决策成本
   - 内在成长: 自我接纳, 边界感, 内在评分卡, 具体化思维
2. Run generator for each topic
3. Render all 150 PNGs
4. Quality check: brightness > 500, correct size

---

## Day 5: A/B Testing

**Goal:** Test title formulas and measure engagement.

Tasks:
1. Pick 3 topics from Day 4 batch
2. Generate 2 variants each (different title formulas)
3. Publish at different times (7am, 12pm, 8pm)
4. Track: views, saves, shares, comments

Title formula test matrix:
| Topic | Variant A | Variant B |
|-------|-----------|-----------|
| 精力管理 | Number+Pain+Solution | Counter-intuitive |
| 向上管理 | Identity+Promise | Contrast+Choice |
| 自我接纳 | Time+Result | Number+Pain+Solution |

---

## Day 6: Optimization

**Goal:** Refine based on performance data.

Tasks:
1. Analyze which title formulas perform best
2. Identify top-performing niches
3. Adjust content length (too long? too short?)
4. Optimize cover page hook rates

Metrics to track:
- Swipe-through rate (cover → step 1)
- Save rate (indicator of value)
- Comment rate (indicator of engagement)
- Follower conversion

---

## Day 7: Automation Pipeline

**Goal:** End-to-end automated production.

Tasks:
1. Combine generator + renderer into single script
2. Add cron job for weekly production
3. Create WordPress integration for auto-publish
4. Document lessons learned in skill

Final pipeline:
```
content_spec.yaml → carousel_generator.py → output.html 
→ html_to_png_v9.py → output-vNN/douyin_*.png → WordPress REST API
```

---

## File Inventory

| File | Purpose | Status |
|------|---------|--------|
| `douyin-vertical-ppt-generator.html` | Base HTML template | ✅ Done |
| `html_to_png_v9.py` | Per-slide renderer | ✅ Done |
| `NICHE_DESIGN_DICTIONARY.md` | Theme × niche mapping | ✅ Done |
| `SKILL.md` (douyin-vertical-carousel) | Full documentation | ✅ Done |
| `carousel_generator.py` | Markdown→HTML converter | 📋 Day 2 |
| `template-warm.html` | Warm theme variant | 📋 Day 3 |
| `template-contrast.html` | Contrast theme variant | 📋 Day 3 |
| `publish_pipeline.sh` | End-to-end automation | 📋 Day 7 |
