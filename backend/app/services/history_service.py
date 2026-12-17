from __future__ import annotations

import csv
import io
import uuid
from collections import deque
from datetime import datetime, timezone
from typing import Any


class HistoryService:
    """Transient in-memory routing log (no lecture text saved to disk)."""

    def __init__(self, max_items: int = 200) -> None:
        self._items: deque[dict[str, Any]] = deque(maxlen=max_items)

    def record(self, prediction: dict[str, Any]) -> dict[str, Any]:
        entry = {
            "id": uuid.uuid4().hex[:10],
            "timestamp": datetime.now(timezone.utc).strftime("%H:%M:%S"),
            **prediction,
        }
        self._items.appendleft(entry)
        return entry

    def list_items(self) -> list[dict[str, Any]]:
        return list(self._items)

    def clear(self) -> None:
        self._items.clear()

    def export_csv(self) -> str:
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(
            [
                "id",
                "timestamp_utc",
                "title",
                "primary_topic",
                "primary_name",
                "confidence_pct",
                "status",
                "top2_topic",
                "top3_topic",
                "word_count",
                "total_latency_ms",
            ]
        )
        for item in self._items:
            top_k = item.get("top_k", [])
            t2 = top_k[1]["code"] if len(top_k) > 1 else ""
            t3 = top_k[2]["code"] if len(top_k) > 2 else ""
            writer.writerow(
                [
                    item["id"],
                    item["timestamp"],
                    item["title"],
                    item["primary_topic"]["code"],
                    item["primary_topic"]["name"],
                    item["primary_topic"]["percentage"],
                    item["status"],
                    t2,
                    t3,
                    item["word_count"],
                    item["latency"]["total_ms"],
                ]
            )
        return buf.getvalue()


history_service = HistoryService()
