import pandas as pd

path = r"D:\G11516010\DataMining_Final\datasets"
df = pd.read_csv(rf"{path}\dataset.csv", index_col=0)
df.index.name = "index"          # 原本空白的欄位命名為 index

bad_pat = r"[,'\"\r\n]"          # Weka 無法處理的字元

text_cols = ["track_id", "artists", "album_name", "track_name"]
for c in text_cols:
    s = df[c].fillna("").astype(str)
    if c != "track_id":          # track_id 只有英數字，不需要計數
        df[f"{c}_removed"] = s.str.count(bad_pat)   # 先計數，再刪除
    df[c] = s.str.replace(bad_pat, "", regex=True).str.strip()

df.to_csv(rf"{path}\dataset_clean.csv", index=True, index_label="index")

# 檢查：每一行的欄位數都要和標題列一樣
with open(rf"{path}\dataset_clean.csv", encoding="utf-8") as f:
    n = f.readline().count(",")
    f.seek(0)
    bad = [i for i, line in enumerate(f, 1) if line.count(",") != n]
print("欄位數:", n + 1, "| Bad lines:", bad[:10], "| total:", len(bad))

# 看一下新特徵的分布
print(df[[c for c in df.columns if c.endswith("_removed")]].describe())

path = r"D:\G11516010\DataMining_Final\datasets"
keep = df.drop(columns=["track_id", "artists", "album_name", "track_name"])
keep.to_csv(rf"{path}\dataset_weka.csv", index=False)