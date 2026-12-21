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

<!-- 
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
            <li><b>文字控制切分</b>：改以「歌名‖作者」做 GroupKFold，同一首歌不跨訓練／測試集</li>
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
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Build, Train, and Evaluate</span><span style="font-size: 1.7rem; color: #9ca3af;">Colab vs Weka</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.18rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            在 Colab 復現 Weka 實驗並比較折法，發現原交叉驗證存在<b>資料洩露</b>。若無洩露，GroupKFold 應接近隨機 5 折，但 RMSE 差近 <b>2</b>、R² 直接腰斬。
        </p>
        <ul style="font-size: 0.9rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>Weka 特徵組：RMSE 17.182 → 19.070（<b>+1.888</b>）</li>
            <li>去掉 _removed：RMSE 17.230 → 19.166（<b>+1.936</b>）</li>
            <li>未去重 + genre：隨機 5 折虛高至 <b>R² = 0.529</b></li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">折法與資料洩露對照結果</div>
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
            註：藍底依 <code>track_id</code> 去重（89,741 筆，<code>popularity</code> 取均值）；紅底為未去重（114,000 列）且隨機 5 折的反例，跨曲風洩露導致分數虛高。
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Artist Features & Leakage Trap</span><span style="font-size: 1.7rem; color: #9ca3af;">In [14] & In [15]</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.5rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            作者目標編碼若在內層用隨機切分，會把<b>群組洩露</b>帶進模型，R² 從 0.353 摔到 <b>0.204</b>；改用分組內層才能穩健拉升至 <b>0.364</b>。
        </p>
        <ul style="font-size: 1.2rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>作者分組：分組內層較無特徵多出 <b>+0.010</b></li>
            <li>歌曲分組參考：單階段 + 作者特徵 <b>R² = 0.549</b></li>
            <li>實務原則：內層編碼必須對齊外層 GroupKFold</li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1.2rem; font-weight: 700; margin-bottom: 6px;">作者分組 C1 內層編碼對照（89,741 筆）</div>
        <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.25; font-size: 1.2rem;">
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
            註：紅底為洩露陷阱列；0.549 為 In [14] 歌曲分組單階段 + 作者特徵之 OOF R²（0.5487）。
        </div>
    </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Known vs Unseen Artists</span><span style="font-size: 1.7rem; color: #9ca3af;">In [16] Cold Start</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.5rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            歌曲分組下 91.8% 樣本曾見過作者，模型能吃到歷史人氣；一旦遇到<b>未見作者</b>，R² 從 0.568 掉到 <b>0.254</b>。
        </p>
        <ul style="font-size: 1.2rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>已知作者：RMSE 較 ZeroR 降 <b>7.11</b></li>
            <li>未見作者：RMSE 較 ZeroR 僅降 <b>2.47</b></li>
            <li>代表音訊與 genre 對新歌手解釋力有限</li>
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

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Text Features & Gain</span><span style="font-size: 1.7rem; color: #9ca3af;">In [20] 5-Fold R²</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.15rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            歌名與專輯結構特徵帶來最大增益（<b>+0.073~+0.075</b>），高頻詞再補 <b>+0.017~+0.019</b>，跨作者切分仍有效。
        </p>
        <ul style="font-size: 0.9rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>結構特徵含長度、括號、版本詞（remix/live 等）</li>
            <li>高頻詞為前 50 個歌名 token one-hot</li>
            <li>兩組切分累計提升皆近 <b>+0.09</b> R²</li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">逐特徵組 R² 與增益對照</div>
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

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Two-Stage, Tuning & Error</span><span style="font-size: 1.7rem; color: #9ca3af;">In [14], [18], [19]</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 40%; box-sizing: border-box;">
        <p style="font-size: 1.15rem; font-weight: 600; line-height: 1.55; margin: 0 0 14px 0;">
            兩階段與調參皆有小幅改進，但誤差高度集中在<b>零值膨脹</b>與<b>高人氣縮水</b>兩端。
        </p>
        <ul style="font-size: 0.9rem; line-height: 1.65; margin: 0; padding-left: 1.1rem;">
            <li>兩階段（歌曲分組）：R² <b>0.549 → 0.557</b>（RMSE 13.822 → 13.693）</li>
            <li>HGB 調參（C1 測試集）：RMSE <b>15.905 → 15.797</b>（R² 0.4018）</li>
            <li>0 分均預測 24.11；81–100 分均預測 41.27</li>
        </ul>
    </div>
    <div style="width: 60%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">各人氣區間 OOF 預測與誤差（In [19]）</div>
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

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Genre Popularity Clusters</span><span style="font-size: 1.7rem; color: #9ca3af;">In [21] k = 3</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 48%; box-sizing: border-box; font-size: 0.8rem; min-width: 0;">
        <div style="font-size: 1rem; font-weight: 700; margin-bottom: 6px;">Wasserstein 階層分群三群摘要</div>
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
            音訊距離 vs 人氣距離：Spearman <b>ρ = 0.095</b>（Mantel <b>p = 0.0260</b>），曲風人氣結構主要受平台生態與零值比例驅動，而非單純聽感。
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
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Kaggle Baseline Comparison</span><span style="font-size: 1.7rem; color: #9ca3af;">Leakage Audit</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; margin-top: 6px; font-size: 0.82rem;">
    <table style="width: 100%; border-collapse: collapse; table-layout: fixed; margin: 0; line-height: 1.3;">
        <colgroup>
            <col style="width: 30%;">
            <col style="width: 12%;">
            <col style="width: 12%;">
            <col style="width: 12%;">
            <col style="width: 34%;">
        </colgroup>
        <thead>
            <tr style="border-bottom: 1px solid #6b7280;">
                <th style="padding: 6px 4px; text-align: left;">實驗設定</th>
                <th style="padding: 6px 4px; text-align: center;">RMSE</th>
                <th style="padding: 6px 4px; text-align: center;">R²</th>
                <th style="padding: 6px 4px; text-align: center;">Pearson_r</th>
                <th style="padding: 6px 4px; text-align: left;">洩漏風險／可比性</th>
            </tr>
        </thead>
        <tbody>
            <tr style="background: rgba(248, 113, 113, 0.22); font-weight: 700; border-top: 2px solid #f87171;">
                <td style="padding: 8px 4px;">E1 Kaggle 式（114k 列 + genre + 隨機 5 折）</td>
                <td style="padding: 8px 4px; text-align: center;">15.300</td>
                <td style="padding: 8px 4px; text-align: center;">0.529</td>
                <td style="padding: 8px 4px; text-align: center;">0.729</td>
                <td style="padding: 8px 4px; color: #fecaca;">高風險：未去重且隨機切分，同曲跨折洩露</td>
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
            <tr>
                <td style="padding: 8px 4px;">外部 Kaggle 公開基準</td>
                <td style="padding: 8px 4px; text-align: center;">—</td>
                <td style="padding: 8px 4px; text-align: center;">—</td>
                <td style="padding: 8px 4px; text-align: center;">—</td>
                <td style="padding: 8px 4px; color: #9ca3af;">未納入：本檔無對應切分與指標可直比</td>
            </tr>
        </tbody>
    </table>
    <div style="margin-top: 10px; font-size: 0.74rem; color: #9ca3af;">
        註：僅在任務、目標定義、指標與切分完全一致時才可直接比較數值；E1 與去重組在列數與 target 定義上皆有差異。
    </div>
