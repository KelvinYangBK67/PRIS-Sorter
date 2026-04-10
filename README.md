# PRIS

中文 | [English](#english)

相關文件：
- [CONTRIBUTING.md](./CONTRIBUTING.md)
- [CONTRIBUTING（中文）](./CONTRIBUTING.md#中文)
- [CONTRIBUTING (English)](./CONTRIBUTING.md#english)

## 中文

PRIS 是一個以 Windows 為主的一鍵檔案整理工具，提供簡單 GUI。

本工程使用 Codex 協助開發。

### V1 目標

建立一個穩定可用的 `.exe`，讓使用者可以：

1. 手動選取輸入資料夾。
2. 依可編輯規則先預覽搬移結果。
3. 安全執行搬移到按日期分層的目標資料夾。

### 目前 V1 功能

1. 遞迴掃描輸入資料夾中的所有檔案。
2. 規則比對採「由上到下，命中第一條即停止」。
3. 日期來源支援檔名解析，失敗時可回退檔案時間。
4. 依日期格式產生子目錄（例如 `%Y\\%m`）。
5. 目標同名衝突自動改名（`__001`、`__002`...）。
6. 支援預覽模式與執行模式。
7. GUI 可編輯規則並儲存至 `config/rules.json`。

### 專案結構

```text
src/pris_sorter/       # 應用程式原始碼
tests/                 # 測試
scripts/               # 開發/打包腳本
config/rules.json      # 規則設定
```

### 開發需求

1. Windows 10/11
2. Python 3.11+（可在 `PATH` 使用）
3. Git

### 快速啟動（PowerShell）

```powershell
.\scripts\setup_dev.ps1
.\scripts\run_dev.ps1
```

### 打包 EXE

```powershell
.\scripts\build_exe_cxfreeze.ps1
```

或使用批次檔：

```bat
scripts\build_exe_cxfreeze.bat
```

### 規則補充

`date_source` 支援：

1. `filename_or_mtime`
2. `filename`
3. `mtime`
4. `ctime`
5. `capture_or_mtime`

常見檔名日期解析例子：

1. `IMG_20260121_211623.jpg` -> `2026/01`
2. `photo_2026-01-21.png` -> `2026/01`

## English

PRIS is a Windows-first one-click file sorting tool with a simple GUI.

This project is developed with assistance from Codex.

### V1 Goal

Build a stable `.exe` that lets users:

1. Select an input folder manually.
2. Preview file moves based on editable rules.
3. Execute safe moves into date-based target folders.

### Current V1 Features

1. Recursive file scan of the selected input folder.
2. Rule-based matching with first-match-wins logic.
3. Date source from filename parsing with fallback to file time.
4. Destination path generation with date subfolders (for example `%Y\\%m`).
5. Collision-safe rename (`__001`, `__002`, ...).
6. Preview mode and execution mode.
7. GUI rule editing and save to `config/rules.json`.

### Project Layout

```text
src/pris_sorter/       # App source code
tests/                 # Tests
scripts/               # Dev/build scripts
config/rules.json      # Rule configuration
```

### Dev Prerequisites

1. Windows 10/11
2. Python 3.11+ installed and available in `PATH`
3. Git

### Quick Start (PowerShell)

```powershell
.\scripts\setup_dev.ps1
.\scripts\run_dev.ps1
```

### Build EXE

```powershell
.\scripts\build_exe_cxfreeze.ps1
```

Or use the batch wrapper:

```bat
scripts\build_exe_cxfreeze.bat
```

### Rule Notes

`date_source` supports:

1. `filename_or_mtime`
2. `filename`
3. `mtime`
4. `ctime`
5. `capture_or_mtime`

Filename date parser supports common patterns like:

1. `IMG_20260121_211623.jpg` -> `2026/01`
2. `photo_2026-01-21.png` -> `2026/01`




## License

This project is licensed under the MIT License. See [LICENSE](./LICENSE).

