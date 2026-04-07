# Contributing

中文 | [English](#english)

相關文件：
- [README.md](./README.md)
- [README（中文）](./README.md#中文)
- [README (English)](./README.md#english)

## 中文

### 分支策略

1. 目前 V1 階段以單人開發為主，先在 `main` 上工作。
2. 每次提交保持小而聚焦。

### Commit 風格

建議使用以下前綴：

- `feat:` 新功能
- `fix:` 錯誤修復
- `chore:` 工具或文件調整
- `refactor:` 不改行為的結構調整

### 本機流程

1. `./scripts/setup_dev.ps1`
2. `./scripts/run_dev.ps1`
3. `./scripts/build_exe_cxfreeze.ps1`

也可用：`scripts/build_exe_cxfreeze.bat`

## English

### Branching

1. For V1, we currently work on `main` (single-developer flow).
2. Keep each commit small and focused.

### Commit Style

Use simple prefixes:

- `feat:` new feature
- `fix:` bug fix
- `chore:` tooling/docs
- `refactor:` structure changes with no behavior change

### Local Workflow

1. `./scripts/setup_dev.ps1`
2. `./scripts/run_dev.ps1`
3. `./scripts/build_exe_cxfreeze.ps1`

Alternative: `scripts/build_exe_cxfreeze.bat`
