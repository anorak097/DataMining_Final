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
        <!-- 左側表格區 -->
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
                        <td style="text-align: center; padding: 14px 12px;">0.0000</td>
                        <td style="text-align: center; padding: 14px 12px;">17.2068</td>
                        <td style="text-align: center; padding: 14px 12px;">20.5618</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #2d2d2d;">
                        <td style="padding: 14px 12px; color: #d1d5db;">functions.LinearRegression</td>
                        <td style="text-align: center; padding: 14px 12px;">0.1789</td>
                        <td style="text-align: center; padding: 14px 12px;">16.6280</td>
                        <td style="text-align: center; padding: 14px 12px;">20.2346</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #2d2d2d;">
                        <td style="padding: 14px 12px; color: #d1d5db;">trees.REPTree</td>
                        <td style="text-align: center; padding: 14px 12px;">0.3451</td>
                        <td style="text-align: center; padding: 14px 12px;">15.2593</td>
                        <td style="text-align: center; padding: 14px 12px;">19.5821</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #2d2d2d;">
                        <td style="padding: 14px 12px; color: #d1d5db;">trees.M5P</td>
                        <td style="text-align: center; padding: 14px 12px;">0.3679</td>
                        <td style="text-align: center; padding: 14px 12px;">15.1653</td>
                        <td style="text-align: center; padding: 14px 12px;">19.1647</td>
                    </tr>
                    <tr style="background: rgba(255, 228, 94, 0.14); border-bottom: 2px solid #FFE45E; font-weight: bold;">
                        <td style="padding: 14px 12px; color: #FFE45E;">trees.RandomForest</td>
                        <td style="text-align: center; padding: 14px 12px; color: #FFE45E;">0.5390</td>
                        <td style="text-align: center; padding: 14px 12px; color: #FFE45E;">13.2788</td>
                        <td style="text-align: center; padding: 14px 12px; color: #FFE45E;">17.3444</td>
                    </tr>
                </tbody>
            </table>
            <div style="font-size: 0.9rem; color: #9ca3af; margin-top: 14px; text-align: right;">
                驗證方式：Percentage split 70% random ｜ 測試集：26,922 筆
            </div>
        </div>
        <!-- 右側觀察卡片 -->
        <div style="width: 37%; background: rgba(255, 255, 255, 0.04); border-left: 4px solid #FFE45E; border-radius: 0 10px 10px 0; padding: 24px 26px; display: flex; flex-direction: column; justify-content: center; box-sizing: border-box;">
            <h3 style="color: #FFE45E; font-size: 1.45rem; font-weight: bold; margin: 0 0 18px 0;">Baseline 觀察</h3>
            <ul style="padding-left: 20px; margin: 0; font-size: 1.08rem; line-height: 1.75; color: #e5e7eb;">
                <li style="margin-bottom: 12px;">
                    線性模型難以捕捉關係<br>
                    <span style="font-size: 0.95rem; color: #9ca3af;">（Correlation 僅 0.1789）</span>
                </li>
                <li style="margin-bottom: 12px;">
                    樹模型表現明顯較佳，<br>
                    <b style="color: #FFE45E;">RandomForest</b> 達最佳基準
                </li>
                <li>
                    後續 Colab 進階模型將挑戰<br>
                    <span style="display: inline-block; margin-top: 6px; background: #FFE45E; color: #111; font-weight: bold; padding: 2px 10px; border-radius: 4px;">RMSE 17.34</span>
                </li>
            </ul>
        </div>
    </div>
</div>
