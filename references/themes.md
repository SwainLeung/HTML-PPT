# Themes catalog

Every theme is a short CSS file in `assets/themes/` that overrides tokens
defined in `assets/base.css`. Switch themes by changing the `href` of
`<link id="theme-link">` or by pressing **T** if the deck has a
`data-themes="a,b,c"` attribute on `<body>` or `<html>`.

All themes define the same variables: `--bg`, `--bg-soft`, `--surface`,
`--surface-2`, `--border`, `--text-1/2/3`, `--accent`, `--accent-2/3`,
`--good`, `--warn`, `--bad`, `--grad`, `--grad-soft`, `--radius*`, `--shadow*`,
`--font-sans`, `--font-display`.

## Light & calm

| name | description | when to use |
|---|---|---|
| `minimal-white` | 极简白，克制高级。Inter，强文字层级，极低阴影。 | 内部汇报、一对一技术评审、不抢内容的严肃话题 |
| `editorial-serif` | 杂志风 Playfair 衬线 + 奶油底。 | 品牌故事、文字密度大的长文演讲 |
| `soft-pastel` | 柔和马卡龙三色渐变。 | 产品发布、面向消费者、轻松话题 |
| `xiaohongshu-white` | 小红书白底 + 暖红 accent + 衬线标题。 | 小红书图文、生活/美学类内容 |
| `solarized-light` | 经典低眩光配色。 | 长时间观看的工作坊、教学 |
| `catppuccin-latte` | catppuccin 浅色。 | 开发者、极客友好的技术分享 |

## Bold & statement

| name | description | when to use |
|---|---|---|
| `sharp-mono` | 纯黑白 + Archivo Black + 硬阴影。 | 宣言类、极具冲击力的视觉 |
| `neo-brutalism` | 厚描边、硬阴影、明黄 accent。 | 创业路演、敢说敢做的调性 |
| `bauhaus` | 几何 + 红黄蓝原色。 | 设计 talk、艺术史/产品美学主题 |
| `swiss-grid` | 瑞士网格 + Helvetica 感 + 12 栏底纹。 | 严肃排版、设计行业 |
| `memphis-pop` | 孟菲斯波普背景点 + 大字标题。 | 年轻、潮流、品牌合作 |

## Cool & dark

| name | description | when to use |
|---|---|---|
| `catppuccin-mocha` | catppuccin 深。 | 开发者内部分享、长时间观看 |
| `dracula` | 经典 Dracula 紫红主色。 | 代码密集的技术分享 |
| `tokyo-night` | Tokyo Night 蓝夜。 | 偏冷技术分享、基础设施 |
| `nord` | 北欧清冷蓝白。 | 基础设施、云产品 |
| `gruvbox-dark` | 温暖复古深色。 | Terminal / vim / *nix 社群 |
| `rose-pine` | 玫瑰松，柔和暗色。 | 设计+开发交界、审美向技术 |
| `arctic-cool` | 蓝/青/石板灰 浅色版。 | 商业分析、金融、冷静理性 |

## Warm & vibrant

| name | description | when to use |
|---|---|---|
| `sunset-warm` | 橘 / 珊瑚 / 琥珀三色渐变。 | 生活方式、奖项颁发、情绪正向 |

## Effect-heavy

| name | description | when to use |
|---|---|---|
| `glassmorphism` | 毛玻璃 + 多色光斑背景。 | Apple 式发布会、产品特性展示 |
| `aurora` | 极光渐变 + blur + saturate。 | 封面 / CTA / 结语页 |
| `rainbow-gradient` | 白底 + 彩虹流动渐变 accent。 | 欢乐向、节日、庆祝页 |
| `blueprint` | 蓝图工程 + 网格底纹 + 蒙太奇字体。 | 系统架构、工程蓝图 |
| `terminal-green` | 绿屏终端 + 等宽 + 发光文字。 | CLI/black-hat/复古朋克 |

## v2 additions

### Light & professional

