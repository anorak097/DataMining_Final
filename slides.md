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

<h1 style="font-size: 2.5rem; font-weight: bold;">高等資料探勘期末報告</h1>
<h1 style="font-size: 4.5rem; margin-top: 10px; font-weight: bold;">Spotify Tracks Dataset</h1>
<h2 style="font-size: 1.8rem; color: #FFE45E; margin-top: 16px;">Exploring the Determinants of Music Popularity</h2>


---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Gather Data</span><span style="font-size: 2rem; color: gray;">Spotify Tracks Dataset</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 58%; padding-right: 20px; box-sizing: border-box;">
            <h2>使用 Kaggle 上的<br><a href="https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset/data">🎹 Spotify Tracks Dataset</a><br>
			<ul>
				<li>包含 114 種音樂種類</li>
				<li>114000 筆資料</li>
				<li>使用 CSV 形式儲存</li>
			</ul>
            目標：探討音樂流行度的決定因素
			</h2>
		</div>
        <div style="width: 42%; box-sizing: border-box; text-align: center;">
            <img src = "./public/Gather_Data.png">
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Explore Data</span><span style="font-size: 2rem; color: gray;">datasets.csv</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 58%; padding-right: 20px; box-sizing: border-box;">
            <h2>分析 dataset.csv 與 kaggle 中對於資料集的介紹發現了一個問題<br>
			<ul>
				<li><b>track_id</b> </li>
			</ul>
			"The <span style="background:#FFE45E; color:black;">Spotify ID</span> for the track"<br><div style="text-align:center" v-click="1"><span style="background:#FFE45E; color:black;">89741 < 114000</span></div>
				<div style="width: 100%; display: flex; box-sizing: border-box; padding-top: 20px;">
					<div style="width: 42%; padding-right: 20px; box-sizing: border-box;"><img src="./public/track_id.png"></div><div div style="width: 58%; box-sizing: border-box;" v-click="2">因為同一首歌被標上不同音樂類型 (track_genre)</div>
				</div>
			</h2>
		</div>
        <div style="width: 42%; box-sizing: border-box; text-align: center;">
            <img src = "./public/Explore_Your_Data.png">
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::
 
<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Explore Data</span><span style="font-size: 2rem; color: gray;">popularity</span>
</h1>
 
::content::
 
