"""Addım 6: fakt cədvəlinin yüklənməsi (SCD 2-dən sonra işlədilir).

Hər satış sətri tamaşaçının satış tarixində qüvvədə olan versiyasına (person_key) bağlanır.
Bütün sorğular parametrlidir. Təkrar işlədilə bilər (əvvəl fakt cədvəli boşaldılır).
"""
import sys

import pandas as pd
from sqlalchemy import create_engine, text

SID = int(sys.argv[1]) if len(sys.argv) > 1 else 2026201205
engine = create_engine("duckdb:///kinoteatr.duckdb")
TABLES = ["dim_date", "dim_branch", "dim_item", "dim_person", "fact_ticket_sales"]

events = pd.read_csv(f"kinoteatr_events_{SID}.csv", parse_dates=["event_date"])

with engine.connect() as conn:
    person = pd.read_sql(text("SELECT person_key, person_id, valid_from FROM dim_person"), conn,
                         parse_dates=["valid_from"])
    item = pd.read_sql(text("SELECT item_key, item_id, price FROM dim_item"), conn)
    branch = pd.read_sql(text("SELECT branch_key, branch_name FROM dim_branch"), conn)

# tarix sütunlarının vahidi eyni olsun (merge_asof bunu tələb edir)
events["event_date"] = events["event_date"].astype("datetime64[ns]")
person["valid_from"] = person["valid_from"].astype("datetime64[ns]")

# 1) satış tarixində qüvvədə olan tamaşaçı versiyası: valid_from <= event_date olan ən son versiya
events = events.sort_values("event_date")
person = person.sort_values("valid_from")
df = pd.merge_asof(events, person, left_on="event_date", right_on="valid_from",
                   by="person_id", direction="backward")
# 2) film və filial açarları
df = df.merge(item, on="item_id", how="left").merge(
    branch, left_on="branch", right_on="branch_name", how="left")

# yoxlama: heç bir sətir açarsız qalmasın
for col in ("person_key", "item_key", "branch_key"):
    if df[col].isna().any():
        sys.exit(f"Xəta: {col} tapılmayan sətirlər var")

df["date_key"] = df["event_date"].dt.strftime("%Y%m%d").astype(int)
df["amount"] = (df["quantity"] * df["price"]).round(2)

cols = ["event_id", "date_key", "person_key", "item_key", "branch_key", "quantity", "price", "amount"]
rows = df[cols].rename(columns={"price": "unit_price"}).to_dict("records")

with engine.begin() as conn:
    conn.execute(text("DELETE FROM fact_ticket_sales"))
    conn.execute(text(
        "INSERT INTO fact_ticket_sales (event_id, date_key, person_key, item_key, branch_key, "
        "quantity, unit_price, amount) "
        "VALUES (:event_id, :date_key, :person_key, :item_key, :branch_key, "
        ":quantity, :unit_price, :amount)"), rows)

with engine.connect() as conn:
    print("Sətir sayları:")
    for t in TABLES:
        n = conn.execute(text(f"SELECT COUNT(*) FROM {t}")).scalar()
        print(f"  {t:20s} {n:>8}")
    s = conn.execute(text("SELECT SUM(quantity), SUM(amount) FROM fact_ticket_sales")).one()
    print(f"Cəmi bilet: {s[0]} | cəmi gəlir: {s[1]}")