| name | description | when to use |
|---|---|---|
| `corporate-clean` | 纯白 + 海军蓝 accent + Inter + 保守边框。 | 董事会汇报、B2B 销售、金融保险 |
| `pitch-deck-vc` | YC 风白底 + 蓝紫渐变 accent + 大留白。 | 融资路演、种子轮、VC meeting |
| `academic-paper` | 论文白 + 衬线正文 + 黑墨 + 蓝链接。 | 学术报告、研究分享、会议论文 |
| `japanese-minimal` | 象牙白 + 朱红 accent + 极大留白 + Noto Serif。 | 品牌升级、匠人故事、禅意叙事 |
| `engineering-whiteprint` | 白底 + 坐标纸网格 + 海军墨线 + 等宽字。 | 系统设计、API 文档、架构白皮书 |

### Bold & editorial

| name | description | when to use |
|---|---|---|
| `magazine-bold` | 奶油底 + 超大 Playfair 衬线 + 橙色 spot。 | 专栏文章、封面故事、品牌月刊 |
| `news-broadcast` | 白底 + 红色竖条 + Oswald 大写 + 硬阴影。 | 突发新闻、发布通稿、数据播报 |
| `midcentury` | 奶油底 + 芥末/青/焦橙 + 锐利几何。 | 设计史、家居美学、复古品牌 |
| `retro-tv` | 暖奶油 + CRT 扫描线 + 琥珀橙 accent。 | 怀旧叙事、八零九零年代主题 |

### Effect-heavy / dramatic

| name | description | when to use |
|---|---|---|
| `cyberpunk-neon` | 纯黑 + 霓虹粉青黄 + 发光 + JetBrains Mono。 | 黑客、地下文化、赛博 talk |
| `vaporwave` | 深紫 + 粉红青蓝渐变 + 晕染光斑。 | 音乐、潮流艺术、A E S T H E T I C |
| `y2k-chrome` | 银铬渐变 + 彩虹 accent + 大圆角 + Space Grotesk。 | 千禧怀旧、时尚品牌、Gen-Z |

### oh-my-ppt imported (v3 additions)

#### 中国风 / 东方意境

| name | description | when to use |
|---|---|---|
| `chinese-ink-landscape` | 青灰山色暖沙米，深远辽阔山水意境 | 文化哲思、东方美学、茶道香道、地产文旅 |
| `chinese-cream-blossom` | 中国传统色·米白樱粉，宣纸晕樱 | 品牌故事、女性向内容、生活美学 |
| `chinese-fresh-trio` | 翠绿湖蓝米白三色协奏，清朗明快 | 健康、环保、清新主题分享 |
| `chinese-pastel-spring` | 嫩柳绿桃花粉，初春温柔明媚 | 春季发布、农业/园艺、自然主题 |
| `chinese-porcelain-rose` | 凝脂杨妃双主色，瓷器温润质感 | 高端品牌、文化遗产、艺术展览 |
| `ink-wash-jiangnan` | 水墨江南水乡，宁静悠远诗意 | 旅游推广、文化讲座、散文分享 |
| `palace-ink-red` | 故宫宫墙深红 + 玄石深灰 + 宣纸米 | 新中式品牌、文化传承、高端汇报 |
| `oriental-poetic-illustration` | 东方禅意插画，诗意留白线描 | 冥想、瑜伽、东方哲学、文化分享 |
| `song-rain-poetic` | 宋人生活美学听雨，雾蓝嫩绿暖黄 | 传统文化、宋代文化、生活雅趣 |
| `indigo-lotus` | 青莲碧蓝梦幻国风，紫蓝渐变海天 | 科技+文化跨界、品牌发布会 |

#### 柔和治愈 / 绘本风

