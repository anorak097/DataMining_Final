import pandas as pd

path = r"D:\G11516010\DataMining_Final\datasets"
df = pd.read_csv(rf"{path}\dataset.csv", index_col=0)
df.index.name = "index"
print("原始筆數:", len(df))

# 每個 track_id 的 genre 數量與 popularity 平均
g = df.groupby("track_id")
n_genres = g["track_genre"].nunique().rename("n_genres")
pop_mean = g["popularity"].mean().rename("popularity")

# 其餘欄位取第一筆（同一 track_id 這些欄位完全一致），保留第一筆的原始 index 供對照
first = df.reset_index().drop_duplicates(subset="track_id", keep="first")
first = first.drop(columns=["popularity", "track_genre"]).set_index("track_id")

merged = first.join(pop_mean).join(n_genres).reset_index()

# 欄位順序：popularity 放回原本位置附近，n_genres 放最後
cols = [c for c in df.reset_index().columns if c not in ("popularity", "track_genre")]
cols = cols + ["popularity", "n_genres"]
merged = merged[cols]

print("合併後筆數:", len(merged))
print(merged["n_genres"].value_counts().sort_index())

merged.to_csv(rf"{path}\dataset_merged.csv", index=False)
print("已輸出 dataset_merged.csv")