# SQL 速查表（个人版 · 持续更新）

> 记录每次学到的 SQL 语法和踩过的坑，面试前翻一遍。

## 查询骨架（写 SQL 的顺序）

```sql
SELECT 列
FROM 表
[WHERE 过滤条件]
[ORDER BY 排序列]
[LIMIT 条数]
```

## 1. SELECT —— 选列

```sql
SELECT 列1, 列2 FROM 表      -- 选多列，逗号分隔
SELECT * FROM 表             -- 选所有列
```

## 2. WHERE —— 过滤行

| 写法 | 含义 |
|---|---|
| `=  >  <  >=  <=  <>` | 比较（`<>` = 不等于） |
| `BETWEEN x AND y` | 范围，含两端 |
| `IN (值1, 值2)` | 在集合里（**括号必须有**） |
| `LIKE '模式'` | 模糊匹配 |
| `IS NULL` / `IS NOT NULL` | 空值判断 |
| `AND` / `OR` | 组合条件（可加括号分组） |

### LIKE 通配符

| 写法 | 含义 |
|---|---|
| `'A%'` | 以 A 开头 |
| `'%A'` | 以 A 结尾 |
| `'%A%'` | 包含 A |
| `'_'` | 单个任意字符 |

## 3. ORDER BY —— 排序

```sql
ORDER BY 列 ASC    -- 升序（默认，可省略 ASC）
ORDER BY 列 DESC   -- 降序
```

放语句**最后**（WHERE 后、LIMIT 前）。

## 4. LIMIT —— 限制条数

```sql
LIMIT n    -- 只取前 n 条
```

## 5. ROUND —— 四舍五入

| 写法 | 含义 |
|---|---|
| `ROUND(值, 2)` | 保留 2 位小数 |
| `ROUND(值, 0)` | 四舍五入到整数 |
| `ROUND(值, -3)` | 四舍五入到**千位**（负数 = 粗化到整数位） |

## 6. CASE WHEN —— 条件判断（SQL 版 if）

```sql
CASE
  WHEN 条件1 THEN 结果1
  WHEN 条件2 THEN 结果2
  ELSE 结果3
END
```

- **从上到下判断，第一个满足的生效**，后面不再看
- WHEN 里可用 `AND` 组合：`WHEN a=1 AND b LIKE 'X%' THEN ...`
- 整个 `CASE ... END` 是一个表达式，可当一列用

## 7. 高频坑（实操/面试都容易踩）

1. SELECT 多列用**逗号分隔**，最后一列后面**不加逗号**
2. 字符串用**英文单引号** `' '`，不是中文引号 `' '`
3. `IN` 后面必须跟括号：`IN (...)`，不是 `IN 值`
4. 显示结果时 **name 列放第一位**
5. 题目要求"保留 N 位小数"，**所有数值列都要 ROUND**
6. 题目说 "substitute 替换"，**只输出替换后的列**，别同时输出原列
7. CASE 分支顺序：**特殊条件在前，兜底条件在后**
8. 判断单个值用 `=`，判断多个值用 `IN (...)`

## 8. 用自己数据练过的查询（DuckDB + data_dz.csv）

```sql
-- 读 CSV 成表，起别名 dz
CREATE VIEW dz AS SELECT * FROM read_csv_auto('data_dz.csv');

-- 最高价 5 条
SELECT * FROM dz ORDER BY price DESC LIMIT 5;

-- 价格在 3030~3060 之间
SELECT * FROM dz WHERE price BETWEEN 3030 AND 3060;
```
