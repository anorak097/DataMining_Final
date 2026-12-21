import pandas as pd

path = r"D:\G11516010\DataMining_Final\datasets"
df = pd.read_csv(rf"{path}\dataset_merged.csv")

# 以分號切開，計算作者數量（略過空白項目）
def count_artists(s):
    if pd.isna(s):
        return 0
    return sum(1 for a in str(s).split(";") if a.strip())

df["n_artists"] = df["artists"].apply(count_artists)

# 用 n_artists 取代 artists 欄（放在原本 artists 的位置）
pos = df.columns.get_loc("artists")
df.insert(pos, "artists_count", df["n_artists"])
df = df.drop(columns=["artists", "n_artists"]).rename(columns={"artists_count": "n_artists"})

print(df["n_artists"].value_counts().sort_index())
df.to_csv(rf"{path}\dataset_merged_artists.csv", index=False)
print("已輸出 dataset_merged_artists.csv")