---
theme: neversink
routerMode: hash
title: Spotify Tracks Dataset
class: text-center
transition: slide-left
comark: true
slide_info: false
neversink_slug: 'Exploring the Determinants of Music Popularity'
---

<div style="position: relative; min-height: 100%; width: 100%; box-sizing: border-box;">
    <h1 style="font-size: 2.5rem; font-weight: bold;">高等資料探勘期末報告</h1>
    <h1 style="font-size: 4.5rem; margin-top: 10px; font-weight: bold;">Spotify Tracks Dataset</h1>
    <h2 style="font-size: 1.8rem; color: #FFE45E; margin-top: 16px;">Exploring the Determinants of Music Popularity</h2>
    <a href="https://wakatime.com/badge/user/b83b7470-303c-4fa2-a426-f25b5d64e3db/project/92f4cd0a-d568-4409-8d7d-e049dafa0afb" style="position: fixed; right: 24px; bottom: 20px; display: inline-block;">
        <img src="https://wakatime.com/badge/user/b83b7470-303c-4fa2-a426-f25b5d64e3db/project/92f4cd0a-d568-4409-8d7d-e049dafa0afb.svg" alt="wakatime">
    </a>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Gather Data</span><span style="font-size: 1.6rem; color: #9ca3af;">Spotify Tracks Dataset</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: center; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 58%; padding-right: 20px; box-sizing: border-box; font-size: 1.3rem; line-height: 1.9;">
        <div>資料來源：Kaggle 上的 <a href="https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset/data">🎹 Spotify Tracks Dataset</a></div>
        <ul>
            <li>涵蓋 114 種音樂類型（track_genre）</li>
            <li>共 114,000 筆資料，以 CSV 格式儲存</li>
        </ul>
        <div style="margin-top: 14px;">
            研究目標：<span style="background:#FFE45E; color:black; padding: 0 6px;">探討影響音樂流行度（popularity）的因素</span>
        </div>
    </div>
    <div style="width: 42%; box-sizing: border-box; text-align: center;">
        <img src="./public/Gather_Data.png">
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Explore Data</span><span style="font-size: 1.6rem; color: #9ca3af;">track_id</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 58%; padding-right: 20px; box-sizing: border-box; font-size: 1.25rem; line-height: 1.8;">
        <div>比對 Kaggle 的欄位說明與 <code>dataset.csv</code>，發現 <b>track_id</b> 有疑點：</div>
        <div style="margin: 8px 0;">Kaggle 說明：「The <span style="background:#FFE45E; color:black; padding: 0 4px;">Spotify ID</span> for the track」</div>
        <div style="text-align: center; margin: 10px 0;" v-click="1">
            <span style="background:#FFE45E; color:black; padding: 2px 10px;">不重複的 track_id：89,741　&lt;　資料列數：114,000</span>
        </div>
        <div style="display: flex; align-items: center; gap: 20px; margin-top: 16px;">
            <div style="width: 42%;"><img src="./public/track_id.png"></div>
            <div style="width: 58%;" v-click="2">原因：同一首歌被標上多個音樂類型（track_genre），因此重複出現</div>
        </div>
    </div>
    <div style="width: 42%; box-sizing: border-box; text-align: center;">
        <img src="./public/Explore_Your_Data.png">
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Explore Data</span><span style="font-size: 1.6rem; color: #9ca3af;">popularity</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 62%; padding-right: 24px; box-sizing: border-box;">
        <div style="font-size: 1.3rem; line-height: 1.5; margin: 0 0 12px 0;">
            依 track_id 合併後，popularity = 0 的歌曲仍有
            <span style="background:#FFE45E; color:black; padding: 0 6px;">9,348 首（10.4%）</span>
        </div>
        <ul style="font-size: 1.05rem; line-height: 1.7; margin: 0 0 6px 0;">
            <li>原始 114,000 列中，有 16,020 列為 0（約 14%）</li>
            <li v-click="1">零值高度集中在特定 genre，差異很大</li>
        </ul>
        <div v-after style="font-size: 0.95rem; line-height: 1.7; margin: 0 0 14px 24px;" v-click="1">
            <div style="display: flex; gap: 8px;">
                <span style="color:#f87171; width: 3rem; flex-shrink: 0;">最高</span>
                <span>jazz 68.1%　·　iranian 65.6%　·　romance 61.4%</span>
            </div>
            <div style="display: flex; gap: 8px;">
                <span style="color:#4ade80; width: 3rem; flex-shrink: 0;">最低</span>
                <span>comedy　·　forro　·　honky-tonk（≈ 0%）</span>
            </div>
        </div>
        <ul v-click="2" style="font-size: 1.05rem; line-height: 1.7; margin: 0;">
            <li>是否為 0，幾乎只看 genre 就能預測<br>
                <span style="font-size: 0.9rem; color: #9ca3af;">AUC：只用音訊 0.699 ｜ 只用 genre <b>0.907</b> ｜ 全部特徵 0.915</span><br>
                <span style="font-size: 0.9rem; color: #9ca3af;">→ 推測與 popularity 的計算方式有關，不一定代表真的沒人聽</span>
            </li>
        </ul>
    </div>
    <div style="width: 38%; box-sizing: border-box; text-align: center;">
        <img src="./public/popularity.png" style="display: block; margin: 0 auto;">
        <div style="font-size: 0.75rem; color: gray; margin-top: 4px;">Weka：popularity 分布（最左側的高柱主要為 0）</div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Explore Data</span><span style="font-size: 1.6rem; color: #9ca3af;">Correlation</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: center; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 50%; padding-right: 20px; box-sizing: border-box; font-size: 1.3rem; line-height: 1.8;">
        <div>由相關矩陣最左欄可見，各特徵與 popularity 的相關性都很低。</div>
        <ul style="margin-top: 10px;">
            <li>最大 |r| 僅 <span style="background:#FFE45E; color:black; padding: 0 6px;">0.128</span>（instrumentalness）</li>
            <li>單靠音訊特徵，難以解釋人氣高低</li>
        </ul>
    </div>
    <div style="width: 50%; box-sizing: border-box; text-align: center;">
        <img src="./public/correlation_matrix.png">
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Prepare Data</span><span style="font-size: 1.6rem; color: #9ca3af;">track_id 去重</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 58%; padding-right: 20px; box-sizing: border-box; font-size: 1.25rem; line-height: 1.8;">
        <div>以程式檢查：同一個 track_id 下，除了 track_genre 之外，是否還有其他欄位不同。</div>
        <div v-click="1" style="margin-top: 14px;">
            結果：720 個 track_id 不一致，而且<span style="background:#FFE45E; color:black; padding: 0 6px;">全部只差在 popularity</span>
        </div>
        <div v-click="2" style="margin-top: 14px;">
            處理方式：
            <ul>
                <li>依 track_id 合併為一筆</li>
                <li>genre 數量取代 track_genre → <code>n_genres</code></li>
                <li>popularity 取平均</li>
            </ul>
        </div>
    </div>
    <div style="width: 42%; box-sizing: border-box;">

```bash
總筆數: 114000
重複出現的 track_id 數: 16641 | 涉及列數: 40900

除 track_genre 外完全一致的 track_id: 15921
有欄位不一致的 track_id: 720

各欄位造成不一致的 track_id 數:
popularity    720
dtype: int64

已輸出 inconsistent_track_id.csv，共 1932 列

--- 00YwP3wJWiG8IxAA7OS9lo ---
              track_genre  popularity
index                                
55776              indian          47
56324           indie-pop          47
57529               indie          47
65813               k-pop          47
99268   singer-songwriter          46
102269         songwriter          46
```

