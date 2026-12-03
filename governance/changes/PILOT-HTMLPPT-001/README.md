# PILOT-HTMLPPT-001 · 本地资源边界

- 分级：T1
- RED：`06:52:58Z`，`../secret.txt` 存在时仍 passed
- GREEN：`06:53:04Z`，3 tests OK
- 变更：本地引用解析后必须位于 deck 目录内，否则 `escapes deck directory`
- 注：工作区已有 inline runtime 改动一并纳入；对应测试是回归测试，不计作本次 RED