| name | description | when to use |
|---|---|---|
| `sakura-soft-healing` | 莫兰迪樱花粉湖水蓝草地绿，慢生活 | 生活方式、心理健康、女性向 |
| `cream-pastel` | 奶油白豆沙粉抹茶绿暖灰绿，温柔磨砂 | 烘焙、母婴、生活美学 |
| `dreamy-romance` | 雾紫樱花粉星空蓝奶油白，治愈浪漫 | 婚礼、情感话题、女性内容 |
| `dreamy-pink-gradient` | 淡樱粉雾紫蓝深靛蓝三色渐变 | 时尚、美妆、少女向内容 |
| `healing-color-card` | 薰衣草紫暖桃米薄荷绿，情绪疗愈 | 心理咨询、冥想、自我成长 |
| `macaron-mist` | 薄荷绿粉珊瑚薰衣草紫，柔雾甜梦 | 甜品、时尚、少女向品牌 |
| `mint-fresh` | 浅薄荷青豆沙绿灰绿，清新自然 | 健康、环保、护肤品牌 |
| `handdrawn-watercolor` | 手绘水彩绘本，天蓝米白橘粉 | 儿童教育、故事分享、艺术 |
| `children-warm-orange` | 儿童节绘本风，暖橙草绿粉嫩点缀 | 亲子、教育、节日活动 |
| `summer-warm-color` | 天空蓝阳光草地绿温暖阳光黄，夏日晴朗 | 夏季活动、旅游、户外活动 |
| `starry-dust` | 星屑柔光童话风，雾紫香槟粉星空蓝 | 童话、儿童、梦幻主题 |

#### 活力撞色 / 大胆风格

| name | description | when to use |
|---|---|---|
| `dopamine-clash` | 淡紫亮绿玫粉几何撞色，明快活泼 | 年轻品牌、潮流文化、创意行业 |
| `premium-color-blocking` | 大胆克制撞色，时尚编辑大片感 | 高端时尚、品牌合作、创意提案 |
| `cobalt-sunshine` | 明黄钴蓝高饱和互补撞色，活力专业 | 科技+创意、产品发布、活力品牌 |
| `splash-abstract` | 多巴胺泼墨橙红品红紫罗兰青绿亮蓝 | 艺术展览、创意行业、音乐节 |
| `gradient-cosmic` | 深靛蓝暗夜黑金橙色戏剧对比 | 科幻、太空、史诗感主题 |

#### 深色 / 氛围感

| name | description | when to use |
|---|---|---|
| `neon-haze` | 深蓝紫底霓虹弥散光，氛围拉满 | 音乐、夜生活、潮流、派对 |
| `burgundy-premium` | 勃艮第红玫瑰金黑，奢华精致 | 高端品牌、红酒、奢侈品 |
| `starlight-fireworks` | 深海军蓝暖焰橙对角分界，星河烟火 | 年终总结、庆典、里程碑 |
| `gold-ivory` | 鎏金棕象牙白，古典奢华质感 | 高端品牌、文化展览、艺术 |
| `olive-elegant` | 深橄榄绿奶白绿，古典杂志高级稳重 | 品牌故事、文化、高端汇报 |

#### 商务 / 专业

| name | description | when to use |
|---|---|---|
| `blue-white-chart` | 蓝白商务图表风，理性秩序感强 | 企业经营分析、数据报告、BI |
| `industrial-kaizen` | 表格即视觉，严密行列网格分割线 | 现代周报、数据汇报、精益管理 |
| `classic-duo-blue` | 暖米黄深海蓝双色，书卷气高级 | 教育、学术、文化类汇报 |
| `orange-sea` | 晴空蓝柔杏白落日橙自然渐变 | 旅游、户外、生活方式 |
| `amber-aurora` | 扁豆紫蜜陀僧暖色国风渐变 | 文化、艺术、品牌故事 |
| `hand-drawn-autumn` | 手绘秋日旅行手账，温暖松弛 | 旅行分享、个人随笔、秋季主题 |
| `mountain-green-literary` | 深绿山峦黄绿草地，山野文艺绘本 | 户外、自然教育、文艺分享 |

## How to apply

```html
<link rel="stylesheet" id="theme-link" href="../assets/themes/aurora.css">
```

Or enable `T`-cycling by listing themes on the body:

```html
<body data-themes="minimal-white,aurora,catppuccin-mocha" data-theme-base="../assets/themes/">
```

## How to extend

Copy an existing theme, rename it, and override only the variables you want to
change. Keep each theme under ~200 lines. Prefer adjusting tokens to adding
new selectors.
