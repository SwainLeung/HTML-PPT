# 方法栈（SDD / DDD / BDD / TDD）

项目：`html-ppt`　｜　由 `vibe-delivery/scripts/enable_method_stack.py` 注入。

## 分层

| 分级 | 适用 | 必需产物 |
|---|---|---|
| T0 | 文档/格式，≤2 文件 ≤30 行 | 变更说明 |
| T1 | 单一上下文行为变更 | `spec`（L2）/`ddd`/`feature`/`tasks`/`trace`/`evidence/tdd.json` |
| T2 | 资金、权限、迁移、真值 | T1 + `oracle/` + `mutants.json` + `decisions/` |

## 四层

- **SDD**：`.specify/memory/constitution.md` + `specs/<feature>/spec.md`；无 `NEEDS CLARIFICATION`。
- **DDD**：每个变更声明上下文、统一语言、不变量；不变量必须有测试。
- **BDD**：`features/*.feature`，`@req`/`@test` 映射真实测试名。
- **TDD**：RED→GREEN，测试哈希一致；`evidence/tdd.json`。

## 目录

```text
.specify/memory/constitution.md
specs/<feature>/{spec,plan,tasks}.md + checklists/requirements.md
governance/
  METHOD-STACK.md
  ddd/context-map.json
  templates/{ddd.json,feature.feature,tdd.json,trace.json}
  changes/<CHANGE-ID>/...
scripts/sdd_check.py
scripts/governance_selfcheck.py
```

## 机检

```powershell
python scripts/sdd_check.py
python scripts/governance_selfcheck.py
```

首次接入允许 0 feature / 0 变更包（warning）；设置 `SDD_STRICT=1` 与 `METHOD_STACK_STRICT=1` 后变为失败。

## 第一个变更

```powershell
python "D:\AI coding\vibe-delivery\scripts\onboard_project.py" --root . --id PILOT-<PROJECT>-001 --tier T1 --write
```

然后按 `governance/templates/` 填充，先 RED 再 GREEN。
