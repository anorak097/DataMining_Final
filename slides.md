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
				<li>包含 125 種音樂種類</li>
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
   <span>Explore Data</span><span style="font-size: 2rem; color: gray;">track_id</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 58%; padding-right: 20px; box-sizing: border-box;">
            <h2>使用程式檢查所有同個 track_id 下除了 track_genre 是否還有不同。
			<div v-click="1"><br>發現 720 筆不同都是在 <span style="background:#FFE45E; color:black;">popularity</span>
			<ul v-click="2">
				<li>資料處理時取 popularity 的 Mean</li>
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
   <span>Explore Data</span><span style="font-size: 2rem; color: gray;">artists</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 50%; padding-right: 20px; box-sizing: border-box;">
            <h2>

- artists
  - "The artists' names who performed the track. If there is more than one artist, they are separated by a ;"

<span v-click="1">用程式轉換為作者 (被 ";" 隔開的單位) 數 n_artists</span>
</h2>
		</div>
        <div style="width: 50%; box-sizing: border-box; text-align: center;">
            <img src = "./public/">
		</div>
	</div>
</div>

<!-- ---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Explore Data</span><span style="font-size: 2rem; color: gray;">album_name & track_name</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 50%; padding-right: 20px; box-sizing: border-box;">
            <h2>

- album_name
  - 基於同個專輯內會有需多歌，且歌名與專輯大多沒有關聯，將此特徵移除。
- track_name
  - 

<span v-click="1">用程式轉換為作者 (被 ; 隔開的單位) 數 n_artists</span>
</h2>
		</div>
        <div style="width: 50%; box-sizing: border-box; text-align: center;">
            <img src = "./public/">
		</div>
	</div>
</div> -->

---
transition: slide-left
layout: top-title
color: dark
---
::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold;  display: flex; justify-content: space-between;">
   <span>Explore Data</span><span style="font-size: 2rem; color: gray;">track_genre</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box;">
        <div style="width: 58%; padding-right: 20px; box-sizing: border-box;">
            <h2>

- track_genre
  - 114 種，各 1000 項

</h2>
		</div>
        <div style="width: 42%; box-sizing: border-box; text-align: center;">
            <img src = "./public/track_genre.png">
		</div>
	</div>
</div>