</div>

---
transition: slide-left
layout: iframe-right
url: https://www.kaggle.com/embed/radiantbright/spotify-popularity-predictor?kernelSessionId=324943971
color: dark
---

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; ">
   <span>spotify-popularity-predictor</span><br><span style="font-size: 2rem; color: gray;">前人結果</span>
</h1>
<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <h2>在第 20 格的輸出，可以看到最佳 RMSE 為 14.89、R^2 0.4693，所以我試著重現了他的實驗</h2>
	</div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 2.6rem; padding-top: 8px; padding-bottom: 8px; font-weight: bold; display: flex; justify-content: space-between; align-items: baseline;">
    <span>Kaggle Replication & Split Audit</span><span style="font-size: 1.7rem; color: #9ca3af;">89,741 × 126</span>
</h1>

::content::

<div style="width: 100%; display: flex; align-items: flex-start; gap: 20px; box-sizing: border-box; margin-top: 6px;">
    <div style="width: 34%; box-sizing: border-box;">
        <p style="font-size: 1.12rem; font-weight: 600; line-height: 1.55; margin: 0 0 12px 0;">
            在去重資料上重現前人設定，隨機切分能逼近 <b>RMSE 14.89 / R² 0.469</b>，但切到 GroupKFold 後 RandomForest 掉最重（<b>-0.140 R²</b>）。
        </p>
        <ul style="font-size: 0.88rem; line-height: 1.6; margin: 0; padding-left: 1.1rem;">
            <li>群數 81,207 / 歌曲 89,741</li>
            <li>≥2 首群組 4,747（涉及 <b>13,281</b> 首）</li>
            <li>RF 隨機 80/20 → GroupKFold：RMSE <b>+1.913</b></li>
        </ul>
    </div>
    <div style="width: 66%; box-sizing: border-box; font-size: 0.77rem; min-width: 0;">
        <div style="font-size: 0.98rem; font-weight: 700; margin-bottom: 6px;">模型 × 切分對照結果</div>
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
            註：③ 分組鍵為「歌名‖作者」；藍底為 GroupKFold 基準，紅底為 RandomForest 洩露落差最大列。
        </div>
    </div>
</div>

---
transition: slide-left
layout: section
color: dark
---

<h1 style="font-size: 2.5rem; font-weight: bold;">心得</h1>
<h1 style="font-size: 2rem; margin-top: 10px; font-weight: bold;">音訊特徵影響不大，音樂類型是影響最多的特徵，而作者這特徵影響也很大。<br>在訓練時的切分在這種有多項特徵彼此掛鉤的資料，會需要注意洩露的問題，以這次為例，作者這項特徵洩露的問題很重。</h1> -->



<h1 style="font-size: 2.5rem; font-weight: bold;">高等資料探勘期末報告</h1>
<h1 style="font-size: 4.5rem; margin-top: 10px; font-weight: bold;">Spotify Tracks Dataset</h1>
<h2 style="font-size: 1.8rem; color: #FFE45E; margin-top: 16px;">Exploring the Determinants of Music Popularity</h2>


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
    <span>心得</span><span style="font-size: 1.6rem; color: #9ca3af;">Takeaways</span>
</h1>

::content::

<div style="font-size: 1.4rem; line-height: 1.9; margin-top: 20px;">
    <ul>
        <li style="margin-bottom: 18px;">
            <b style="color: #FFE45E;">音訊特徵影響有限</b>：<b>音樂類型（genre）</b>是影響最大的特徵，其次是<b>作者</b>。
        </li>
        <li style="margin-bottom: 18px;">
            <b style="color: #FFE45E;">資料彼此掛鉤，切分要小心</b>：同一首歌有多個 genre、同一位作者有多首歌，切分方式會直接左右評估結果。
        </li>
        <li>
            <b style="color: #FFE45E;">作者特徵的洩露最嚴重</b>：目標編碼的內層切分必須與外層 GroupKFold 對齊，否則分數會虛高或失真。
        </li>
    </ul>
</div>