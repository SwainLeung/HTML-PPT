# CHANGELOG

## [Unreleased] — 2026-08-20

### Added

- `build/scripts/validate_deck.py`：对 HTML、slide、notes、runtime.js 和本地资源执行结构化质量门。
- `build/scripts/pipeline.py`：提供带并发锁、阶段日志、运行 manifest、失败状态和 SHA-256 摘要的执行链。
- `references/safe-area.md`：新增 16:9 HTML PPT 安全留白区标准。
- `CHECKLIST.md`：把生成、验证、渲染、交付、回滚和复盘纳入同一份动态清单。
- `.gitignore`：忽略构建输出、截图、缓存和本地运行状态，避免“产物当源码提交”。

### Changed

- README 增加系统闭环、失败恢复和安全运行约定。
- 所有 deck 默认遵循“背景可出血，内容不出血”的版面边界：左右 160px、上下 96px。
- 运行成功的定义从“脚本退出码为 0”提升为“生成完成且结构验证通过”。

### Fixed / Hardened

- 防止多个生成/验证任务并发写入同一输出链。
- 防止 HTML 引用了不存在的本地 CSS、JS、字体或图片后才在浏览器中暴露问题。
- 防止缺少 speaker notes 或 `runtime.js` 的 deck 进入渲染交付阶段。
- 失败运行保留日志和 manifest，便于恢复和定位，不静默覆盖既有结果。
