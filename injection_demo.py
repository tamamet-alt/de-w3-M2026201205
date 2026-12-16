import duckdb

con = duckdb.connect("kinoteatr.duckdb", read_only=True)

def search_unsafe(branch):
    sql = ("SELECT b.branch_name, COUNT(*) AS n FROM fact_ticket_sales f "
           "JOIN dim_branch b ON b.branch_key = f.branch_key "
           f"WHERE b.branch_name = '{branch}' GROUP BY 1")
    return con.sql(sql).fetchall()

def search_safe(branch):
    sql = ("SELECT b.branch_name, COUNT(*) AS n FROM fact_ticket_sales f "
           "JOIN dim_branch b ON b.branch_key = f.branch_key "
           "WHERE b.branch_name = ? GROUP BY 1")
    return con.execute(sql, [branch]).fetchall()

attack = "Yasamal' OR '1'='1"
print("Normal giris     :", search_unsafe("Yasamal"))
print("Unsafe + hucum   :", search_unsafe(attack))
print("Safe + hucum     :", search_safe(attack))