</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Prepare Data</span><span style="font-size: 1.6rem; color: #9ca3af;">Weka 文字欄位處理</span>
</h1>

::content::

<div style="margin-top: 10px;">
    <div style="font-size: 1.25rem; line-height: 1.7; margin-bottom: 20px;">
        使用 Weka 查看資料分佈時，順便以內建迴歸模型建立基準，因此先將文字欄位轉為數值特徵。
    </div>
    <div style="width: 100%; display: flex; gap: 40px; box-sizing: border-box;">
        <div style="width: 50%; box-sizing: border-box; font-size: 1.15rem; line-height: 1.8;">
            <div style="font-weight: bold; font-size: 1.3rem;">artists</div>
            <div style="color: #9ca3af; font-size: 1rem; margin: 4px 0 10px;">「The artists' names who performed the track. If there is more than one artist, they are separated by a ;」</div>
            以 ";" 分隔後計算作者人數 → <code>n_artists</code>
        </div>
        <div style="width: 50%; box-sizing: border-box; font-size: 1.15rem; line-height: 1.8;">
            <div style="font-weight: bold; font-size: 1.3rem;">track_name / album_name</div>
            <div style="color: #9ca3af; font-size: 1rem; margin: 4px 0 10px;">名稱中的單引號（'）會導致 Weka 無法載入</div>
            刪除干擾載入的字元，並記錄刪除數量 → <code>track_name_removed</code>、<code>album_name_removed</code>
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Build, Train, and Evaluate</span><span style="font-size: 1.6rem; color: #9ca3af;">Weka</span>
</h1>

::content::

