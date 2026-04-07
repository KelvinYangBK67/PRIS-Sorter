from __future__ import annotations

import re
import shutil
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from pris_sorter.models import MatchResult, Rule

DATE_PATTERNS = [
    re.compile(r"(?P<year>20\d{2})(?P<month>0[1-9]|1[0-2])(?P<day>0[1-9]|[12]\d|3[01])"),
    re.compile(r"(?P<year>20\d{2})[-_](?P<month>0[1-9]|1[0-2])[-_](?P<day>0[1-9]|[12]\d|3[01])"),
]


@dataclass
class PlanSummary:
    matched: int = 0
    unmatched: int = 0
    moved: int = 0


def scan_files(root: Path) -> list[Path]:
    return [p for p in root.rglob("*") if p.is_file()]


def matches_rule(path: Path, rule: Rule) -> tuple[bool, str]:
    name = path.name
    suffix = path.suffix.lower()
    full = str(path).lower()

    if not rule.enabled:
        return False, "disabled"
    if rule.use_filename_prefix and rule.filename_prefix and not name.startswith(rule.filename_prefix):
        return False, "prefix"
    if rule.use_filename_contains and rule.filename_contains and not all(x in name for x in rule.filename_contains):
        return False, "filename_contains"
    if rule.use_extensions and rule.extensions and suffix not in {x.lower() for x in rule.extensions}:
        return False, "extension"
    if rule.use_source_path_contains and rule.source_path_contains and not all(x.lower() in full for x in rule.source_path_contains):
        return False, "source_path_contains"
    return True, "matched"


def parse_date_from_filename(path: Path) -> datetime | None:
    stem = path.stem
    for pattern in DATE_PATTERNS:
        m = pattern.search(stem)
        if not m:
            continue
        try:
            return datetime(
                year=int(m.group("year")),
                month=int(m.group("month")),
                day=int(m.group("day")),
            )
        except ValueError:
            continue
    return None


def get_file_datetime(path: Path, rule: Rule) -> datetime:
    if rule.date_source == "ctime":
        return datetime.fromtimestamp(path.stat().st_ctime)
    if rule.date_source == "mtime":
        return datetime.fromtimestamp(path.stat().st_mtime)
    if rule.date_source in {"filename", "filename_or_mtime", "capture_or_mtime"}:
        parsed = parse_date_from_filename(path)
        if parsed is not None:
            return parsed
    return datetime.fromtimestamp(path.stat().st_mtime)


def build_destination(path: Path, rule: Rule, base_target_dir: str) -> Path:
    dt = get_file_datetime(path, rule)
    subdir = dt.strftime(rule.date_output_format or "%Y\\%m")
    return Path(base_target_dir) / Path(subdir) / path.name


def resolve_collision(destination: Path) -> Path:
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent
    index = 1
    while True:
        candidate = parent / f"{stem}__{index:03d}{suffix}"
        if not candidate.exists():
            return candidate
        index += 1


def build_plan(
    files: list[Path],
    rules: list[Rule],
    default_target_dir: str = "",
    source_root: Path | None = None,
    unmatched_policy: str = "skip",
    unmatched_custom_name: str = "misc",
) -> tuple[list[MatchResult], PlanSummary]:
    results: list[MatchResult] = []
    summary = PlanSummary()

    for f in files:
        matched = False
        for rule in rules:
            ok, reason = matches_rule(f, rule)
            if not ok:
                continue

            # If no rule target/default target, use original path as base.
            effective_target = (rule.target_base_dir or "").strip() or default_target_dir.strip() or str(f.parent)
            dest = build_destination(f, rule, effective_target)
            dest = resolve_collision(dest)
            results.append(MatchResult(source=f, matched_rule_name=rule.name, destination=dest, action="move", reason=reason))
            matched = True
            summary.matched += 1
            break

        if matched:
            continue

        if unmatched_policy in {"misc", "custom"}:
            folder_name = "misc" if unmatched_policy == "misc" else (unmatched_custom_name.strip() or "misc")
            base_target = default_target_dir.strip() or str(source_root or f.parent)
            dest = Path(base_target) / folder_name / f.name
            dest = resolve_collision(dest)
            results.append(MatchResult(source=f, matched_rule_name=None, destination=dest, action="move", reason="unmatched_to_bucket"))
            summary.matched += 1
        else:
            results.append(MatchResult(source=f, matched_rule_name=None, destination=None, action="skip", reason="no_rule_matched"))
            summary.unmatched += 1

    return results, summary


def execute_plan(results: list[MatchResult]) -> PlanSummary:
    summary = PlanSummary()
    for item in results:
        if item.action != "move" or item.destination is None:
            summary.unmatched += 1
            continue

        item.destination.parent.mkdir(parents=True, exist_ok=True)
        final_destination = resolve_collision(item.destination)
        shutil.move(str(item.source), str(final_destination))
        item.destination = final_destination
        summary.moved += 1

    return summary


def cleanup_empty_directories(root: Path, remove_root: bool = True) -> int:
    removed = 0
    if not root.exists() or not root.is_dir():
        return removed

    ignorable_files = {"thumbs.db", "desktop.ini", ".ds_store"}
    changed = True
    while changed:
        changed = False
        dirs = [root] + sorted((p for p in root.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True)
        for d in dirs:
            if d == root and not remove_root:
                continue
            try:
                entries = list(d.iterdir())
            except OSError:
                continue

            non_ignorable = []
            for e in entries:
                if e.is_file() and e.name.lower() in ignorable_files:
                    try:
                        e.unlink()
                    except OSError:
                        non_ignorable.append(e)
                else:
                    non_ignorable.append(e)

            if non_ignorable:
                continue
            try:
                d.rmdir()
                removed += 1
                changed = True
            except OSError:
                continue

    return removed