"""Addım 4: ölçü cədvəllərinin yüklənməsi (dim_date, dim_branch, dim_item, dim_person).

Bütün yazma sorğuları parametrlidir (:ad); heç yerdə sətir birləşdirmə yoxdur.
Skript təkrar işlədilə bilər: əvvəl cədvəllər boşaldılır, sonra yenidən doldurulur.
"""
import sys
from datetime import date

import pandas as pd
from sqlalchemy import create_engine, text

SID = int(sys.argv[1]) if len(sys.argv) > 1 else 2026201205
engine = create_engine("duckdb:///kinoteatr.duckdb")

# tarixçənin başlanğıc/son tarixi: sonsuz tarix SCD 2 üçün "hələ də qüvvədədir" deməkdir
OPEN_END = date(9999, 12, 31)
MONTHS = ["Yanvar", "Fevral", "Mart", "Aprel", "May", "İyun",
          "İyul", "Avqust", "Sentyabr", "Oktyabr", "Noyabr", "Dekabr"]

# DELETE üçün cədvəl adları parametrləşdirilə bilmir -> icazəli siyahı (allowlist)
TABLES = ["fact_ticket_sales", "dim_person", "dim_item", "dim_branch", "dim_date"]


def read(name: str) -> pd.DataFrame:
    return pd.read_csv(f"kinoteatr_{name}_{SID}.csv")


people, items, events, changes = (read(n) for n in ("people", "items", "events", "changes"))
events["event_date"] = pd.to_datetime(events["event_date"])
start, end = events["event_date"].min().date(), events["event_date"].max().date()

# --- dim_date: data aralığındakı hər gün ---
days = pd.date_range(start, end, freq="D")
date_rows = [
    {"k": int(d.strftime("%Y%m%d")), "d": d.date(), "y": d.year, "q": d.quarter,
     "m": d.month, "mn": MONTHS[d.month - 1], "dow": d.isoweekday(),
     "we": d.isoweekday() >= 6}
    for d in days
]

# --- dim_branch: hər üç mənbədə rast gələn filiallar ---
branch_names = sorted(set(people["branch"]) | set(events["branch"]) | set(changes["new_branch"]))

with engine.begin() as conn:  # bir tranzaksiya: xəta olsa hamısı ləğv olunur
    for t in TABLES:
        conn.execute(text(f"DELETE FROM {t}"))

    conn.execute(text(
        "INSERT INTO dim_date (date_key, full_date, year, quarter, month, month_name, "
        "day_of_week, is_weekend) VALUES (:k, :d, :y, :q, :m, :mn, :dow, :we)"), date_rows)

    conn.execute(text("INSERT INTO dim_branch (branch_name) VALUES (:b)"),
                 [{"b": b} for b in branch_names])

    conn.execute(text(
        "INSERT INTO dim_item (item_id, title, category, price) "
        "VALUES (:item_id, :title, :category, :price)"), items.to_dict("records"))

    # hər tamaşaçının ilk (başlanğıc) versiyası: data aralığının əvvəlindən açıq tarixə qədər
    person_rows = [{**r, "vf": start, "vt": OPEN_END} for r in people.to_dict("records")]
    conn.execute(text(
        "INSERT INTO dim_person (person_id, name, branch, plan, valid_from, valid_to, is_current) "
        "VALUES (:person_id, :name, :branch, :plan, :vf, :vt, TRUE)"), person_rows)

# --- sətir sayları (hesabat üçün) ---
with engine.connect() as conn:
    print(f"Data aralığı: {start} -> {end}")
    for t in TABLES:
        n = conn.execute(text(f"SELECT COUNT(*) FROM {t}")).scalar()
        print(f"{t:20s} {n:>8}")