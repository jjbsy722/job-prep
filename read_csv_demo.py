# 第1周 D2 练习：用 pandas 模拟"多交易所行情读取与时间对齐"
# 运行方式（在 D:\workbuddy工作区\换工作准备 目录下）:
#   .venv\Scripts\python.exe read_csv_demo.py
# 真实场景：把下面两步的"造数据"换成 pd.read_csv("上期所行情.csv") 即可。
import pandas as pd
import numpy as np

# 1) 制造两段"不同交易所"的分钟线（演示用，真实数据换成 pd.read_csv）
dates = pd.date_range("2026-08-07 09:00", periods=30, freq="min")
sh = pd.DataFrame({"time": dates, "price": np.random.rand(30) * 100 + 3000})
dz = pd.DataFrame({"time": dates[::2], "price": np.random.rand(15) * 100 + 3000})

# 2) 读写 CSV（对应 MATLAB 的 readtable / writetable）
sh.to_csv("data_sh.csv", index=False)
dz.to_csv("data_dz.csv", index=False)
sh2 = pd.read_csv("data_sh.csv", parse_dates=["time"])
dz2 = pd.read_csv("data_dz.csv", parse_dates=["time"])

# 3) 按时间对齐（merge_asof，对应 MATLAB 的 join / synchronize）
merged = pd.merge_asof(
    sh2.sort_values("time"),
    dz2.sort_values("time"),
    on="time",
    direction="nearest",
    suffixes=("_sh", "_dz"),
)
print(merged.head())
print("对齐后行数:", len(merged))
print("列名:", list(merged.columns))
