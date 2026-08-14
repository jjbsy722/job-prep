# W1 学习安排 · SQL 起步（8.14 – 8.20）

> 目标：环境就绪 + 掌握 SQL 四大基础（过滤排序 / 聚合分组 / JOIN / 子查询）+ 用你自己的期货行情数据（data_dz.csv / data_sh.csv）完成 50 次查询 + 产出 GitHub 仓库。
> 工具策略：**DuckDB 起步**（零配置，`pip install duckdb` 一条命令，直接读 CSV，语法与面试 MySQL 99% 相同）；**W1 结束前补装 MySQL + DBeaver**（面试手撕 SQL 的正式环境）。

---

## 一、Day 0 · 今晚（8.14 周五，40 分钟）——先跑通，别贪多

### 1. 确认环境（DuckDB 已装，无需再装）
你本机 `.venv` 虚拟环境里 DuckDB 1.5.5 / pandas / numpy / matplotlib 已全部就绪，**跳过安装**，直接跑脚本验证。

### 2. 跑通第一个查询（运行现成脚本）
```bash
.venv/Scripts/python.exe w1_day0_hello.py
```
看到「环境验证通过，SQL 已跑通」即可。这个脚本做了 3 个查询：看前 10 行、统计总数、算最高/最低/均价。

### 3. 建 GitHub 仓库 `sql-practice`
- 说明写：「SQL 学习记录 + 期货跨交易所行情数据实战查询」
- 今天 push 一个 `README.md`（哪怕只有三行：仓库用途 + 计划 + 数据说明）

> 今晚只做这三步。环境是最容易卡住的一环，今晚搞定它，明后两天周末就可以全力刷题。

> 提醒：`pip install` 是**终端命令**，不是 Python 代码，别在 `>>>` 交互界面里输。装包一律在终端（PowerShell / Git Bash）运行。

---

## 二、7 天详细安排（每天 2 小时，保持可持续）

| 天 | 日期 | 主题 | 核心知识点 | 练习 |
| --- | --- | --- | --- | --- |
| 0 | 8.14 周五 | 环境 | DuckDB + GitHub 仓库 | 跑通第一个查询 |
| 1 | 8.15 周六 | SELECT + 过滤排序 | SELECT / DISTINCT / LIMIT / WHERE / BETWEEN / IN / LIKE / IS NULL / ORDER BY | SQLZoo「SELECT basics」「SELECT from World」+ 用 data_sh 查 |
| 2 | 8.16 周日 | 聚合 + 分组 | COUNT / SUM / AVG / MAX / MIN / GROUP BY / HAVING / 别名 | SQLZoo「SUM and COUNT」+ 期货数据分组统计 |
| 3 | 8.17 周一 | JOIN（重中之重） | INNER / LEFT / RIGHT / FULL JOIN、自连接 | SQLZoo「JOIN」+ 把 data_dz 和 data_sh 按 time 连接 |
| 4 | 8.18 周二 | 子查询 + 组合 + CASE | 子查询（WHERE 中 / FROM 中）/ UNION / UNION ALL / CASE WHEN | SQLZoo「More JOIN」「Using Null」+ 用子查询找均值 |
| 5 | 8.19 周三 | 综合刷题 | 综合运用 | 牛客网 SQL 入门 20 题（中文、面试风格） |
| 6 | 8.20 周四 | 复盘 + 速查表 | 输出沉淀 | 整理速查表 + push GitHub + 自查 |

**每天节奏建议**：30 分钟看语法 → 60 分钟写查询（含报错调试）→ 30 分钟把当天成果整理进 `sql-cheatsheet.md` 并 commit。

---

## 三、用你自己的数据练（从易到难，直接可复制）

DuckDB 用 `read_csv_auto` 读 CSV，`time` 列会自动识别成时间类型。按顺序练，每个都自己写一遍再对答案：

