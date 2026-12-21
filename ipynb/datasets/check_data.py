import pandas as pd

path = r"D:\G11516010\DataMining_Final\datasets"
df = pd.read_csv(rf"{path}\dataset.csv", index_col=0)
df.index.name = "index"

# 只看出現超過一次的 track_id
multi = df[df.duplicated(subset="track_id", keep=False)].copy()
print("總筆數:", len(df))
print("重複出現的 track_id 數:", multi["track_id"].nunique(), "| 涉及列數:", len(multi))

# 除了 track_genre 與 index 之外的所有欄位
compare_cols = [c for c in df.columns if c not in ["track_id", "track_genre"]]

# 每個 track_id 底下，每個欄位有幾種不同的值（NaN 也算一種）
nuniq = multi.groupby("track_id")[compare_cols].nunique(dropna=False)

# 有任何一個欄位不一致 -> 差異
inconsistent_mask = (nuniq > 1).any(axis=1)
print("\n除 track_genre 外完全一致的 track_id:", (~inconsistent_mask).sum())
print("有欄位不一致的 track_id:", inconsistent_mask.sum())

# 哪些欄位造成不一致
diff_by_col = (nuniq[inconsistent_mask] > 1).sum().sort_values(ascending=False)
print("\n各欄位造成不一致的 track_id 數:")
print(diff_by_col[diff_by_col > 0])

# 輸出不一致的原始資料供檢視
bad_ids = nuniq[inconsistent_mask].index
out = multi[multi["track_id"].isin(bad_ids)].sort_values(["track_id", "track_genre"])
out.to_csv(rf"{path}\inconsistent_track_id.csv")
print("\n已輸出 inconsistent_track_id.csv，共", len(out), "列")

# 顯示前幾個不一致的例子（只列出有差異的欄位）
for tid in list(bad_ids[:3]):
    g = multi[multi["track_id"] == tid]
    cols = [c for c in compare_cols if g[c].nunique(dropna=False) > 1]
    print(f"\n--- {tid} ---")
    print(g[["track_genre"] + cols].to_string())