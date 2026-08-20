# HTML PPT Studio 执行清单

状态约定：`[ ]` 待办，`[x]` 已验证，`[!]` 已知风险或需要人工判断。

## 0. 系统边界与输入

- [x] 明确项目根目录、共享 assets、templates、examples、build 和 output 的职责。
- [x] 明确源文件与生成物分离：`output/` 只放产物，不能作为源码依据。
- [ ] 为每个新 deck 建立唯一名称、主题、目标观众和预期页数。
- [ ] 明确外部资源许可证、字体来源和离线可用性。

## 1. 生成前检查

- [ ] 从最接近的模板复制，不从空白 HTML 起步。
- [ ] 主题、布局、动画与内容类型匹配。
- [ ] 每页只有一个 `.slide`，页面内容不依赖隐藏的 presenter-only 文本。
- [ ] 每页都有 `.notes`，需要演讲时使用 presenter-mode 模板。
- [ ] 相对路径、资源目录和输出目录已确认。

## 2. 执行链质量门

- [ ] 运行 `python build/scripts/validate_deck.py <deck> --report <report.json>`。
- [ ] HTML、CSS、JS、字体、图片等本地引用全部存在。
- [ ] `runtime.js` 已加载，键盘导航、主题切换、概览和 presenter 模式可用。
- [ ] 没有重复或缺失的 `data-title`，没有空白 slide。
- [ ] 生成脚本失败时保留 stdout/stderr，不覆盖最近一次可用产物。
- [ ] 使用 `python build/scripts/pipeline.py --generate` 记录一次完整运行。

## 3. 渲染与人工验收

- [ ] 至少渲染封面、内容密集页、图表页、动画页和 presenter 页面。
- [ ] 检查 1920×1080、中文字体、溢出、裁切、对比度和动画首帧。
- [ ] 检查资源加载失败时是否能快速定位到具体文件。
- [ ] 检查前进、后退、Home、End、T、A、F、O、S、N、Esc。
- [ ] 人工确认内容正确性、事实来源和受众适配，不把结构校验当成内容校验。

## 4. 交付、恢复与反馈

- [ ] 交付前保存 `output/.pipeline/<run-id>/run.json` 和 validation report。
- [ ] 记录生成脚本、输入文件、主题、模板和运行时间。
- [ ] ���败时先读取 manifest/log，再重跑；禁止盲目覆盖输出。
- [ ] 需要回滚时保留上一份通过验证的产物和 commit。
- [ ] 将人工发现的问题记录到本清单或 CHANGELOG，不只在聊天记录中保留。

## 当前已知风险

- [!] `build/scripts/render.sh` 仍是 macOS Chrome 路径脚本；跨平台渲染器需要单独适配 Chrome/Chromium/Edge。
- [!] 结构校验不能判断事实准确性、视觉审美、动画节奏和移动端可读性。
- [!] 当前生成器是脚本级幂等，尚未为每个 deck 建立内容哈希与缓存命中策略。
