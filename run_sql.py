"""İstifadə: python run_sql.py queries/xxx.sql [--rows N] [--write]
Sorğunu işə salır və nəticəni çap edir.
  --rows N  yalnız ilk N sətri göstərir
  --write   CREATE/DROP kimi bazanı dəyişdirən sorğular üçün
EXPLAIN ANALYZE əvvəl bir dəfə "isınma" üçün boş işlədilir (ilk işə salma həmişə daha yavaşdır)."""
import sys

import duckdb

args = sys.argv[1:]
write = "--write" in args
rows = int(args[args.index("--rows") + 1]) if "--rows" in args else None

con = duckdb.connect("kinoteatr.duckdb", read_only=not write)
sql = open(args[0], encoding="utf-8").read()

if sql.lstrip().upper().startswith("EXPLAIN"):
    con.sql(sql).fetchall()          # isınma işə salması, nəticəsi atılır

res = con.sql(sql)
if res is None:
    print("OK")
    sys.exit()
df = res.df()
if list(df.columns) == ["explain_key", "explain_value"]:
    print(df["explain_value"].iloc[0])   # plan olduğu kimi çap olunur
else:
    print(df.head(rows).to_string(index=False))
    if rows and len(df) > rows:
        print(f"... (cəmi {len(df)} sətir)")