```sql
-- 1. 看前 10 条
SELECT * FROM read_csv_auto('data_dz.csv') LIMIT 10;

-- 2. 统计总记录数
SELECT COUNT(*) AS total_rows FROM read_csv_auto('data_dz.csv');

-- 3. 找价格 > 3050 的记录
SELECT * FROM read_csv_auto('data_dz.csv') WHERE price > 3050;

-- 4. 价格排序（降序看最高价）
SELECT * FROM read_csv_auto('data_dz.csv') ORDER BY price DESC LIMIT 5;

-- 5. 每天的最高价 / 最低价 / 均价（GROUP BY + 聚合）
SELECT
  CAST(time AS DATE) AS trade_day,
  MAX(price) AS high,
  MIN(price) AS low,
  ROUND(AVG(price), 2) AS avg_price,
  COUNT(*) AS n
FROM read_csv_auto('data_dz.csv')
GROUP BY 1
ORDER BY 1;

-- 6. 只保留价格波动大的日子（HAVING：分组后过滤）
SELECT
  CAST(time AS DATE) AS trade_day,
  MAX(price) - MIN(price) AS range
FROM read_csv_auto('data_dz.csv')
GROUP BY 1
HAVING MAX(price) - MIN(price) > 50
ORDER BY 2 DESC;

-- 7. 两个交易所按时间合并（UNION ALL：跨所整合的雏形）
SELECT 'dz' AS exchange, time, price FROM read_csv_auto('data_dz.csv')
UNION ALL
SELECT 'sh' AS exchange, time, price FROM read_csv_auto('data_sh.csv');

-- 8. 两所同一时刻的价格差（INNER JOIN：你真实工作的缩影）
SELECT a.time, a.price AS dz_price, b.price AS sh_price, a.price - b.price AS spread
FROM read_csv_auto('data_dz.csv') a
JOIN read_csv_auto('data_sh.csv') b ON a.time = b.time
LIMIT 20;

-- 9. 找出价格高于全样本均价的记录（子查询）
SELECT * FROM read_csv_auto('data_dz.csv')
WHERE price > (SELECT AVG(price) FROM read_csv_auto('data_dz.csv'))
LIMIT 20;

-- 10. 按价格分档统计（CASE WHEN）
SELECT
  CASE
    WHEN price < 3020 THEN '低'
    WHEN price < 3060 THEN '中'
    ELSE '高'
  END AS price_band,
  COUNT(*) AS n
FROM read_csv_auto('data_dz.csv')
GROUP BY 1
ORDER BY 1;
```

这 10 条覆盖了 W1 全部核心语法，且全部用你自己的数据。做完这 10 条，再去做 SQLZoo / 牛客网的外挂题。

---

## 四、验收标准（8.20 周四自查，全勾才算过关）

- [ ] 不看笔记能写出 `SELECT + WHERE + ORDER BY`
- [ ] 能写出 `GROUP BY + HAVING` 解决「分组统计 + 过滤分组」
- [ ] 能写出 `INNER JOIN` 和 `LEFT JOIN`，并能说清区别
- [ ] 能用子查询找出「高于均值的记录」
- [ ] GitHub 有 7 天 commit 记录
- [ ] `sql-cheatsheet.md` 速查表已成雏形

---

## 五、SQL 速查表模板（本周持续填充）

```markdown
# SQL 速查表（个人版）

## 查询骨架
SELECT 列 / 聚合函数
FROM 表 / 子查询
[JOIN 表 ON 条件]
[WHERE 行过滤（聚合前）]
[GROUP BY 分组列]
[HAVING 分组过滤（聚合后）]
[ORDER BY 排序列 [ASC|DESC]]
[LIMIT n]

## 高频函数
- 聚合：COUNT / SUM / AVG / MAX / MIN
- 字符串：UPPER / LOWER / LENGTH / CONCAT
- 时间：DATE / DATE_TRUNC / EXTRACT
- 条件：CASE WHEN ... THEN ... ELSE ... END

## JOIN 记忆点
- INNER JOIN：只留两边都匹配的
- LEFT JOIN：左表全留，右表没匹配就 NULL
- 自连接：同一张表当两张用（记得取别名）
```

---

## 六、注意事项

1. **语法 99% 与 MySQL 相同**，DuckDB 练熟后，W1 结束装 MySQL 基本无缝。
2. **报错是常态**：写 SQL 一半时间在报错-调试，这是正常学习路径，不是你的问题。
3. **优先用真数据**：第 8 条「跨所价差」直接复现你日常工作的核心动作，这是你区别于纯业务分析师的王牌，务必练熟并写进速查表。
4. **每天 commit**：GitHub 的 commit 热度图本身就是「3 年经验」的佐证，别攒到周末一次提交。