<div style="width: 100%; display: flex; align-items: flex-start; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 62%; padding-right: 24px; box-sizing: border-box;">
        <h2 style="margin: 0 0 12px 0; line-height: 1.4;">
            合併 track_id 後，popularity = 0 的歌仍有
            <span style="background:#FFE45E; color:black; padding: 0 6px;">9,348 首（10.4%）</span>
        </h2>
        <ul style="font-size: 1.05rem; line-height: 1.7; margin: 0 0 6px 0;">
            <li>原始 114,000 列中有 16,020 列為 0（約 14%）</li>
            <li v-click="1">零值集中在特定 genre，差異很大</li>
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
                <span style="font-size: 0.9rem; color: #9ca3af;">→ 推測與計算方法有關，不一定代表真的沒人聽</span>
            </li>
        </ul>
    </div>
    <div style="width: 38%; box-sizing: border-box; text-align: center;">
        <img src="./public/popularity.png" style="display: block; margin: 0 auto;">
        <div style="font-size: 0.75rem; color: gray; margin-top: 4px;">Weka：popularity 分布，最左邊的高柱主要為 0</div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Explore Data</span><span style="font-size: 2rem; color: gray;">相關性</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 50%; padding-right: 20px; box-sizing: border-box;">
            <h2>可從最左欄的對 popularity 相關性看到，所有特徵對於 popularity 關係都不大，最大的 |r| 也只有 0.128 (instrumentalness)
			</h2>
		</div>
        <div style="width: 50%; box-sizing: border-box; text-align: center;">
            <img src = "./public/correlation_matrix.png">
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Prepare and PreProcess Data
</span><span style="font-size: 2rem; color: gray;">weka</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <h2>在使用 Weka 查看資料分佈時，順便用 Weka 內建的迴歸模型做了簡單處理文字後的預測結果作為後續實驗基準。</h2>
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 50%; padding-right: 20px; box-sizing: border-box;">
            <h2>
			<ul>
				<li><b>artists</b> </li>
			</ul>
			"The artists' names who performed the track. If there is more than one artist, they are separated by a ;"<br><br>
			用程式轉換為作者 (被 ";" 隔開的單位) 數 → n_artists</h2>
		</div>
        <div style="width: 50%; box-sizing: border-box; padding-left: 20px;">
            <h2>
			<ul>
				<li><b>track_name / album_name</b> </li>
			</ul>
			名稱中的 ' 會干擾 weka 載入<br><br>
			將干擾 weka 載入的字元刪除並記錄數目取代原先特徵 → album_name_removed &
            track_name_removed</h2>
		</div>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Prepare and PreProcess Data</span><span style="font-size: 2rem; color: gray;">track_id</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 58%; padding-right: 20px; box-sizing: border-box;">
            <h2>使用程式檢查所有同個 track_id 下除了 track_genre 是否還有不同。
			<div v-click="1"><br>發現 720 筆不同都是在 <span style="background:#FFE45E; color:black;">popularity</span>
			<ul v-click="2">
				<li>合併同個 track_id 的資料</li>
				<li>將 track_genres 數目取代 track_genres → n_genres</li>
				<li>取 popularity 的 Mean</li>
			</ul>
			</div>
			</h2>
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
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Build, Train, and Evaluate Model</span><span style="font-size: 2rem; color: gray;">weka</span>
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
                        <td style="padding: 14px 12px; color: #d1d5db;">rules.ZeroR (基準)</td>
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
                    線性模型難以捕捉關係<br>
                    <span style="font-size: 0.95rem; color: #9ca3af;">（Correlation 僅 0.1912）</span>
                </li>
                <li style="margin-bottom: 12px;">
                    樹模型表現明顯較佳，<br>
                    <b style="color: #FFE45E;">RandomForest</b> 達最佳基準
                </li>
                <li>
                    後續 Colab 進階模型將挑戰<br>
                    <span style="display: inline-block; margin-top: 6px; background: #FFE45E; color: #111; font-weight: bold; padding: 2px 10px; border-radius: 4px;">RMSE 17.20</span>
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

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Prepare and PreProcess Data</span><span style="font-size: 2rem; color: gray;">Colab</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: center; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 52%; padding-right: 24px; box-sizing: border-box;">
        <h2 style="margin-bottom: 12px;">
            Weka 難以處理的文字欄位，改用 Python 轉成可建模的特徵
        </h2>
        <ul style="font-size: 1.1rem; line-height: 1.8;">
            <li><b>多值欄位展開</b>：<code>track_genre</code> → 114 欄 multi-hot ＋ <code>n_genres</code>；<code>artists</code> → <code>n_artists</code></li>
            <li><b>重複資料合併</b>：重複的 <code>track_id</code> 合併為一筆，popularity 取平均（89,741 首）</li>
            <li><b>作者 target encoding</b>：把作者轉成歷史平均人氣，內層交叉驗證防洩漏</li>
            <li><b>文字控制切分</b>：以「歌名‖作者」做 GroupKFold，同一首歌不跨訓練／測試集</li>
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

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Build, Train, and Evaluate</span><span style="font-size: 2rem; color: gray;">Colab</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: center; box-sizing: border-box; margin-top: 10px;">
    <div style="width: 44%; padding-right: 24px; box-sizing: border-box;">
        <h2 style="margin-bottom: 12px;">
        <ul style="font-size: 1.05rem; line-height: 1.8;">
            <li><b>目標</b>：預測 popularity（0–100）</li>
            <li><b>基準線</b>：ZeroR（預測平均值），RMSE 20.58</li>
            <li><b>模型</b>：HistGradientBoosting</li>
            <li><b>驗證</b>：5 折 GroupKFold，同一首歌不跨折</li>
            <li><b>指標</b>：RMSE、MAE、R²</li>
        </ul>
        </h2>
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
            音訊特徵只能解釋約 10% 的變異，加入 genre 後 R² 提升約 4 倍
        </div>
        <div style="margin-top: 8px; font-size: 0.65rem; color: gray;">
            A＝13 個音訊欄位；B＝A ＋ explicit、n_artists、n_genres；C＝B ＋ 114 個 genre_* ｜ 5 折 GroupKFold 平均 ｜ 「排除 0」＝只含 popularity > 0（80,393 首）
        </div>
    </div>
</div>

---
transition: slide-left
layout: section
color: dark
---

<h1 style="font-size: 2.5rem; font-weight: bold;">心得</h1>
<h1 style="font-size: 4.2rem; margin-top: 10px; font-weight: bold;">成功驗證 Evidential Alignment 有效性</h1>
<h2 style="font-size: 1.8rem; color: #FFE45E; margin-top: 16px;">無需群組標籤即可將 WGA 提升逾 17%，未來可進一步導入多種子平均與重新提取第一階段特徵以完全追平論文 92.20% 標竿</h2>