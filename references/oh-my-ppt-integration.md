# Oh My PPT — 设计规则精华（精简参考）

源自 arcsin1/oh-my-ppt 的 74 个风格 SKILL + 5 个核心规则 SKILL。
完整版本见 references/oh-my-ppt-layout.md 等。

---

## 布局决策 Checklist（30 秒）

生成任何一页幻灯片前，依次回答：

1. **Role**: 这一页是什么角色？（cover / data exhibit / comparison / timeline / concept / process / summary / quote / image-focus）
2. **Reading path**: 观众先看到什么 → 理解什么 → 记住什么？
3. **Content shape**: 必须出现的信息，用什么视觉形式最佳？一页是一个设计好的论点，不是文档堆砌。
4. **Density**: 低（大量留白、一个主角）、中（主角 + 2-3 辅助）、高（网格/表格/卡片）？
5. **Creative fit**: 根据密度和角色选择创意布局家族，然后预算高度。不要机械地把所有拥挤的幻灯片都塞进芯片或表格。
6. **Self-check**: 宽度是否适合 1600px？高度是否适合 900px？包括 padding、标题/副标题、行、间距、图表框架、脚注、可能的文字换行。任一维度超出，重新设计布局。

## 画布与间距

- 设计 16:9 画布：1600×900。运行时页面根元素无默认 padding。
- 全屏背景可使用整个 1600×900 画布。但内容仍需保守的安全内容预算。

## 图表布局规则（关键）

- **KPI 数字卡片**：大数字 + 小标签 + 趋势指示器（↑↓），3-4 个卡片一排
- **对比柱状图**：用 accent 色突出数据，grid 网格对齐，label 在顶部或柱内
- **折线图**：线条用 accent，填充区域用 grad，数据点用 accent-2
- **饼图/环形图**：用 accent/accent-2/accent-3 区分类别，legend 在右侧
- **表格**：表头用 surface-2 + text-1，斑马纹用 bg-soft，选中行用 accent 背景

## 动画指导

### CSS 入场动画（按元素类型）

- 标题/大文本：`anim-fade-up`（0.6s ease-out）
- 数据卡片：`anim-scale-in`（0.4s cubic-bezier）
- 列表项：`anim-stagger-list`（每项 +0.12s 延迟）
- 图片/图表：`anim-slide-right` 或 `anim-slide-up`（0.8s ease-out）
- 对比/并列元素：`anim-fade-left` + `anim-fade-right`（同时，0.6s）

### 页面切换动画（16+ 种）

- `slide-left` / `slide-right` / `slide-up` / `slide-down`
- `fade` / `zoom-in` / `zoom-out`
- `flip-x` / `flip-y`
- `rotate-in` / `blur-in`
- 推荐：技术分享用 `fade`，产品发布用 `slide-right`，数据报告用 `zoom-in`

## 风格选择指南

| 场景 | 推荐风格组 | 示例 |
|------|-----------|------|
| 技术分享 | Cool & dark | tokyo-night, dracula, catppuccin-mocha, terminal-green |
| 融资路演 | Bold & statement | neo-brutalism, pitch-deck-vc, sharp-mono |
| 品牌故事 | Warm & elegant | chinese-ink-landscape, japanese-minimal, editorial-serif |
| 数据报告 | Professional | blue-white-chart, corporate-clean, industrial-kaizen |
| 创意行业 | Vibrant | dopamine-clash, cyberpunk-neon, memphis-pop |
| 生活方式 | Gentle | sakura-soft-healing, cream-pastel, xiaohongshu-white |
| 高端品牌 | Premium | burgundy-premium, gold-ivory, olive-elegant |

## 不要做的事

- 不要用微妙的设计或柔和的颜色（对 neo-brutalism 等 bold 风格）
- 不要用细线边框或模糊阴影
- 不要让页面看起来像企业汇报（对创意风格）
- 不要拥挤排版 — 留白是灵魂
- 不要卡通或工业风混搭（对国风风格）
- 不要高饱和荧光、不要赛博霓虹（对国风风格）

## 字体匹配原则

- **国风/水墨**：Noto Serif SC + STKaiti（宋体/楷体）
- **技术/代码**：Fira Code + JetBrains Mono（等宽）
- **创意/手绘**：ZCOOL XiaoWei + Ma Shan Zheng（手写体）
- **杂志/ editorial**：Playfair Display + Noto Serif SC（衬线）
- **通用/安全**：Inter + Noto Sans SC（无衬线）
