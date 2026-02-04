try:
    # Prefer the pysqlite3 package (binary wheel) when available
    from pysqlite3 import dbapi2 as dbapi2
except Exception:
    # Fallback to system sqlite3 (may raise if _sqlite3 missing)
    from sqlite3 import dbapi2 as dbapi2

# Re-export the DB-API 2.0 symbols so `import sqlite3` behaves as expected
from pysqlite3.dbapi2 import *  # type: ignore

# Expose sqlite version
try:
    sqlite_version = dbapi2.sqlite_version
except Exception:
    sqlite_version = None
