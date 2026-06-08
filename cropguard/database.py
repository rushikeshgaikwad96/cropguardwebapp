"""SQLite persistence for scan history."""

from __future__ import annotations

import csv
import io
import logging
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator

from cropguard.config import HISTORY_LIMIT

logger = logging.getLogger(__name__)


@contextmanager
def _connection(db_path: Path) -> Iterator[sqlite3.Connection]:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path, timeout=5.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
        conn.execute("PRAGMA busy_timeout=5000")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _migrate_schema(conn: sqlite3.Connection) -> None:
    columns = {row[1] for row in conn.execute("PRAGMA table_info(scans)")}
    if not columns:
        return
    if "class_key" not in columns:
        conn.execute("ALTER TABLE scans ADD COLUMN class_key TEXT")
    if "created_at" not in columns:
        conn.execute("ALTER TABLE scans ADD COLUMN created_at TEXT")
        conn.execute(
            "UPDATE scans SET created_at = date WHERE created_at IS NULL OR created_at = ''"
        )


def init_db(db_path: Path, legacy_path: Path | None = None) -> None:
    if legacy_path and legacy_path.is_file() and not db_path.exists():
        import shutil

        db_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(legacy_path, db_path)

    with _connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS scans (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                date       TEXT NOT NULL,
                crop       TEXT NOT NULL,
                disease    TEXT NOT NULL,
                class_key  TEXT,
                conf       REAL NOT NULL,
                severity   TEXT
            )
            """
        )
        _migrate_schema(conn)
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_scans_created ON scans(created_at DESC)"
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS feedback (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                scan_id    INTEGER,
                helpful    INTEGER NOT NULL,
                comment    TEXT,
                created_at TEXT NOT NULL
            )
            """
        )


def save_scan(
    db_path: Path,
    *,
    crop: str,
    disease: str,
    class_key: str,
    conf: float,
    severity: str,
) -> None:
    now = datetime.now()
    with _connection(db_path) as conn:
        conn.execute(
            """
            INSERT INTO scans (created_at, date, crop, disease, class_key, conf, severity)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                now.isoformat(timespec="seconds"),
                now.strftime("%d %b %Y %H:%M"),
                crop,
                disease,
                class_key,
                conf,
                severity,
            ),
        )


def get_history(db_path: Path, limit: int = HISTORY_LIMIT) -> list[dict[str, Any]]:
    with _connection(db_path) as conn:
        rows = conn.execute(
            """
            SELECT id, created_at, date, crop, disease, class_key, conf, severity
            FROM scans
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]


def get_history_stats(db_path: Path) -> dict[str, Any]:
    with _connection(db_path) as conn:
        row = conn.execute(
            """
            SELECT 
                COUNT(*) as total,
                SUM(CASE WHEN disease NOT LIKE '%healthy%' THEN 1 ELSE 0 END) as diseases,
                AVG(conf) as avg_conf
            FROM scans
            """
        ).fetchone()

    if not row or row["total"] == 0:
        return {
            "total": 0,
            "diseases": 0,
            "healthy": 0,
            "avg_conf": 0.0,
        }

    total = row["total"]
    diseases = row["diseases"] or 0
    return {
        "total": total,
        "diseases": diseases,
        "healthy": total - diseases,
        "avg_conf": float(row["avg_conf"] or 0.0),
    }


def clear_history(db_path: Path) -> int:
    with _connection(db_path) as conn:
        cur = conn.execute("DELETE FROM scans")
        return cur.rowcount


def export_history_csv(db_path: Path) -> str:
    history = get_history(db_path, limit=10_000)
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(
        ["id", "date", "crop", "disease", "class_key", "confidence_pct", "severity"]
    )
    for row in history:
        writer.writerow(
            [
                row["id"],
                row["date"],
                row["crop"],
                row["disease"],
                row.get("class_key", ""),
                f"{row['conf']:.1f}",
                row.get("severity") or "",
            ]
        )
    return buffer.getvalue()


def get_last_scan_id(db_path: Path) -> int | None:
    with _connection(db_path) as conn:
        row = conn.execute("SELECT id FROM scans ORDER BY id DESC LIMIT 1").fetchone()
    return int(row["id"]) if row else None


def save_feedback(
    db_path: Path,
    *,
    scan_id: int | None,
    helpful: bool,
    comment: str = "",
) -> None:
    with _connection(db_path) as conn:
        conn.execute(
            """
            INSERT INTO feedback (scan_id, helpful, comment, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                scan_id,
                1 if helpful else 0,
                comment[:500],
                datetime.now().isoformat(timespec="seconds"),
            ),
        )


def get_feedback_stats(db_path: Path) -> dict[str, Any]:
    with _connection(db_path) as conn:
        rows = conn.execute(
            "SELECT helpful, COUNT(*) AS c FROM feedback GROUP BY helpful"
        ).fetchall()
    helpful = sum(r["c"] for r in rows if r["helpful"] == 1)
    not_helpful = sum(r["c"] for r in rows if r["helpful"] == 0)
    total = helpful + not_helpful
    return {
        "total": total,
        "helpful": helpful,
        "satisfaction_pct": round(helpful / total * 100, 1) if total else 0.0,
    }
