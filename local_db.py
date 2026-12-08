"""Local SQLite storage; preserves the column order used by the original UI."""
from pathlib import Path
import sqlite3
import json
import mysql.connector
from datetime import datetime, date
ROOT = Path(__file__).resolve().parent
Error = (sqlite3.Error, mysql.connector.Error)
sqlite3.register_converter('date', lambda b: date.fromisoformat(b.decode()))
sqlite3.register_converter('timestamp', lambda b: datetime.fromisoformat(b.decode()))

class Cursor:
    def __init__(self, cur): self.cur = cur
    def execute(self, query, args=()):
        self.cur.execute(query.replace('%s', '?'), args)
        return self
    def __getattr__(self, name): return getattr(self.cur, name)

class Connection:
    def __init__(self):
        self.conn = sqlite3.connect(ROOT/'data'/'project.sqlite3', detect_types=sqlite3.PARSE_DECLTYPES)
        self.closed = False
    def cursor(self, **kwargs): return Cursor(self.conn.cursor())
    def commit(self): self.conn.commit()
    def rollback(self): self.conn.rollback()
    def close(self):
        if not self.closed: self.conn.close(); self.closed=True
    def is_connected(self): return not self.closed

def connect(**ignored):
    config = ROOT / 'data' / 'mysql.json'
    if config.exists():
        return mysql.connector.connect(**json.loads(config.read_text()), connection_timeout=5)
    return Connection()
