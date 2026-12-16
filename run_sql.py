"""İstifadə: python run_sql.py queries/xxx.sql  -> sorğunu işə salır, nəticəni çap edir."""
import sys

import duckdb

con = duckdb.connect("kinoteatr.duckdb", read_only=True)
sql = open(sys.argv[1], encoding="utf-8").read()
print(con.sql(sql).df().to_string(index=False))