<div style="height: 100%; display: flex; align-items: center; padding-bottom: 28px; box-sizing: border-box;">
    <div style="width: 100%; display: flex; align-items: stretch; gap: 32px; box-sizing: border-box;">
        <div style="width: 63%; display: flex; flex-direction: column; justify-content: center; box-sizing: border-box;">
            <table style="width: 100%; font-size: 1.05rem; border-collapse: collapse;">
                <thead>
                    <tr style="border-bottom: 2px solid #6b7280; color: #e5e7eb;">
                        <th style="text-align: left; padding: 14px 12px;">模型</th>
                        <th style="text-align: center; padding: 14px 12px;">Correlation</th>
                        <th style="text-align: center; padding: 14px 12px;">MAE</th>
                        <th style="text-align: center; padding: 14px 12px;">RMSE</th>
                    </tr>
                </thead>
                <tbody>
                    <tr style="border-bottom: 1px solid #2d2d2d;">
                        <td style="padding: 14px 12px; color: #d1d5db;">rules.ZeroR（基準）</td>
                        <td style="text-align: center; padding: 14px 12px;">-0.0073</td>
                        <td style="text-align: center; padding: 14px 12px;">17.2292</td>
                        <td style="text-align: center; padding: 14px 12px;">20.5756</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #2d2d2d;">
                        <td style="padding: 14px 12px; color: #d1d5db;">functions.LinearRegression</td>
                        <td style="text-align: center; padding: 14px 12px;">0.1912</td>
                        <td style="text-align: center; padding: 14px 12px;">16.6211</td>
                        <td style="text-align: center; padding: 14px 12px;">20.1959</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #2d2d2d;">
                        <td style="padding: 14px 12px; color: #d1d5db;">trees.REPTree</td>
                        <td style="text-align: center; padding: 14px 12px;">0.3565</td>
                        <td style="text-align: center; padding: 14px 12px;">15.1857</td>
                        <td style="text-align: center; padding: 14px 12px;">19.5264</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #2d2d2d;">
                        <td style="padding: 14px 12px; color: #d1d5db;">trees.M5P</td>
                        <td style="text-align: center; padding: 14px 12px;">0.3046</td>
                        <td style="text-align: center; padding: 14px 12px;">15.0938</td>
                        <td style="text-align: center; padding: 14px 12px;">20.1723</td>
                    </tr>
                    <tr style="background: rgba(255, 228, 94, 0.14); border-bottom: 2px solid #FFE45E; font-weight: bold;">
                        <td style="padding: 14px 12px; color: #FFE45E;">trees.RandomForest</td>
                        <td style="text-align: center; padding: 14px 12px; color: #FFE45E;">0.55</td>
                        <td style="text-align: center; padding: 14px 12px; color: #FFE45E;">13.15</td>
                        <td style="text-align: center; padding: 14px 12px; color: #FFE45E;">17.2085</td>
                    </tr>
                </tbody>
            </table>
            <div style="font-size: 0.9rem; color: #9ca3af; margin-top: 14px; text-align: right;">
                驗證方式：5-fold cross-validation
            </div>
        </div>
        <div style="width: 37%; background: rgba(255, 255, 255, 0.04); border-left: 4px solid #FFE45E; border-radius: 0 10px 10px 0; padding: 24px 26px; display: flex; flex-direction: column; justify-content: center; box-sizing: border-box;">
            <h3 style="color: #FFE45E; font-size: 1.45rem; font-weight: bold; margin: 0 0 18px 0;">Baseline 觀察</h3>
            <ul style="padding-left: 20px; margin: 0; font-size: 1.08rem; line-height: 1.75; color: #e5e7eb;">
                <li style="margin-bottom: 12px;">
                    線性模型難以捕捉特徵間的關係<br>
                    <span style="font-size: 0.95rem; color: #9ca3af;">（Correlation 僅 0.1912）</span>
                </li>
                <li style="margin-bottom: 12px;">
                    樹模型明顯較佳，<br>
                    <b style="color: #FFE45E;">RandomForest</b> 為最佳基準
                </li>
                <li>
                    後續 Colab 進階模型的目標：<br>
                    <span style="display: inline-block; margin-top: 6px; background: #FFE45E; color: #111; font-weight: bold; padding: 2px 10px; border-radius: 4px;">RMSE &lt; 17.20</span>
                </li>
            </ul>
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Prepare Data</span><span style="font-size: 1.6rem; color: #9ca3af;">Colab</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: center; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 52%; padding-right: 24px; box-sizing: border-box;">
        <div style="font-size: 1.3rem; font-weight: 600; line-height: 1.5; margin-bottom: 12px;">
            Weka 不易處理的文字欄位，改以 Python 轉成可建模的特徵
        </div>
        <ul style="font-size: 1.1rem; line-height: 1.8;">
            <li><b>多值欄位展開</b>：<code>track_genre</code> → 114 欄 multi-hot ＋ <code>n_genres</code>；<code>artists</code> → <code>n_artists</code></li>
            <li><b>重複資料合併</b>：相同 <code>track_id</code> 合併為一筆，popularity 取平均（共 89,741 首）</li>
            <li><b>作者 target encoding</b>：將作者轉為歷史平均人氣，並以內層交叉驗證避免洩露</li>
            <li><b>分組切分</b>：以「歌名‖作者」做 GroupKFold，同一首歌不會同時出現在訓練與測試集</li>
        </ul>
    </div>
    <div style="width: 48%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1.05rem; font-weight: bold; margin-bottom: 10px;">
            範例：Hitorie －《3分29秒》
        </div>
        <div style="font-weight: bold; margin-bottom: 4px;">處理前：同一首歌出現 2 列</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0;">
            <colgroup>
                <col style="width: 28%;"><col style="width: 24%;"><col style="width: 24%;"><col style="width: 24%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid gray;">
                    <th style="padding: 4px; text-align: center;">track_name</th>
                    <th style="padding: 4px; text-align: center;">artists</th>
                    <th style="padding: 4px; text-align: center;">popularity</th>
                    <th style="padding: 4px; text-align: center; color:#f87171;">track_genre</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="padding: 4px; text-align: center;">3分29秒</td>
                    <td style="padding: 4px; text-align: center;">Hitorie</td>
                    <td style="padding: 4px; text-align: center;">52</td>
                    <td style="padding: 4px; text-align: center; color:#f87171;">anime</td>
                </tr>
                <tr>
                    <td style="padding: 4px; text-align: center;">3分29秒</td>
                    <td style="padding: 4px; text-align: center;">Hitorie</td>
                    <td style="padding: 4px; text-align: center;">52</td>
                    <td style="padding: 4px; text-align: center; color:#f87171;">j-rock</td>
                </tr>
            </tbody>
        </table>
        <div style="font-size: 0.65rem; color: gray; margin-top: 4px;">兩列的 track_id（04rQ…）與音訊特徵完全相同，只有 genre 不同</div>
        <div style="text-align: center; font-size: 1rem; margin: 12px 0;">⬇ 依 track_id 合併，genre 展開</div>
        <div style="font-weight: bold; margin-bottom: 4px;">處理後：1 列</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0;">
            <colgroup>
                <col style="width: 25%;"><col style="width: 21%;"><col style="width: 14%;"><col style="width: 14%;"><col style="width: 12%;"><col style="width: 14%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid gray;">
                    <th style="padding: 4px 2px; text-align: center;">track_name</th>
                    <th style="padding: 4px 2px; text-align: center;">popularity</th>
                    <th style="padding: 4px 2px; text-align: center; color:#4ade80;">anime</th>
                    <th style="padding: 4px 2px; text-align: center; color:#4ade80;">j-rock</th>
                    <th style="padding: 4px 2px; text-align: center; color:#4ade80;">jazz</th>
                    <th style="padding: 4px 2px; text-align: center; color:#4ade80;">n_genres</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="padding: 4px 2px; text-align: center;">3分29秒</td>
                    <td style="padding: 4px 2px; text-align: center;">52</td>
                    <td style="padding: 4px 2px; text-align: center;">1</td>
                    <td style="padding: 4px 2px; text-align: center;">1</td>
                    <td style="padding: 4px 2px; text-align: center;">0</td>
                    <td style="padding: 4px 2px; text-align: center;">2</td>
                </tr>
            </tbody>
        </table>
        <div style="font-size: 0.65rem; color: gray; margin-top: 4px;">綠色為新產生的欄位（共 114 個 genre_* 欄位，其餘為 0）</div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Build, Train, and Evaluate</span><span style="font-size: 1.6rem; color: #9ca3af;">Colab</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: center; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 44%; padding-right: 24px; box-sizing: border-box;">
        <ul style="font-size: 1.1rem; line-height: 1.9;">
            <li><b>目標</b>：預測 popularity（0–100）</li>
            <li><b>基準線</b>：ZeroR（預測平均值），RMSE 20.58</li>
            <li><b>模型</b>：HistGradientBoosting</li>
            <li><b>驗證</b>：5 折 GroupKFold，同一首歌不跨折</li>
            <li><b>指標</b>：RMSE、MAE、R²</li>
        </ul>
    </div>
    <div style="width: 56%; box-sizing: border-box; font-size: 0.85rem; min-width: 0;">
        <div style="font-size: 1.05rem; font-weight: bold; margin-bottom: 8px;">特徵組消融結果</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0;">
            <colgroup>
                <col style="width: 40%;"><col style="width: 20%;"><col style="width: 20%;"><col style="width: 20%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid gray;">
                    <th style="padding: 4px; text-align: center;">特徵組</th>
                    <th style="padding: 4px; text-align: center;">RMSE</th>
                    <th style="padding: 4px; text-align: center;">R²</th>
                    <th style="padding: 4px; text-align: center;">R²（排除 0）</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="padding: 6px 4px; text-align: center;">ZeroR（基準）</td>
                    <td style="padding: 6px 4px; text-align: center;">20.58</td>
                    <td style="padding: 6px 4px; text-align: center;">0.00</td>
                    <td style="padding: 6px 4px; text-align: center;">0.00</td>
                </tr>
                <tr>
                    <td style="padding: 6px 4px; text-align: center;">A 音訊</td>
                    <td style="padding: 6px 4px; text-align: center;">19.48</td>
                    <td style="padding: 6px 4px; text-align: center;">0.10</td>
                    <td style="padding: 6px 4px; text-align: center;">0.17</td>
                </tr>
                <tr>
                    <td style="padding: 6px 4px; text-align: center;">B ＋ explicit / n_artists / n_genres</td>
                    <td style="padding: 6px 4px; text-align: center;">19.13</td>
                    <td style="padding: 6px 4px; text-align: center;">0.14</td>
                    <td style="padding: 6px 4px; text-align: center;">0.22</td>
                </tr>
                <tr style="background: rgba(74, 222, 128, 0.15); font-weight: bold;">
                    <td style="padding: 6px 4px; text-align: center;">C ＋ genre</td>
                    <td style="padding: 6px 4px; text-align: center;">15.95</td>
                    <td style="padding: 6px 4px; text-align: center;">0.40</td>
                    <td style="padding: 6px 4px; text-align: center;">0.49</td>
                </tr>
            </tbody>
        </table>
        <div style="margin-top: 12px; font-size: 0.95rem;">
            音訊特徵只能解釋約 10% 的變異；加入 genre 後，R² 提升約 4 倍
        </div>
        <div style="margin-top: 8px; font-size: 0.65rem; color: gray;">
            A＝13 個音訊欄位；B＝A ＋ explicit、n_artists、n_genres；C＝B ＋ 114 個 genre_* ｜ 5 折 GroupKFold 平均 ｜「排除 0」＝只含 popularity > 0（80,393 首）
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Split Strategy & Leakage</span><span style="font-size: 1.6rem; color: #9ca3af;">Colab vs Weka</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.18rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            在 Colab 重現 Weka 實驗並比較不同切分方式，發現原本的交叉驗證存在<b>資料洩露</b>：改用 GroupKFold 後，RMSE 上升近 <b>2</b>，R² 約減半。
        </p>
        <ul style="font-size: 0.9rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>Weka 特徵組：RMSE 17.182 → 19.070（<b>+1.888</b>）</li>
            <li>去掉 _removed 特徵：RMSE 17.230 → 19.166（<b>+1.936</b>）</li>
            <li>未去重 + genre + 隨機 5 折：R² 虛高至 <b>0.529</b></li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">切分方式與資料洩露對照</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.25;">
            <colgroup>
                <col style="width: 42%;">
                <col style="width: 14%;">
                <col style="width: 14%;">
                <col style="width: 14%;">
                <col style="width: 16%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid #6b7280;">
                    <th style="padding: 5px 4px; text-align: left;">設定</th>
                    <th style="padding: 5px 4px; text-align: center;">去重</th>
                    <th style="padding: 5px 4px; text-align: center;">RMSE</th>
                    <th style="padding: 5px 4px; text-align: center;">R²</th>
                    <th style="padding: 5px 4px; text-align: center;">Pearson_r</th>
                </tr>
            </thead>
            <tbody>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">RF｜Weka｜隨機 5 折</td>
                    <td style="padding: 6px 4px; text-align: center;"><span style="display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 0.72rem; font-weight: 700; background: rgba(96, 165, 250, 0.25); color: #bfdbfe;">已去重</span></td>
                    <td style="padding: 6px 4px; text-align: center;">17.182</td>
                    <td style="padding: 6px 4px; text-align: center;">0.303</td>
                    <td style="padding: 6px 4px; text-align: center;">0.552</td>
                </tr>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">RF｜Weka｜GroupKFold</td>
                    <td style="padding: 6px 4px; text-align: center;"><span style="display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 0.72rem; font-weight: 700; background: rgba(96, 165, 250, 0.25); color: #bfdbfe;">已去重</span></td>
                    <td style="padding: 6px 4px; text-align: center;">19.070</td>
                    <td style="padding: 6px 4px; text-align: center;">0.141</td>
                    <td style="padding: 6px 4px; text-align: center;">0.382</td>
                </tr>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">RF｜去 _removed｜隨機 5 折</td>
                    <td style="padding: 6px 4px; text-align: center;"><span style="display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 0.72rem; font-weight: 700; background: rgba(96, 165, 250, 0.25); color: #bfdbfe;">已去重</span></td>
                    <td style="padding: 6px 4px; text-align: center;">17.230</td>
                    <td style="padding: 6px 4px; text-align: center;">0.299</td>
                    <td style="padding: 6px 4px; text-align: center;">0.548</td>
                </tr>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">RF｜去 _removed｜GroupKFold</td>
                    <td style="padding: 6px 4px; text-align: center;"><span style="display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 0.72rem; font-weight: 700; background: rgba(96, 165, 250, 0.25); color: #bfdbfe;">已去重</span></td>
                    <td style="padding: 6px 4px; text-align: center;">19.166</td>
                    <td style="padding: 6px 4px; text-align: center;">0.132</td>
                    <td style="padding: 6px 4px; text-align: center;">0.371</td>
                </tr>
                <tr style="background: rgba(248, 113, 113, 0.22); font-weight: 700; border-top: 2px solid #f87171;">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">114k 列 + genre｜隨機 5 折</td>
                    <td style="padding: 6px 4px; text-align: center;"><span style="display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 0.72rem; font-weight: 700; background: rgba(239, 68, 68, 0.35); color: #fecaca;">未去重</span></td>
                    <td style="padding: 6px 4px; text-align: center;">15.300</td>
                    <td style="padding: 6px 4px; text-align: center;">0.529</td>
                    <td style="padding: 6px 4px; text-align: center;">0.729</td>
                </tr>
            </tbody>
        </table>
        <div style="margin-top: 8px; font-size: 0.7rem; color: #9ca3af; line-height: 1.45;">
            註：藍底為依 <code>track_id</code> 去重（89,741 筆，<code>popularity</code> 取平均）；紅底為未去重（114,000 列）且隨機 5 折的反例，同一首歌跨曲風洩露，使分數虛高。
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Artist Features & Leakage Trap</span><span style="font-size: 1.6rem; color: #9ca3af;">Target Encoding</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.2rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            作者目標編碼若在內層使用隨機切分，會帶入<b>群組洩露</b>，R² 從 0.353 掉到 <b>0.204</b>；改用分組內層切分，才能穩定提升至 <b>0.364</b>。
        </p>
        <ul style="font-size: 1.05rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>作者分組：分組內層比無作者特徵多出約 <b>+0.010</b> R²</li>
            <li>歌曲分組參考：單階段 + 作者特徵，R² = <b>0.549</b></li>
            <li>實務原則：內層編碼必須與外層 GroupKFold 對齊</li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1.1rem; font-weight: 700; margin-bottom: 6px;">作者分組 C1：內層編碼方式對照（89,741 筆）</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.25; font-size: 1.1rem;">
            <colgroup>
                <col style="width: 44%;">
                <col style="width: 18%;">
                <col style="width: 18%;">
                <col style="width: 20%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid #6b7280;">
                    <th style="padding: 5px 4px; text-align: left;">設定</th>
                    <th style="padding: 5px 4px; text-align: center;">RMSE</th>
                    <th style="padding: 5px 4px; text-align: center;">MAE</th>
                    <th style="padding: 5px 4px; text-align: center;">R²</th>
                </tr>
            </thead>
            <tbody>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">C1 無作者特徵</td>
                    <td style="padding: 6px 4px; text-align: center;">16.546</td>
                    <td style="padding: 6px 4px; text-align: center;">11.851</td>
                    <td style="padding: 6px 4px; text-align: center;">0.353</td>
                </tr>
                <tr style="background: rgba(248, 113, 113, 0.22); font-weight: 700; border-top: 2px solid #f87171;">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">C1 + 隨機內層作者特徵</td>
                    <td style="padding: 6px 4px; text-align: center;">18.361</td>
                    <td style="padding: 6px 4px; text-align: center;">13.625</td>
                    <td style="padding: 6px 4px; text-align: center;">0.204</td>
                </tr>
                <tr style="background: rgba(34, 197, 94, 0.14); font-weight: 700;">
                    <td style="padding: 6px 4px; text-align: left; white-space: nowrap;">C1 + 分組內層作者特徵</td>
                    <td style="padding: 6px 4px; text-align: center;">16.416</td>
                    <td style="padding: 6px 4px; text-align: center;">11.709</td>
                    <td style="padding: 6px 4px; text-align: center;">0.364</td>
                </tr>
            </tbody>
        </table>
        <div style="margin-top: 8px; font-size: 0.7rem; color: #9ca3af; line-height: 1.45;">
            註：紅底為洩露陷阱；0.549 為歌曲分組、單階段 + 作者特徵的 OOF R²（0.5487）。
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Known vs Unseen Artists</span><span style="font-size: 1.6rem; color: #9ca3af;">Cold Start</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.2rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            歌曲分組下，91.8% 的樣本其作者曾出現在訓練集，模型可利用歷史人氣；遇到<b>未見作者</b>時，R² 從 0.568 降至 <b>0.254</b>。
        </p>
        <ul style="font-size: 1.05rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>已知作者：RMSE 比 ZeroR 低 <b>7.11</b></li>
            <li>未見作者：RMSE 僅比 ZeroR 低 <b>2.47</b></li>
            <li>音訊與 genre 對新歌手的解釋力有限</li>
        </ul>
    </div>
    <div style="width: 60%; display: flex; gap: 14px; box-sizing: border-box; min-width: 0;">
        <div style="flex: 1; padding: 14px; border-radius: 8px; background: rgba(59, 130, 246, 0.14); border: 1px solid rgba(96, 165, 250, 0.45);">
            <div style="font-size: 0.85rem; color: #bfdbfe; font-weight: 700;">已知作者（訓練集曾出現）</div>
            <div style="font-size: 2rem; font-weight: 800; margin: 6px 0;">R² 0.568</div>
            <div style="font-size: 0.85rem; line-height: 1.6;">
                筆數：<b>82,359</b>（91.8%）<br>
                RMSE：<b>13.65</b><br>
                ZeroR RMSE：20.75
            </div>
        </div>
        <div style="flex: 1; padding: 14px; border-radius: 8px; background: rgba(248, 113, 113, 0.16); border: 1px solid rgba(248, 113, 113, 0.5);">
            <div style="font-size: 0.85rem; color: #fecaca; font-weight: 700;">未見作者（訓練集未出現）</div>
            <div style="font-size: 2rem; font-weight: 800; margin: 6px 0;">R² 0.254</div>
            <div style="font-size: 0.85rem; line-height: 1.6;">
                筆數：<b>7,382</b>（8.2%）<br>
                RMSE：<b>15.66</b><br>
                ZeroR RMSE：18.12
            </div>
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Text Features & Gain</span><span style="font-size: 1.6rem; color: #9ca3af;">5-Fold R²</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.15rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            歌名與專輯的結構特徵帶來最大增益（<b>+0.073～+0.075</b>），高頻詞再增加 <b>+0.017～+0.019</b>，且在跨作者切分下依然有效。
        </p>
        <ul style="font-size: 0.95rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>結構特徵：長度、括號、版本詞（remix / live 等）</li>
            <li>高頻詞：歌名前 50 個 token 的 one-hot</li>
            <li>兩種切分的累計增益皆接近 <b>+0.09</b> R²</li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">各特徵組 R² 與增益對照</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.25;">
            <colgroup>
                <col style="width: 22%;">
                <col style="width: 36%;">
                <col style="width: 14%;">
                <col style="width: 14%;">
                <col style="width: 14%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid #6b7280;">
                    <th style="padding: 5px 4px; text-align: left;">切分</th>
                    <th style="padding: 5px 4px; text-align: left;">特徵組</th>
                    <th style="padding: 5px 4px; text-align: center;">R²</th>
                    <th style="padding: 5px 4px; text-align: center;">單步增益</th>
                    <th style="padding: 5px 4px; text-align: center;">累計增益</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="padding: 5px 4px;">歌曲分組</td>
                    <td style="padding: 5px 4px;">C1</td>
                    <td style="padding: 5px 4px; text-align: center;">0.3902</td>
                    <td style="padding: 5px 4px; text-align: center;">—</td>
                    <td style="padding: 5px 4px; text-align: center;">—</td>
                </tr>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 5px 4px;">歌曲分組</td>
                    <td style="padding: 5px 4px;">C1 + 結構</td>
                    <td style="padding: 5px 4px; text-align: center;">0.4632</td>
                    <td style="padding: 5px 4px; text-align: center; color: #93c5fd;">+0.0730</td>
                    <td style="padding: 5px 4px; text-align: center;">+0.0730</td>
                </tr>
                <tr style="background: rgba(34, 197, 94, 0.14); font-weight: 700;">
                    <td style="padding: 5px 4px;">歌曲分組</td>
                    <td style="padding: 5px 4px;">C1 + 結構 + 高頻詞</td>
                    <td style="padding: 5px 4px; text-align: center;">0.4801</td>
                    <td style="padding: 5px 4px; text-align: center; color: #86efac;">+0.0169</td>
                    <td style="padding: 5px 4px; text-align: center;">+0.0899</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px;">作者分組</td>
                    <td style="padding: 5px 4px;">C1</td>
                    <td style="padding: 5px 4px; text-align: center;">0.3525</td>
                    <td style="padding: 5px 4px; text-align: center;">—</td>
                    <td style="padding: 5px 4px; text-align: center;">—</td>
                </tr>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 5px 4px;">作者分組</td>
                    <td style="padding: 5px 4px;">C1 + 結構</td>
                    <td style="padding: 5px 4px; text-align: center;">0.4279</td>
                    <td style="padding: 5px 4px; text-align: center; color: #93c5fd;">+0.0754</td>
                    <td style="padding: 5px 4px; text-align: center;">+0.0754</td>
                </tr>
                <tr style="background: rgba(34, 197, 94, 0.14); font-weight: 700;">
                    <td style="padding: 5px 4px;">作者分組</td>
                    <td style="padding: 5px 4px;">C1 + 結構 + 高頻詞</td>
                    <td style="padding: 5px 4px; text-align: center;">0.4464</td>
                    <td style="padding: 5px 4px; text-align: center; color: #86efac;">+0.0185</td>
                    <td style="padding: 5px 4px; text-align: center;">+0.0939</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Two-Stage, Tuning & Error</span><span style="font-size: 1.6rem; color: #9ca3af;">Error Analysis</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.15rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            兩階段模型與調參都帶來小幅改進，但誤差集中在兩端：<b>零值膨脹</b>與<b>高人氣被低估</b>。
        </p>
        <ul style="font-size: 0.95rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>兩階段（歌曲分組）：R² <b>0.549 → 0.557</b>（RMSE 13.822 → 13.693）</li>
            <li>HGB 調參（C1 測試集）：RMSE <b>15.905 → 15.797</b>（R² 0.4018）</li>
            <li>實際為 0 的歌曲，平均被預測為 24.11；81–100 分的歌曲，平均僅預測 41.27</li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">各人氣區間的 OOF 預測與誤差</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.25;">
            <colgroup>
                <col style="width: 18%;">
                <col style="width: 20%;">
                <col style="width: 20%;">
                <col style="width: 22%;">
                <col style="width: 20%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid #6b7280;">
                    <th style="padding: 5px 4px; text-align: center;">區間</th>
                    <th style="padding: 5px 4px; text-align: center;">n</th>
                    <th style="padding: 5px 4px; text-align: center;">mean_true</th>
                    <th style="padding: 5px 4px; text-align: center;">mean_pred</th>
                    <th style="padding: 5px 4px; text-align: center;">RMSE</th>
                </tr>
            </thead>
            <tbody>
                <tr style="background: rgba(248, 113, 113, 0.16);">
                    <td style="padding: 5px 4px; text-align: center;">0</td>
                    <td style="padding: 5px 4px; text-align: center;">9,348</td>
                    <td style="padding: 5px 4px; text-align: center;">0.00</td>
                    <td style="padding: 5px 4px; text-align: center;">24.11</td>
                    <td style="padding: 5px 4px; text-align: center;">28.78</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px; text-align: center;">1–20</td>
                    <td style="padding: 5px 4px; text-align: center;">15,744</td>
                    <td style="padding: 5px 4px; text-align: center;">12.83</td>
                    <td style="padding: 5px 4px; text-align: center;">21.37</td>
                    <td style="padding: 5px 4px; text-align: center;">13.70</td>
                </tr>
                <tr style="background: rgba(34, 197, 94, 0.12);">
                    <td style="padding: 5px 4px; text-align: center;">21–40</td>
                    <td style="padding: 5px 4px; text-align: center;">30,027</td>
                    <td style="padding: 5px 4px; text-align: center;">29.79</td>
                    <td style="padding: 5px 4px; text-align: center;">32.74</td>
                    <td style="padding: 5px 4px; text-align: center;">8.08</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px; text-align: center;">41–60</td>
                    <td style="padding: 5px 4px; text-align: center;">25,786</td>
                    <td style="padding: 5px 4px; text-align: center;">49.60</td>
                    <td style="padding: 5px 4px; text-align: center;">42.28</td>
                    <td style="padding: 5px 4px; text-align: center;">11.64</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px; text-align: center;">61–80</td>
                    <td style="padding: 5px 4px; text-align: center;">8,335</td>
                    <td style="padding: 5px 4px; text-align: center;">67.39</td>
                    <td style="padding: 5px 4px; text-align: center;">45.80</td>
                    <td style="padding: 5px 4px; text-align: center;">25.38</td>
                </tr>
                <tr style="background: rgba(248, 113, 113, 0.16); font-weight: 700;">
                    <td style="padding: 5px 4px; text-align: center;">81–100</td>
                    <td style="padding: 5px 4px; text-align: center;">501</td>
                    <td style="padding: 5px 4px; text-align: center;">84.39</td>
                    <td style="padding: 5px 4px; text-align: center;">41.27</td>
                    <td style="padding: 5px 4px; text-align: center;">45.82</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Genre Popularity Clusters</span><span style="font-size: 1.6rem; color: #9ca3af;">k = 3</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 48%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">Wasserstein 階層分群：三群摘要</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0 0 12px 0; line-height: 1.25;">
            <colgroup>
                <col style="width: 18%;">
                <col style="width: 24%;">
                <col style="width: 28%;">
                <col style="width: 30%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid #6b7280;">
                    <th style="padding: 5px 4px; text-align: center;">群</th>
                    <th style="padding: 5px 4px; text-align: center;">genre 數</th>
                    <th style="padding: 5px 4px; text-align: center;">平均人氣</th>
                    <th style="padding: 5px 4px; text-align: center;">0 分比例</th>
                </tr>
            </thead>
            <tbody>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 6px 4px; text-align: center;">群 1</td>
                    <td style="padding: 6px 4px; text-align: center;">69</td>
                    <td style="padding: 6px 4px; text-align: center;">40.60</td>
                    <td style="padding: 6px 4px; text-align: center;">0.12</td>
                </tr>
                <tr>
                    <td style="padding: 6px 4px; text-align: center;">群 2</td>
                    <td style="padding: 6px 4px; text-align: center;">32</td>
                    <td style="padding: 6px 4px; text-align: center;">24.27</td>
                    <td style="padding: 6px 4px; text-align: center;">0.03</td>
                </tr>
                <tr style="background: rgba(248, 113, 113, 0.16);">
                    <td style="padding: 6px 4px; text-align: center;">群 3</td>
                    <td style="padding: 6px 4px; text-align: center;">13</td>
                    <td style="padding: 6px 4px; text-align: center;">16.53</td>
                    <td style="padding: 6px 4px; text-align: center;">0.51</td>
                </tr>
            </tbody>
        </table>
        <p style="font-size: 0.92rem; line-height: 1.55; margin: 0;">
            音訊距離與人氣分布距離的相關：Spearman <b>ρ = 0.095</b>（Mantel <b>p = 0.0260</b>）。曲風的人氣結構主要受平台生態與零值比例影響，而非單純的聽感相似。
        </p>
    </div>
    <div style="width: 52%; box-sizing: border-box; text-align: center;">
        <img src="./public/genre_map.png" alt="Genre map by popularity-distribution distance" style="max-height: 390px; width: auto; margin: 0 auto; border-radius: 6px;" />
        <div style="margin-top: 6px; font-size: 0.72rem; color: #9ca3af;">
            MDS 二維投影（點大小 = 歌曲數、顏色 = 群；部分相近標籤有局部重疊）
        </div>
    </div>
