# Content Analysis — 从"嘴"到"手"

## Version A（电商运营视角）

**核心叙事线：** 五个转变 → 管理者/员工行动 → 角色×Agent匹配表 → 五步法落地案例 → 结语

**页面结构推演：**

| 页序 | 内容类型 | 推荐模板 | 理由 |
|------|---------|---------|------|
| Cover | 标题+副标题 | `cover.html` | PPT 首页 |
| 目录 | 4大章节 | `toc.html` | 导航页 |
| 过渡 | 一、五个核心转变 | `section-divider.html` | 章节分隔 |
| 转变1 | 旧模式 vs 新模式对比 | `comparison.html` | 提问-获取 vs 委托-交付 |
| 转变2 | 管理者 vs 员工 双视角 | `two-column.html` | 双栏对比 |
| 转变3 | 单轮对话 → 多步编排 | `process-steps.html` | 流程转变 |
| 转变4 | 提示词工程 → 任务拆解 | `comparison.html` | A vs B 对比 |
| 转变5 | 数据隔离 → 权限治理 | `process-steps.html` | 观念升级 |
| 过渡 | 二、管理者与员工行动 | `section-divider.html` | 章节分隔 |
| 管理者三件事 | 清单 | `bullets.html` 或 `todo-checklist.html` | 3个行动项 |
| 员工三种能力 | 清单 | `bullets.html` | 3种能力 |
| 过渡 | 三、角色×Agent匹配 | `section-divider.html` | 章节分隔 |
| 匹配表 | 5角色×4列表格 | `table.html` | 现成表格数据 |
| 自测清单 | 3条检查 | `todo-checklist.html` | 自测用 |
| 过渡 | 四、五步法案例 | `section-divider.html` | 章节分隔 |
| 五步法 | 步骤1-5 流程 | `process-steps.html` 或 `timeline.html` | 五步流程 |
| 每步详情 | 动作拆解→能力映射→编排→试跑→移交 | `two-column.html` × 5 | 每步左标题右详情 |
| 结语 | 金句 | `big-quote.html` | "Agent，请把这个结果交给我" |
| Thanks | 结束页 | `thanks.html` | 感谢页 |

**预估总页数：** ~22页

**推荐主题：** `corporate-clean` 或 `pitch-deck-vc`（电商运营场景，专业但不过于技术）
**备选主题：** `swiss-grid`（结构化强）、`minimal-white`（安全）

---

## Version B（TUI/GUI Agent 视角）

**核心叙事线：** 从"顾问"到"数字员工" → 思维/观念/操作转变 → 渐进式放权 → 任务类型×Agent匹配 → 个人验证清单 → 结语

**页面结构推演：**

| 页序 | 内容类型 | 推荐模板 | 理由 |
|------|---------|---------|------|
| Cover | 标题+比喻 | `cover.html` | 从"嘴"到"手" |
| 核心比喻 | 顾问 vs 数字员工 | `comparison.html` | 嘴（问答案） vs 手（交结果） |
| 过渡 | 一、三大转变 | `section-divider.html` | 章节分隔 |
| 思维转变 | 管理者/员工双视角 | `two-column.html` | 上下/左右双栏 |
| 观念转变 | 管理者 vs 员工 | `two-column.html` | 同样双栏 |
| 操作转变 | 旧操作 vs 新操作 | `comparison.html` | 四个"旧→新"对比 |
| 过渡 | 二、渐进式放权 | `section-divider.html` | 章节分隔 |
| 渐进放权三步 | 影子→半自动→全自动 | `process-steps.html` | 三步渐进流程 |
| 试点选择 | 三个场景举例 | `bullets.html` | 快速列举 |
| 技能升级 | 三个培训方向 | `bullets.html` | 培训体系 |
| 过渡 | 三、任务类型×Agent | `section-divider.html` | 章节分隔 |
| 任务分类 | IO复杂度三分 | `comparison.html` | 三种任务类型对比 |
| 能力匹配表 | 3类型×4列 | `table.html` | 现成表格 |
| 验证清单 | 4项测试 | `todo-checklist.html` | 实操验证 |
| 结语 | 金句 | `big-quote.html` | "数字管理者" |
| Thanks | 结束页+问句 | `thanks.html` | "说说你最消耗精力的任务？" |

**预估总页数：** ~18页

**推荐主题：** `tokyo-night` 或 `dracula`（偏技术/Agent视角，暗色终端美学）
**备选主题：** `catppuccin-mocha`、`terminal-green`

---

## 两版对比

| 维度 | Version A | Version B |
|------|----------|----------|
| 视角 | 电商运营落地 | TUI/GUI Agent 架构 |
| 基调 | 商业/管理 | 技术/流程 |
| 推荐主题 | `corporate-clean` | `tokyo-night` |
| 页数 | ~22页 | ~18页 |
| 全deck模板 | `pitch-deck`（融资/商业） | `tech-sharing`（技术分享） |
| 特色页面 | 角色×Agent匹配表（5行）、五步法案例 | 渐进式放权三步、IO复杂度分类 |
| 逐字稿适用 | 适合（管理者培训场景） | 适合（技术分享场景） |
