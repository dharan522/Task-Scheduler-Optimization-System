from __future__ import annotations
import csv
from pathlib import Path
from typing import Dict, List


def save_csv(timeline: List[Dict], output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    if not timeline:
        return
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(timeline[0].keys()))
        writer.writeheader()
        writer.writerows(timeline)


def save_text_report(summary: Dict, output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    lines = ["Task Scheduler Optimization Report", "=" * 42]
    for key, value in summary.items():
        lines.append(f"{key.replace('_', ' ').title()}: {value}")
    Path(output_path).write_text("\n".join(lines), encoding="utf-8")
