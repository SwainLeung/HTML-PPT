# 系统论盲点与执行链加固说明

## 1. 先定义系统，而不是只定义脚本

HTML PPT Studio 的最小闭环是：

```text
输入约束
  ↓
模板/主题选择
  ↓
内容生成
  ↓
结构验证 ──失败──→ 日志 + manifest + 修复
  ↓
浏览器渲染
  ↓
人工验收
  ↓
交付/反馈
```

过去的盲点是把“Python 进程结束”当成“系统成功”。现在成功必须同时满足：生成完成、引用可解析、slide 结构完整、notes/runtime 存在、报告可追溯。

## 2. 主要系统论盲点

| 盲点 | 后果 | 加固方式 |
|---|---|---|
| 只看单点成功 | 脚本成功但浏览器白屏 | 生成后强制结构验证 |
| 没有反馈回路 | 同一个错误重复发生 | 保存 run manifest、日志和 checklist |
| 没有状态机 | 失败、重试、完成状态混在一起 | `running/passed/failed` 明确记录 |
| 没有并发边界 | 两次运行互相覆盖 output | `.pipeline.lock` 单运行锁 |
| 没有输入/输出契约 | 相对路径、notes、runtime 缺失到最后才发现 | `validate_deck.py` 质量门 |
| 产物污染源码 | 下次运行误读旧截图/旧 deck | `.gitignore` 隔离 output 与缓存 |
| 只会重跑不会恢复 | 失败后覆盖最近一次好结果 | 原子报告、保留日志、禁止静默删除 |

## 3. 可操作命令

验证单个 deck：

```powershell
python .\build\scripts\validate_deck.py `
  .\templates\single-page\kpi-grid.html `
  --report .\output\.pipeline\kpi-grid.validation.json
```

运行生成、验证并记录 manifest：

```powershell
python .\build\scripts\pipeline.py --generate
```

只验证指定产物：

```powershell
python .\build\scripts\pipeline.py `
  --deck .\output\ppt-a\index.html `
  --deck .\output\ppt-b\index.html `
  --strict
```

## 4. 恢复原则

1. 先读取 `output/.pipeline/<run-id>/run.json`。
2. 根据 `generation.log` 和 validation report 判断失败阶段。
3. 只修复失败阶段，不盲目清空 `output/`。
4. 修复后重新生成新的 run-id，保留旧报告用于比较。
5. 人工验收通过后再提交 Git，提交中不包含运行产物和临时缓存。

## 5. 尚未解决的问题

- 跨平台 headless Chrome/Chromium/Edge 定位和沙箱参数仍需统一。
- 视觉回归、字体回归和动画时序目前仍需人工验收。
- 生成器还没有基于输入哈希的缓存和增量构建。
- 内容事实、版权和受众适配不能由结构校验替代。

## 6. 版面安全区

系统默认把 1920×1080 画布的左右 `160px`、上下 `96px` 定义为信息禁入区。文字、图片、图表、图标、页码和交互控件不得进入该区域；纯背景可以出血。

安全区内容边界：

```text
x = 160px … 1760px
y = 96px  … 984px
```

推荐在每页使用：

```css
.safe-zone { position: absolute; inset: 8.89vh 8.33vw; }
```

这条规则解决了投影裁切、浏览器窗口缩放、导出边界和视觉呼吸空间不足等系统性风险。详细标准见 [references/safe-area.md](references/safe-area.md)。
