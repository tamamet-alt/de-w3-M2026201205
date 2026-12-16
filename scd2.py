"""Addım 5: changes faylını dim_person-a SCD tip 2 kimi tətbiq edir.

Hər real dəyişiklik üçün: köhnə versiya bağlanır (valid_to, is_current=FALSE),
yeni versiya açılır (valid_from = dəyişiklik tarixi, valid_to = 9999-12-31).
Qayda: changes faylındakı hər sətir bir dəyişiklik hadisəsidir və ayrıca versiya yaradır.
Bütün sorğular parametrlidir. Yenidən işlətmək üçün əvvəl load_dims.py işlədin.
"""
import sys
from datetime import date, timedelta

import pandas as pd
from sqlalchemy import create_engine, text

SID = int(sys.argv[1]) if len(sys.argv) > 1 else 2026201205
engine = create_engine("duckdb:///kinoteatr.duckdb")
OPEN_END = date(9999, 12, 31)

changes = pd.read_csv(f"kinoteatr_changes_{SID}.csv", parse_dates=["changed_at"])
changes = changes.sort_values(["person_id", "changed_at"])  # xronoloji sıra vacibdir

applied = skipped = 0
with engine.begin() as conn:
    already = conn.execute(text("SELECT COUNT(*) FROM dim_person WHERE NOT is_current")).scalar()
    if already:
        sys.exit("SCD 2 artıq tətbiq olunub. Əvvəl load_dims.py işlədin, sonra bunu.")

    for ch in changes.itertuples(index=False):
        d = ch.changed_at.date()
        cur = conn.execute(
            text("SELECT name, branch, plan, valid_from FROM dim_person "
                 "WHERE person_id = :p AND is_current"), {"p": ch.person_id}).one()

        if d <= cur.valid_from:   # valid_to >= valid_from CHECK-ini pozmamaq üçün qoruyucu
            skipped += 1
            continue

        # 1) köhnə versiyanı bağla
        conn.execute(
            text("UPDATE dim_person SET valid_to = :vt, is_current = FALSE "
                 "WHERE person_id = :p AND is_current"),
            {"vt": d - timedelta(days=1), "p": ch.person_id})
        # 2) yeni versiyanı aç
        conn.execute(
            text("INSERT INTO dim_person (person_id, name, branch, plan, valid_from, valid_to, is_current) "
                 "VALUES (:p, :n, :b, :pl, :vf, :vt, TRUE)"),
            {"p": ch.person_id, "n": cur.name, "b": ch.new_branch, "pl": ch.new_plan,
             "vf": d, "vt": OPEN_END})
        applied += 1

    total = conn.execute(text("SELECT COUNT(*) FROM dim_person")).scalar()
    current = conn.execute(text("SELECT COUNT(*) FROM dim_person WHERE is_current")).scalar()

print(f"changes faylında: {len(changes)} sətir | tətbiq olundu: {applied} | keçildi: {skipped}")
print(f"dim_person: cəmi {total} sətir, onlardan cari {current}")