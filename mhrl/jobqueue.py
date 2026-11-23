"""SQLite job queue. New work arrives as JSON files dropped in inbox/:

    {"jobs": [{"key": "lshade/f15/d20/eval/default", "kind": "eval",
               "params": {...}, "depends": ["other/key"], "priority": 100}, ...]}

Keys are unique; re-submitting an existing key is ignored unless the file sets
"replace": true (which resets that job to pending).
"""
import json
import sqlite3
import time

from .config import INBOX, STATE

DB = STATE / "queue.db"


def connect():
    c = sqlite3.connect(DB, timeout=30)
    c.row_factory = sqlite3.Row
    c.execute("""CREATE TABLE IF NOT EXISTS jobs (
        key TEXT PRIMARY KEY, kind TEXT, params TEXT, depends TEXT, priority INTEGER,
        status TEXT, attempts INTEGER DEFAULT 0, created REAL, started REAL,
        finished REAL, message TEXT)""")
    return c


def ingest_inbox():
    added = 0
    for f in sorted(INBOX.glob("*.json")):
        try:
            spec = json.loads(f.read_text())
        except Exception as e:
            f.rename(f.with_suffix(".bad"))
            print(f"[queue] bad inbox file {f.name}: {e}", flush=True)
            continue
        replace = spec.get("replace", False)
        with connect() as c:
            for j in spec.get("jobs", []):
                row = (j["key"], j["kind"], json.dumps(j.get("params", {})),
                       json.dumps(j.get("depends", [])), int(j.get("priority", 50)),
                       "pending", 0, time.time())
                verb = "INSERT OR REPLACE" if replace else "INSERT OR IGNORE"
                cur = c.execute(f"{verb} INTO jobs (key, kind, params, depends, priority, status,"
                                f" attempts, created) VALUES (?,?,?,?,?,?,?,?)", row)
                added += cur.rowcount
        f.rename(INBOX / "processed" / f.name)
    return added


def reset_running():
    with connect() as c:
        c.execute("UPDATE jobs SET status='pending' WHERE status='running'")


def next_job():
    with connect() as c:
        done = {r["key"] for r in c.execute("SELECT key FROM jobs WHERE status='done'")}
        for r in c.execute("SELECT * FROM jobs WHERE status='pending' "
                           "ORDER BY priority DESC, created ASC, key ASC"):
            if all(d in done for d in json.loads(r["depends"])):
                return dict(r)
    return None


def mark(key, status, message=None):
    with connect() as c:
        if status == "running":
            c.execute("UPDATE jobs SET status=?, started=?, attempts=attempts+1 WHERE key=?",
                      (status, time.time(), key))
        else:
            c.execute("UPDATE jobs SET status=?, finished=?, message=? WHERE key=?",
                      (status, time.time(), message, key))


def get(key):
    with connect() as c:
        r = c.execute("SELECT * FROM jobs WHERE key=?", (key,)).fetchone()
        return dict(r) if r else None


def all_jobs():
    with connect() as c:
        return [dict(r) for r in c.execute("SELECT * FROM jobs ORDER BY priority DESC, created")]