</div>

---
transition: slide-left
layout: iframe-right
url: https://www.kaggle.com/embed/radiantbright/spotify-popularity-predictor?kernelSessionId=324943971
color: dark
---

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold;">
   <span>spotify-popularity-predictor</span><br><span style="font-size: 1.6rem; color: #9ca3af;">前人結果</span>
</h1>
<div style="font-size: 1.3rem; line-height: 1.8; margin-top: 10px;">
    該 Kaggle notebook 第 20 格的輸出顯示，最佳 RMSE 為 <b>14.89</b>、R² 為 <b>0.4693</b>。<br>
    因此我嘗試在去重後的資料上重現這組實驗。
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Kaggle Replication & Split Audit</span><span style="font-size: 1.6rem; color: #9ca3af;">89,741 × 126</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 34%; box-sizing: border-box;">
        <p style="font-size: 1.12rem; font-weight: 600; line-height: 1.55; margin: 0 0 12px 0;">
            在去重資料上重現前人設定，隨機切分可逼近 <b>RMSE 14.89 / R² 0.469</b>；但改用 GroupKFold 後，RandomForest 掉得最多（R² <b>-0.140</b>）。
        </p>
        <ul style="font-size: 0.92rem; line-height: 1.6; margin: 0; padding-left: 1.1rem;">
            <li>分組數 81,207 / 歌曲數 89,741</li>
            <li>含 2 首以上的分組：4,747 組（涉及 <b>13,281</b> 首）</li>
            <li>RF 由隨機 80/20 改為 GroupKFold：RMSE <b>+1.913</b></li>
        </ul>
    </div>
    <div style="width: 66%; box-sizing: border-box; font-size: 0.77rem; min-width: 0;">
        <div style="font-size: 0.98rem; font-weight: 700; margin-bottom: 6px;">模型 × 切分方式對照</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.2;">
            <colgroup>
                <col style="width: 31%;">
                <col style="width: 33%;">
                <col style="width: 12%;">
                <col style="width: 12%;">
                <col style="width: 12%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid #6b7280;">
                    <th style="padding: 5px 4px; text-align: left;">模型</th>
                    <th style="padding: 5px 4px; text-align: left;">切分</th>
                    <th style="padding: 5px 4px; text-align: center;">R²</th>
                    <th style="padding: 5px 4px; text-align: center;">RMSE</th>
                    <th style="padding: 5px 4px; text-align: center;">MAE</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="padding: 5px 4px; white-space: nowrap;">LinearRegression</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">① 隨機 80/20</td>
                    <td style="padding: 5px 4px; text-align: center;">0.0346</td>
                    <td style="padding: 5px 4px; text-align: center;">20.0805</td>
                    <td style="padding: 5px 4px; text-align: center;">16.4864</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px; white-space: nowrap;">LinearRegression</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">② 隨機 5 折</td>
                    <td style="padding: 5px 4px; text-align: center;">0.0439</td>
                    <td style="padding: 5px 4px; text-align: center;">20.1236</td>
                    <td style="padding: 5px 4px; text-align: center;">16.4746</td>
                </tr>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 5px 4px; white-space: nowrap;">LinearRegression</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">③ GroupKFold</td>
                    <td style="padding: 5px 4px; text-align: center;">0.0460</td>
                    <td style="padding: 5px 4px; text-align: center;">20.1022</td>
                    <td style="padding: 5px 4px; text-align: center;">16.4349</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px; white-space: nowrap;">HGB（預設）</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">① 隨機 80/20</td>
                    <td style="padding: 5px 4px; text-align: center;">0.3759</td>
                    <td style="padding: 5px 4px; text-align: center;">16.1456</td>
                    <td style="padding: 5px 4px; text-align: center;">11.6760</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px; white-space: nowrap;">HGB（預設）</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">② 隨機 5 折</td>
                    <td style="padding: 5px 4px; text-align: center;">0.3854</td>
                    <td style="padding: 5px 4px; text-align: center;">16.1340</td>
                    <td style="padding: 5px 4px; text-align: center;">11.6851</td>
                </tr>
                <tr style="background: rgba(59, 130, 246, 0.12);">
                    <td style="padding: 5px 4px; white-space: nowrap;">HGB（預設）</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">③ GroupKFold</td>
                    <td style="padding: 5px 4px; text-align: center;">0.3505</td>
                    <td style="padding: 5px 4px; text-align: center;">16.5868</td>
                    <td style="padding: 5px 4px; text-align: center;">11.9610</td>
                </tr>
                <tr style="background: rgba(34, 197, 94, 0.14); font-weight: 700;">
                    <td style="padding: 5px 4px; white-space: nowrap;">RandomForest（原設定）</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">① 隨機 80/20</td>
                    <td style="padding: 5px 4px; text-align: center;">0.4690</td>
                    <td style="padding: 5px 4px; text-align: center;">14.8926</td>
                    <td style="padding: 5px 4px; text-align: center;">10.0252</td>
                </tr>
                <tr>
                    <td style="padding: 5px 4px; white-space: nowrap;">RandomForest（原設定）</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">② 隨機 5 折</td>
                    <td style="padding: 5px 4px; text-align: center;">0.4728</td>
                    <td style="padding: 5px 4px; text-align: center;">14.9432</td>
                    <td style="padding: 5px 4px; text-align: center;">10.1023</td>
                </tr>
                <tr style="background: rgba(248, 113, 113, 0.22); font-weight: 700; border-top: 2px solid #f87171;">
                    <td style="padding: 5px 4px; white-space: nowrap;">RandomForest（原設定）</td>
                    <td style="padding: 5px 4px; white-space: nowrap;">③ GroupKFold</td>
                    <td style="padding: 5px 4px; text-align: center;">0.3332</td>
                    <td style="padding: 5px 4px; text-align: center;">16.8058</td>
                    <td style="padding: 5px 4px; text-align: center;">11.6133</td>
                </tr>
            </tbody>
        </table>
        <div style="margin-top: 8px; font-size: 0.7rem; color: #9ca3af;">
            註：③ 的分組鍵為「歌名‖作者」；藍底為 GroupKFold 基準，紅底為 RandomForest 洩露落差最大的一列。
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Leakage Audit Summary</span><span style="font-size: 1.6rem; color: #9ca3af;">各實驗設定的可比性</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; margin-top: 6px; font-size: 0.85rem;">
    <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.3;">
        <colgroup>
            <col style="width: 32%;">
            <col style="width: 11%;">
            <col style="width: 11%;">
            <col style="width: 12%;">
            <col style="width: 34%;">
        </colgroup>
        <thead>
            <tr style="border-bottom: 1px solid #6b7280;">
                <th style="padding: 6px 4px; text-align: left;">實驗設定</th>
                <th style="padding: 6px 4px; text-align: center;">RMSE</th>
                <th style="padding: 6px 4px; text-align: center;">R²</th>
                <th style="padding: 6px 4px; text-align: center;">Pearson_r</th>
                <th style="padding: 6px 4px; text-align: left;">洩漏風險 / 可比性</th>
            </tr>
        </thead>
        <tbody>
            <tr style="background: rgba(248, 113, 113, 0.22); font-weight: 700; border-top: 2px solid #f87171;">
                <td style="padding: 8px 4px;">E1 Kaggle 式（114k 列 + genre + 隨機 5 折）</td>
                <td style="padding: 8px 4px; text-align: center;">15.300</td>
                <td style="padding: 8px 4px; text-align: center;">0.529</td>
                <td style="padding: 8px 4px; text-align: center;">0.729</td>
                <td style="padding: 8px 4px; color: #fecaca;">高風險：未去重且隨機切分，同一首歌跨折洩露</td>
            </tr>
            <tr>
                <td style="padding: 8px 4px;">RF｜前人設定重現｜隨機 80/20（去重）</td>
                <td style="padding: 8px 4px; text-align: center;">14.893</td>
                <td style="padding: 8px 4px; text-align: center;">0.469</td>
                <td style="padding: 8px 4px; text-align: center;">—</td>
                <td style="padding: 8px 4px; color: #fde68a;">中風險：已去重，但隨機切分仍有同曲／同作者洩露</td>
            </tr>
            <tr>
                <td style="padding: 8px 4px;">RF｜Weka 特徵組｜隨機 5 折（去重）</td>
                <td style="padding: 8px 4px; text-align: center;">17.182</td>
                <td style="padding: 8px 4px; text-align: center;">0.303</td>
                <td style="padding: 8px 4px; text-align: center;">0.552</td>
                <td style="padding: 8px 4px; color: #fde68a;">中風險：已去重但隨機切分，標的為均值</td>
            </tr>
            <tr style="background: rgba(34, 197, 94, 0.14);">
                <td style="padding: 8px 4px;">RF｜Weka 特徵組｜GroupKFold（去重）</td>
                <td style="padding: 8px 4px; text-align: center;">19.070</td>
                <td style="padding: 8px 4px; text-align: center;">0.141</td>
                <td style="padding: 8px 4px; text-align: center;">0.382</td>
                <td style="padding: 8px 4px; color: #86efac;">低風險：同曲分組，但特徵組與 E1 不同</td>
            </tr>
        </tbody>
    </table>
    <div style="margin-top: 10px; font-size: 0.75rem; color: #9ca3af;">
        註：僅在任務、目標定義、指標與切分方式完全一致時，數值才能直接比較；E1 與去重組在資料列數與 target 定義上皆有差異。
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Tune Hyperparameters</span><span style="font-size: 1.6rem; color: #9ca3af;">HGB · RandomizedSearchCV</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 24px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 56%; box-sizing: border-box; min-width: 0;">
        <p style="font-size: 1.15rem; font-weight: 600; line-height: 1.55; margin: 0 0 12px 0;">
            調參只帶來小幅改進：<b>RMSE 15.905 → 15.797</b>，遠小於特徵與切分方式的影響。
        </p>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; font-size: 0.85rem; line-height: 1.3;">
            <colgroup>
                <col style="width: 30%;">
                <col style="width: 32%;">
                <col style="width: 20%;">
                <col style="width: 18%;">
            </colgroup>
            <thead>
                <tr style="border-bottom: 1px solid #6b7280;">
                    <th style="padding: 6px 4px; text-align: left;">Google 調參項目</th>
                    <th style="padding: 6px 4px; text-align: left;">HGB 對應參數</th>
                    <th style="padding: 6px 4px; text-align: center;">搜尋範圍</th>
                    <th style="padding: 6px 4px; text-align: center;">最佳值</th>
                </tr>
            </thead>
            <tbody>
                <tr style="border-bottom: 1px solid #2d2d2d;">
                    <td style="padding: 8px 4px;">層數／單元數（複雜度）</td>
                    <td style="padding: 8px 4px;">max_leaf_nodes</td>
                    <td style="padding: 8px 4px; text-align: center;">15–79</td>
                    <td style="padding: 8px 4px; text-align: center;"><b>74</b></td>
                </tr>
                <tr style="border-bottom: 1px solid #2d2d2d;">
                    <td style="padding: 8px 4px;">Dropout（正則化）</td>
                    <td style="padding: 8px 4px;">l2_regularization<br>min_samples_leaf</td>
                    <td style="padding: 8px 4px; text-align: center;">1e-3–10<br>20–199</td>
                    <td style="padding: 8px 4px; text-align: center;"><b>0.040<br>34</b></td>
                </tr>
                <tr style="border-bottom: 1px solid #2d2d2d;">
                    <td style="padding: 8px 4px;">Learning rate（從小開始）</td>
                    <td style="padding: 8px 4px;">learning_rate<br>（early stopping，max_iter=1000）</td>
                    <td style="padding: 8px 4px; text-align: center;">0.02–0.2</td>
                    <td style="padding: 8px 4px; text-align: center;"><b>0.022</b></td>
                </tr>
            </tbody>
        </table>
        <div style="margin-top: 8px; font-size: 0.75rem; color: #9ca3af;">
            註：目前只在 C1 特徵上調參，最終特徵（C1＋文字＋作者）尚未重調；若重調，作者目標編碼須放進每一折內部計算。
        </div>
    </div>
    <div style="width: 44%; box-sizing: border-box; min-width: 0;">
        <ul style="font-size: 0.95rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li><b>搜尋設定</b>：20 組隨機組合 × GroupKFold(5)（歌曲分組），共 100 次擬合，CV RMSE 15.965</li>
            <li><b>留出 20% 歌曲</b>：預設 R² 0.3936 → 調參後 <b>0.4018</b></li>
            <li><b>切分要一致</b>：搜尋若用隨機切分，同曲跨折洩露會讓參數偏向過擬合</li>
        </ul>
        <div style="font-size: 1rem; font-weight: 700; margin: 14px 0 6px 0;">各種改進的 R² 增益</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; font-size: 0.85rem; line-height: 1.3;">
            <colgroup>
                <col style="width: 62%;">
                <col style="width: 38%;">
            </colgroup>
            <tbody>
                <tr style="background: rgba(248, 113, 113, 0.16);">
                    <td style="padding: 7px 4px;">HGB 調參（C1）</td>
                    <td style="padding: 7px 4px; text-align: center;">+0.008</td>
                </tr>
                <tr style="background: rgba(34, 197, 94, 0.14); font-weight: 700;">
                    <td style="padding: 7px 4px;">文字結構＋高頻詞（歌曲分組 5 折）</td>
                    <td style="padding: 7px 4px; text-align: center;">+0.090<br><span style="font-weight: 400; font-size: 0.75rem; color: #9ca3af;">0.390 → 0.480</span></td>
                </tr>
            </tbody>
        </table>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Deploy Model</span><span style="font-size: 1.6rem; color: #9ca3af;">最終評估</span>
