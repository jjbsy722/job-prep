# -*- coding: utf-8 -*-
# W1 Day 1 · SELECT + WHERE + ORDER BY 练习
# 运行：.venv/Scripts/python.exe w1_day1_practice.py
# 今天目标：掌握 SQL 最基础的「取数」能力——选列、过滤行、排序、限制条数
import duckdb

conn = duckdb.connect()
# 给 data_dz.csv 起个简称 dz，后面写 SQL 就不用每次打全 read_csv_auto(...)
conn.execute("CREATE VIEW dz AS SELECT * FROM read_csv_auto('data_dz.csv')")

print("=" * 60)
print("1. SELECT 选列 —— 只取 time 和 price 两列，前 5 行")
print(conn.execute("SELECT time, price FROM dz LIMIT 5").fetchdf())

print("=" * 60)
print("2. SELECT * —— 选所有列（* 代表全部）")
print(conn.execute("SELECT * FROM dz LIMIT 3").fetchdf())

print("=" * 60)
print("3. WHERE 过滤 —— 只要 price > 3050 的记录")
print(conn.execute("SELECT * FROM dz WHERE price > 3050").fetchdf())

print("=" * 60)
print("4. ORDER BY 排序 —— 按 price 从高到低(DESC 降序）")
print(conn.execute("SELECT time, price FROM dz ORDER BY price DESC LIMIT 5").fetchdf())

print("=" * 60)
print("5. BETWEEN 范围 —— price 在 3030 到 3060 之间（含两端）")
print(conn.execute("SELECT * FROM dz WHERE price BETWEEN 3030 AND 3060").fetchdf())

print("=" * 60)
print("6. IN 指定值 —— 只取两个特定时刻")
print(conn.execute("SELECT * FROM dz WHERE time IN ('2026-08-07 09:00:00', '2026-08-07 09:02:00')").fetchdf())

print("=" * 60)
print("7. 组合拳 —— WHERE + ORDER BY + LIMIT 一起用")
print(conn.execute(
    "SELECT time, price FROM dz WHERE price > 3040 ORDER BY price DESC LIMIT 3"
).fetchdf())

print("=" * 60)
print("  练习1：price < 3020 的所有记录")
print(conn.execute("SELECT * FROM dz WHERE price < 3020").fetchdf())

print("=" * 60)
print("  练习2：价格最低的 3 条记录")
print(conn.execute("SELECT * FROM dz ORDER BY price LIMIT 3").fetchdf())

print("=" * 60)
print("  练习3：price 在 3050~3070 之间的记录，按 time 升序")
print(conn.execute("SELECT * FROM dz WHERE price BETWEEN 3050 AND 3070 ORDER BY time")
      .fetchdf())

print("=" * 60)
print("   练习4：09:00 到 09:10 之间的所有记录")
print(conn.execute("SELECT * FROM dz WHERE time BETWEEN '2026-08-07 09:00:00' AND " \
"'2026-08-07 09:10:00' ")
      .fetchdf())

print()
print("=" * 60)
print("【练习题】自己写 SQL，写完后对照文件底部参考答案")
print("  练习1：price < 3020 的所有记录")
print("  练习2：价格最低的 3 条记录")
print("  练习3：price 在 3050~3070 之间的记录，按 time 升序")
print("  练习4：09:00 到 09:10 之间的所有记录")
print()
print("做法：在下面加一行  print(conn.execute(\"你的SQL\").fetchdf())  来跑自己的答案")
print()

# ================== 参考答案（先别偷看！）==================
# 练完再取消下面几行的注释对照：
#
# print("练习1 答案：")
# print(conn.execute("SELECT * FROM dz WHERE price < 3020").fetchdf())
#
# print("练习2 答案（ASC 升序 + LIMIT 3）：")
# print(conn.execute("SELECT * FROM dz ORDER BY price ASC LIMIT 3").fetchdf())
#
# print("练习3 答案（BETWEEN + ORDER BY 升序）：")
# print(conn.execute("SELECT * FROM dz WHERE price BETWEEN 3050 AND 3070 ORDER BY time").fetchdf())
#
# print("练习4 答案（time 用 BETWEEN 范围）：")
# print(conn.execute("SELECT * FROM dz WHERE time BETWEEN '2026-08-07 09:00:00' AND '2026-08-07 09:10:00'").fetchdf())
