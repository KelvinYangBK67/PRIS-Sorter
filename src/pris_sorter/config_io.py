from __future__ import annotations

import json
from pathlib import Path

from pris_sorter.models import AppConfig


def load_config(config_path: Path) -> AppConfig:
    if not config_path.exists():
        return AppConfig()

    data = json.loads(config_path.read_text(encoding="utf-8"))
    return AppConfig.from_dict(data)


def save_config(config_path: Path, config: AppConfig) -> None:
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(
        json.dumps(config.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )