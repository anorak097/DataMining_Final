import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def main():
    parser = argparse.ArgumentParser(description="繪製特徵相關性矩陣")
    parser.add_argument("--csv", required=True, help="輸入的 CSV 路徑")
    parser.add_argument("--out", default="correlation_matrix.png", help="輸出圖片路徑")
    parser.add_argument("--method", default="pearson",
                        choices=["pearson", "spearman", "kendall"], help="相關係數種類")
    parser.add_argument("--target", default=None,
                        help="目標欄位（例如 popularity），指定後會另外印出與它的相關性排名")
    parser.add_argument("--drop", nargs="*", default=["index"],
                        help="要排除的欄位（預設排除 index）")
    parser.add_argument("--no-mask", action="store_true", help="顯示完整矩陣（預設只顯示下三角）")
    args = parser.parse_args()

    df = pd.read_csv(args.csv)

    # 布林欄位轉 0/1，再只保留數值欄位
    for c in df.select_dtypes(include="bool").columns:
        df[c] = df[c].astype(int)
    num = df.select_dtypes(include=[np.number]).drop(columns=args.drop, errors="ignore")
    print(f"使用 {num.shape[1]} 個數值欄位:", list(num.columns))

    corr = num.corr(method=args.method)

    mask = None if args.no_mask else np.triu(np.ones_like(corr, dtype=bool))
    size = max(8, 0.6 * len(corr))
    plt.figure(figsize=(size, size * 0.85))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm",
                vmin=-1, vmax=1, center=0, square=True, linewidths=0.5,
                cbar_kws={"shrink": 0.8}, annot_kws={"size": 8})
    plt.title(f"Feature Correlation Matrix ({args.method})")
    plt.tight_layout()
    plt.savefig(args.out, dpi=200)
    print("已輸出圖片:", args.out)

    # 與目標欄位的相關性排名
    if args.target:
        if args.target not in corr.columns:
            print(f"找不到欄位 {args.target}，可用欄位:", list(corr.columns))
        else:
            t = corr[args.target].drop(args.target).sort_values(key=abs, ascending=False)
            print(f"\n與 {args.target} 的相關性（依絕對值排序）:")
            print(t.to_string(float_format=lambda x: f"{x:.3f}"))

    # 高度相關的特徵對（共線性檢查）
    pairs = (corr.where(np.triu(np.ones(corr.shape, dtype=bool), k=1))
                 .stack().rename("corr").reset_index())
    pairs.columns = ["feature_1", "feature_2", "corr"]
    high = pairs[pairs["corr"].abs() >= 0.7].sort_values("corr", key=abs, ascending=False)
    if len(high):
        print("\n|相關係數| >= 0.7 的特徵對:")
        print(high.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    plt.show()


if __name__ == "__main__":
    main()