</h1>

::content::

<p style="font-size: 1.15rem; font-weight: 600; line-height: 1.55; margin: 6px 0 12px 0;">
    模型的成績有其前提：效能取決於使用情境，<b>不宜直接當作通用的人氣預測器，故未部屬</b>。
</p>

<div style="width: 100%; box-sizing: border-box; margin-top: 6px; font-size: 0.8rem;">
    <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.3;">
        <colgroup>
            <col style="width: 20%;">
            <col style="width: 46%;">
            <col style="width: 34%;">
        </colgroup>
        <thead>
            <tr style="border-bottom: 1px solid #6b7280;">
                <th style="padding: 6px 4px; text-align: left;"></th>
                <th style="padding: 6px 4px; text-align: left;">本專案的發現</th>
                <th style="padding: 6px 4px; text-align: left;">未部署的原因／上線前需補足</th>
            </tr>
        </thead>
        <tbody>
            <tr style="border-bottom: 1px solid #2d2d2d;">
                <td style="padding: 8px 4px; font-weight: 700; color: #FFE45E;">正式資料與訓練／評估資料同分布</td>
                <td style="padding: 8px 4px;">
                    已知作者的新歌 R² <b>0.647</b>；新作者（冷啟動）R² <b>0.447</b><br>
                    Kaggle 式隨機切分的 0.47–0.53 含洩露，不能當上線效能<br>
                    n_genres 由資料集重複列算出，新歌沒有此值；資料為 114 種 genre 各約 1,000 首，並非真實曲庫分布
                </td>
                <td style="padding: 8px 4px;">效能隨情境差異大，無法保證與正式資料同分布；須先定義服務情境，以分組切分的數字回報，且特徵限用 <b>C1</b>（不含 n_genres）</td>
            </tr>
            <tr style="border-bottom: 1px solid #2d2d2d;">
                <td style="padding: 8px 4px; font-weight: 700; color: #FFE45E;">定期用新資料重新評估</td>
                <td style="padding: 8px 4px;">
                    popularity 是隨時間變動的快照，資料沒有時間欄位，無法驗證漂移<br>
                    81–100 分的歌曲平均僅被預測為 41.27，不適合用來挑選爆款
                </td>
                <td style="padding: 8px 4px;">缺少時間資訊與新曲目，無法做重新評估；上線前須取得新資料，並依人氣區間監控 RMSE 與偏差</td>
            </tr>
            <tr style="border-bottom: 1px solid #2d2d2d;">
                <td style="padding: 8px 4px; font-weight: 700; color: #FFE45E;">分布改變就重新訓練</td>
                <td style="padding: 8px 4px;">誤差集中在兩端（零值膨脹、高人氣縮水），分布一變這兩端最先惡化</td>
                <td style="padding: 8px 4px;">尚無重訓依據；上線前須訂定區間誤差門檻，超標或曲庫更新時重訓，並沿用 GroupKFold 驗證</td>
            </tr>
        </tbody>
    </table>
    <div style="margin-top: 12px; font-size: 0.8rem; line-height: 1.6; color: #9ca3af;">
        <b style="color: #FFE45E;">結論</b>：現有結果只能支撐「已知作者的新歌」，不足以涵蓋新作者與不同曲庫。
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>結論</span><span style="font-size: 1.6rem; color: #9ca3af;">Conclusion</span>
</h1>

