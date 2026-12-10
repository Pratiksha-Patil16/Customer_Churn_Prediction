
import sqlite3
import json

from pathlib import Path
from datetime import datetime, timezone


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DB_PATH = PROJECT_ROOT / "Backend" / "database" / "predictions.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                customer_input TEXT NOT NULL,
                prediction_output TEXT NOT NULL
            )
        """)


def save_prediction(customer_input, prediction_output):
    created_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO predictions
            (created_at, customer_input, prediction_output)
            VALUES (?, ?, ?)
            """,
            (
                created_at,
                json.dumps(customer_input),
                json.dumps(prediction_output)
            )
        )


def get_recent_predictions(limit=10):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute(
            """
            SELECT id, created_at, customer_input, prediction_output
            FROM predictions
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    results = []

    for row in rows:
        results.append({
            "id": row["id"],
            "created_at": row["created_at"],
            "customer_input": json.loads(row["customer_input"]),
            "prediction_output": json.loads(row["prediction_output"])
        })

    return results
