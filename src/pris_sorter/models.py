from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class Rule:
    name: str
    enabled: bool = True

    use_filename_prefix: bool = False
    filename_prefix: str = ""

    use_filename_contains: bool = False
    filename_contains: list[str] = field(default_factory=list)

    use_extensions: bool = False
    extensions: list[str] = field(default_factory=list)

    use_source_path_contains: bool = False
    source_path_contains: list[str] = field(default_factory=list)

    target_base_dir: str = ""
    date_source: str = "filename_or_mtime"
    date_output_format: str = "%Y\\%m"

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Rule":
        filename_prefix = str(data.get("filename_prefix", ""))
        filename_contains = [str(x) for x in data.get("filename_contains", [])]
        extensions = [str(x).lower() for x in data.get("extensions", [])]
        source_path_contains = [str(x) for x in data.get("source_path_contains", [])]

        return cls(
            name=str(data.get("name", "Unnamed Rule")),
            enabled=bool(data.get("enabled", True)),
            use_filename_prefix=bool(data.get("use_filename_prefix", bool(filename_prefix))),
            filename_prefix=filename_prefix,
            use_filename_contains=bool(data.get("use_filename_contains", bool(filename_contains))),
            filename_contains=filename_contains,
            use_extensions=bool(data.get("use_extensions", bool(extensions))),
            extensions=extensions,
            use_source_path_contains=bool(data.get("use_source_path_contains", bool(source_path_contains))),
            source_path_contains=source_path_contains,
            target_base_dir=str(data.get("target_base_dir", "")),
            date_source=str(data.get("date_source", "filename_or_mtime")),
            date_output_format=str(data.get("date_output_format", "%Y\\%m")),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "enabled": self.enabled,
            "use_filename_prefix": self.use_filename_prefix,
            "filename_prefix": self.filename_prefix,
            "use_filename_contains": self.use_filename_contains,
            "filename_contains": self.filename_contains,
            "use_extensions": self.use_extensions,
            "extensions": self.extensions,
            "use_source_path_contains": self.use_source_path_contains,
            "source_path_contains": self.source_path_contains,
            "target_base_dir": self.target_base_dir,
            "date_source": self.date_source,
            "date_output_format": self.date_output_format,
        }


@dataclass
class AppConfig:
    version: int = 1
    default_date_fallback: str = "mtime"
    language: str = "zh-TW"
    default_target_dir: str = ""
    cleanup_empty_dirs: bool = False
    unmatched_policy: str = "skip"  # skip | misc | custom
    unmatched_custom_name: str = "misc"
    rules: list[Rule] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "AppConfig":
        return cls(
            version=int(data.get("version", 1)),
            default_date_fallback=str(data.get("default_date_fallback", "mtime")),
            language=str(data.get("language", "zh-TW")),
            default_target_dir=str(data.get("default_target_dir", "")),
            cleanup_empty_dirs=bool(data.get("cleanup_empty_dirs", False)),
            unmatched_policy=str(data.get("unmatched_policy", "skip")),
            unmatched_custom_name=str(data.get("unmatched_custom_name", "misc")),
            rules=[Rule.from_dict(r) for r in data.get("rules", [])],
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "version": self.version,
            "default_date_fallback": self.default_date_fallback,
            "language": self.language,
            "default_target_dir": self.default_target_dir,
            "cleanup_empty_dirs": self.cleanup_empty_dirs,
            "unmatched_policy": self.unmatched_policy,
            "unmatched_custom_name": self.unmatched_custom_name,
            "rules": [rule.to_dict() for rule in self.rules],
        }


@dataclass
class MatchResult:
    source: Path
    matched_rule_name: str | None
    destination: Path | None
    action: str
    reason: str