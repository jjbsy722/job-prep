# W1 Day 0 · 环境验证 + 第一个 SQL 查询
# 运行方式（在 D:\workbuddy工作区\换工作准备 目录下）：
#   .venv/Scripts/python.exe w1_day0_hello.py
import duckdb

conn = duckdb.connect()

print("=" * 50)
print("1) 查看 data_dz.csv 前 10 行")
df = conn.execute("SELECT * FROM read_csv_auto('data_dz.csv') LIMIT 10").fetchdf()
print(df)

print()
print("=" * 50)
print("2) 统计总记录数")
n = conn.execute("SELECT COUNT(*) AS total FROM read_csv_auto('data_dz.csv')").fetchone()[0]
print("记录数:", n)

print()
print("=" * 50)
print("3) 最高价 / 最低价 / 均价")
df2 = conn.execute("""
    SELECT MAX(price) AS high, MIN(price) AS low, ROUND(AVG(price), 2) AS avg_price
    FROM read_csv_auto('data_dz.csv')
""").fetchdf()
print(df2)

print()
print("环境验证通过，SQL 已跑通！可以开始 Day 1 学习了。")