::content::

<div style="font-size: 1.25rem; line-height: 1.8; margin-top: 14px;">
    <ul>
        <li style="margin-bottom: 14px;">
            <b style="color: #FFE45E;">音訊特徵影響有限</b>：<b>音樂類型（genre）</b>是影響最大的特徵，其次是<b>作者</b>。
        </li>
        <li style="margin-bottom: 14px;">
            <b style="color: #FFE45E;">資料彼此掛鉤，切分要小心</b>：同一首歌有多個 genre、同一位作者有多首歌，切分方式會直接左右評估結果。
        </li>
        <li style="margin-bottom: 14px;">
            <b style="color: #FFE45E;">作者特徵的洩露最嚴重</b>：目標編碼的內層切分必須與外層 GroupKFold 對齊，否則分數會虛高或失真。
        </li>
        <li>
            <b style="color: #FFE45E;">調參增益小，部署要先定義情境</b>：HGB 調參僅使 R² 0.394 → 0.402，遠小於特徵（+0.090）與切分的影響；上線時應以分組切分的效能（已知作者 0.647／新作者 0.447）為準，並監控兩端誤差。
        </li>
    </ul>
</div>

---
transition: slide-left
layout: section
color: dark
---

<h1 style="font-size: 2.6rem; padding: 8px 0; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>心得</span>
</h1>
<h2 style="font-size: 2rem; line-height: 1.2; margin-top: 14px;">
    當曲風與作者等特徵彼此牽動時，即使單看曲風重疊做了處理，模型仍可能靠作者的歷史均分猜分，一旦遇到新作者便難以泛化。
</h2>