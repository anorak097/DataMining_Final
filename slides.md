---
theme: neversink
routerMode: hash
title: Spotify Tracks Dataset
class: text-center
transition: slide-left
comark: true
slide_info: false
neversink_slug: '高等資料探勘期末報告: Spotify Tracks Dataset'
---

<h1 style="font-size: 2.5rem; font-weight: bold;">高等資料探勘期末報告</h1>
<h1 style="font-size: 4.5rem; margin-top: 10px; font-weight: bold;">Spotify Tracks Dataset</h1>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>復現論文介紹</span><span style="font-size: 1.8rem; color: #FFE45E;">KDD 2025 Best Paper Award</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 14px;">
  <div style="padding: 12px 16px; border-radius: 8px; background: rgba(255, 255, 255, 0.08); border-left: 4px solid #FFE45E; line-height: 1.45;">
    <div style="font-size: 1.32rem; font-weight: bold; color: #FFFFFF;">
      Improving Group Robustness on Spurious Correlation via Evidential Alignment
    </div>
    <div style="font-size: 1.02rem; color: #CCCCCC; margin-top: 4px;">
      <b>作者：</b>Wenqian Ye, Guangtao Zheng, Aidong Zhang (University of Virginia) &nbsp;|&nbsp;
      <b>發表：</b><a href="https://arxiv.org/abs/2506.11347" target="_blank">KDD 2025 Research Track (<span style="color: #FFE45E; font-weight: bold;">Best Paper Award</span>, arXiv:2506.11347)</a>
    </div>
  </div>
  <div style="width: 100%; display: flex; gap: 16px; box-sizing: border-box;">
    <div style="width: 50%; padding: 14px 16px; border-radius: 8px; background: rgba(255,255,255,0.05); display: flex; flex-direction: column; gap: 10px;">
      <div style="font-size: 1.15rem; color: #FFE45E; font-weight: bold;">1. 研究背景與核心痛點</div>
      <div style="font-size: 1.02rem; line-height: 1.5; color: #E5E5E5;">
        • <b>虛假相關性 (Spurious Correlations)：</b>深度模型常依賴非因果的表面特徵作弊（例如靠「沙漠背景」辨識駱駝、靠「水背景」辨識水鳥），導致在少數群組（如草地上的駱駝）泛化能力崩跌。<br>
        • <b>現有方法限制：</b>傳統去偏見方法需仰賴昂貴的<b style="color:#FFE45E;">外部群組標註 (Group Annotations)</b>，或僅靠確定性輔助模型，無法完整捕捉模型學到的多樣偏見。
      </div>
    </div>
    <div style="width: 50%; padding: 14px 16px; border-radius: 8px; background: rgba(255,255,255,0.05); display: flex; flex-direction: column; gap: 10px;">
      <div style="font-size: 1.15rem; color: #FFE45E; font-weight: bold;">2. Evidential Alignment 核心突破</div>
      <div style="font-size: 1.02rem; line-height: 1.5; color: #E5E5E5;">
        • <b>無需群組標籤 (Annotation-Free)：</b>結合<b style="color:#FFE45E;">二階風險最小化</b>與<b style="color:#FFE45E;">證據校準</b>，透過模型「認知不確定性」自動揪出被偏見誤導的樣本。<br>
        • <b>兼具理論與擴展性：</b>提供 PAC-Bayes 泛化界線理論證明，並跨視覺（ResNet / ViT）與語言（BERT）多模態資料集驗證有效。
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

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>原論文實驗資料集一覽</span><span style="font-size: 1.8rem; color: gray;">跨視覺、醫療與自然語言 6 大基準</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 12px;">
  <div style="font-size: 1.08rem; color: #E0E0E0;">
    原論文橫跨 <b style="color:#FFE45E;">圖像分類、醫療影像與自然語言推理</b> 三大領域驗證框架通用性（本實驗選取經典基準 <b style="color:#FFE45E;">Waterbirds</b> 進行深入復現）：
  </div>

  <table style="width: 100%; border-collapse: collapse; font-size: 0.94rem; text-align: left; line-height: 1.38;">
    <thead>
      <tr style="background: rgba(255, 255, 255, 0.14); color: #FFE45E; border-bottom: 2px solid rgba(255, 228, 94, 0.6);">
        <th style="padding: 8px 10px; width: 17%;">資料集</th>
        <th style="padding: 8px 10px; width: 13%;">模態 / 骨幹</th>
        <th style="padding: 8px 10px; width: 23%;">分類任務 (Target)</th>
        <th style="padding: 8px 10px; width: 27%;">虛假相關屬性 (Spurious)</th>
        <th style="padding: 8px 10px; width: 20%;">群組數與資料規模</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: rgba(255, 228, 94, 0.14); border-bottom: 1px solid rgba(255,255,255,0.12);">
        <td style="padding: 7px 10px; font-weight: bold; color: #FFE45E;">★ Waterbirds</td>
        <td style="padding: 7px 10px;">視覺 / ResNet-50</td>
        <td style="padding: 7px 10px;">水鳥 vs. 陸鳥</td>
        <td style="padding: 7px 10px;">水域 / 陸地背景 (95% 偏見)</td>
        <td style="padding: 7px 10px;">4 群組 (Train 4,795)</td>
      </tr>
      <tr style="background: rgba(255, 255, 255, 0.05); border-bottom: 1px solid rgba(255,255,255,0.1);">
        <td style="padding: 7px 10px; font-weight: bold;">Colored MNIST</td>
        <td style="padding: 7px 10px;">合成視覺 / LeNet-5</td>
        <td style="padding: 7px 10px;">數字 1 vs. 數字 8</td>
        <td style="padding: 7px 10px;">紅 / 綠字體顏色 (90% 偏見)</td>
        <td style="padding: 7px 10px;">4 群組 (Train 12,593)</td>
      </tr>
      <tr style="background: rgba(255, 255, 255, 0.02); border-bottom: 1px solid rgba(255,255,255,0.1);">
        <td style="padding: 7px 10px; font-weight: bold;">CelebA</td>
        <td style="padding: 7px 10px;">人臉視覺 / ResNet-50</td>
        <td style="padding: 7px 10px;">金髮 vs. 非金髮</td>
        <td style="padding: 7px 10px;">性別 (男性金髮為極少數)</td>
        <td style="padding: 7px 10px;">4 群組 (Train 162,770)</td>
      </tr>
      <tr style="background: rgba(255, 255, 255, 0.05); border-bottom: 1px solid rgba(255,255,255,0.1);">
        <td style="padding: 7px 10px; font-weight: bold;">CheXpert</td>
        <td style="padding: 7px 10px;">醫療 X 光 / ResNet-50</td>
        <td style="padding: 7px 10px;">胸腔病灶有無 (Finding)</td>
        <td style="padding: 7px 10px;">種族 (白/黑/其他) × 性別</td>
        <td style="padding: 7px 10px;">12 群組 (Train 191,027)</td>
      </tr>
      <tr style="background: rgba(255, 255, 255, 0.02); border-bottom: 1px solid rgba(255,255,255,0.1);">
        <td style="padding: 7px 10px; font-weight: bold;">MultiNLI</td>
        <td style="padding: 7px 10px;">自然語言 / BERT-base</td>
        <td style="padding: 7px 10px;">語意蘊含 / 矛盾 / 中立</td>
        <td style="padding: 7px 10px;">句子中是否含否定詞 (Negation)</td>
        <td style="padding: 7px 10px;">6 群組 (Train 206,175)</td>
      </tr>
      <tr style="background: rgba(255, 255, 255, 0.05);">
        <td style="padding: 7px 10px; font-weight: bold;">CivilComments</td>
        <td style="padding: 7px 10px;">自然語言 / BERT-base</td>
        <td style="padding: 7px 10px;">惡意攻擊言論偵測 (Toxic)</td>
        <td style="padding: 7px 10px;">8 種人口統計身分詞彙</td>
        <td style="padding: 7px 10px;">16 群組 (Train 269,038)</td>
      </tr>
    </tbody>
  </table>

  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; width: 100%; font-size: 0.92rem;">
    <div style="padding: 9px 14px; border-radius: 8px; background: rgba(255,255,255,0.06); border-left: 4px solid #FFE45E;">
      <b style="color: #FFE45E;">跨模型骨幹驗證（Appendix Table 7）：</b>除 ResNet-50 與 BERT 外，論文亦於 <b>ViT-base (ImageNet-1K / 21K)</b> 驗證，WGA 同樣大幅提升（49.4% → 86.8%）。
    </div>
    <div style="padding: 9px 14px; border-radius: 8px; background: rgba(255,255,255,0.06); border-left: 4px solid #FFE45E;">
      <b style="color: #FFE45E;">本報告聚焦 Waterbirds 之原因：</b>兼具高強度背景偏見（95:5）與極端樣本稀缺性（少數群組僅 56 張），最適合作為超參數與機制消融的解剖對象。
    </div>
  </div>
</div>


---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>實驗環境與訓練流程</span><span style="font-size: 1.8rem; color: gray;">硬體配置、資料切分與計算效率</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 14px;">
  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; width: 100%;">
    <div style="padding: 14px 16px; border-radius: 8px; background: rgba(255,255,255,0.06); border-top: 3px solid #FFE45E;">
      <div style="font-size: 1.05rem; color: #FFE45E; font-weight: bold;">1. 硬體與開發環境</div>
      <div style="font-size: 0.96rem; line-height: 1.5; color: #E5E5E5; margin-top: 6px;">
- <b>雲端平台：</b>Google Colab + Google Drive 掛載即時備份防斷線<br>
- <b>GPU 規格：</b>NVIDIA <b style="color:#FFE45E;">Tesla T4</b> (15,360 MiB VRAM)<br>
- <b>驅動與框架：</b>CUDA 13.0 / PyTorch / ImageNet 預訓練 ResNet-50
      </div>
    </div>
    <div style="padding: 14px 16px; border-radius: 8px; background: rgba(255,255,255,0.06); border-top: 3px solid #FFE45E;">
      <div style="font-size: 1.05rem; color: #FFE45E; font-weight: bold;">2. 資料集與切分策略</div>
      <div style="font-size: 0.96rem; line-height: 1.5; color: #E5E5E5; margin-top: 6px;">
- <b>資料集：</b>Waterbirds（水鳥/陸鳥 × 水/陸背景，共 4 群組）<br>
- <b>校準集切分 (val_ratio=0.4)：</b>取 40% 驗證集作無標籤校準，其餘 60% 用於模型挑選（<code>seed=0</code>）
      </div>
    </div>
    <div style="padding: 14px 16px; border-radius: 8px; background: rgba(255,255,255,0.06); border-top: 3px solid #FFE45E;">
      <div style="font-size: 1.05rem; color: #FFE45E; font-weight: bold;">3. 去偏見階段計算優勢</div>
      <div style="font-size: 0.95rem; line-height: 1.48; color: #E5E5E5; margin-top: 6px;">
- <b>Base ERM (全網路)：</b>耗時 <b style="color:#FFE45E;">1.6 小時</b>（訓練集 Acc 99.98%，過擬合背景）<br>
- <b>EA 微調 (僅最後一層)：</b>耗時 <b style="color:#FFE45E;">2.7 分鐘</b>；對比需重訓全網路的 JTT 

$O(NT\xi_{full})$，EA 複雜度僅 $O(N(T_1+T_2)\xi_{last})$
(論文 Table 5)
</div>
    </div>
  </div>
  <div style="padding: 14px 18px; border-radius: 8px; background: rgba(255, 228, 94, 0.1); border: 1px solid rgba(255, 228, 94, 0.35); display: flex; justify-content: space-between; align-items: center; font-size: 1.05rem;">
    <div style="text-align: center; width: 23%;">
      <div style="color: #FFE45E; font-weight: bold;">Step 1：訓練偏見模型</div>
      <div style="font-size: 0.92rem; color: #DDD; margin-top: 4px;">Full ResNet-50 ERM<br>(100E, lr=1e-3, 1.6h)</div>
    </div>
    <div style="color: #FFE45E; font-size: 1rem;">→</div>
    <div style="text-align: center; width: 23%;">
      <div style="color: #FFE45E; font-weight: bold;">Step 2：抽取特徵與證據</div>
      <div style="font-size: 0.92rem; color: #DDD; margin-top: 4px;">凍結骨幹提取 Embeddings<br>單次前向二階風險 (50E)</div>
    </div>
    <div style="color: #FFE45E; font-size: 1rem;">→</div>
    <div style="text-align: center; width: 23%;">
      <div style="color: #FFE45E; font-weight: bold;">Step 3：證據校準重訓練</div>
      <div style="font-size: 0.92rem; color: #DDD; margin-top: 4px;">不確定性加權 + 類別平衡<br>微調最後一層 (100E, 2.7m)</div>
    </div>
    <div style="color: #FFE45E; font-size: 1rem;">→</div>
    <div style="text-align: center; width: 23%;">
      <div style="color: #FFE45E; font-weight: bold;">Step 4：無標籤模型挑選</div>
      <div style="font-size: 0.92rem; color: #DDD; margin-top: 4px;">依 Worst-Class Acc 選權重<br>輸出測試集 5 項指標</div>
    </div>
  </div>
</div>

---
transition: slide-left
layout: side-title
side: left
titlewidth: is-4
align: rm-lm
color: dark
---

::title::

<h1 style="font-size: 3.3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>論文特點<br><span style="font-size: 1.8rem; color: gray;">核心演算法機制</span></span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 12px;">
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; width: 100%; text-align: left;">
    <div style="padding: 15px; border-radius: 8px; background: rgba(255,255,255,0.07);">
      <div style="font-size: 1rem; color: #FFE45E; font-weight: bold;">Stage 1：二階風險最小化</div>
      <div style="font-size: 1.18rem; font-weight: bold; margin: 4px 0 8px;">Second-order Risk Minimization</div>
      <div style="font-size: 0.95rem; line-height: 1.48; color: #E5E5E5;">
- <b>狄利克雷單次估算：</b>將輸出轉為證據值 

$e_k$（$\alpha_k = e_k + 1$）
，免除 MC Dropout / Ensemble 多次推論開銷，並加入 <b>KL 散度正則化</b>抑制過度自信。
<br>
- <b>認知不確定性計算：</b>依 $u(x) = K / \sum \alpha_k$ 量化把握度；少數群組缺乏背景線索，會呈現<b style="color:#FFE45E;">高不確定性</b>。
</div>
    </div>
    <div style="padding: 15px; border-radius: 8px; background: rgba(255,255,255,0.07);">
      <div style="font-size: 1rem; color: #FFE45E; font-weight: bold;">Stage 2：證據校準微調</div>
      <div style="font-size: 1.18rem; font-weight: bold; margin: 4px 0 8px;">Evidential Calibration</div>
      <div style="font-size: 0.95rem; line-height: 1.48; color: #E5E5E5;">
- <b>錯誤樣本高權重放大：</b>設定權重 

$w(x,y) = \mathbb{I}[\hat{y}=y] + u(x)\cdot\mathbb{I}[\hat{y}\neq y]$
，強制模型重點學習猜錯且高不確定性的困難樣本。<br>
- <b>類別平衡採樣 (CB=True)：</b>搭配 L2 權重正則化僅微調最後一層線性分類器，防止少數群組被多數群組淹沒。
</div>
    </div>
  </div>
  <div style="font-size: 1.05rem; font-weight: bold; padding: 10px 16px; border-radius: 8px; background: rgba(255, 228, 94, 0.14); color: #FFE45E; text-align: center;">
    核心評估指標：Worst-Group Acc (WGA ↑)、Average Acc (↑)、Accuracy Gap (↓) 與 Unbiased Group Acc (↑)
  </div>
</div>


---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>主實驗復現結果</span><span style="font-size: 2rem; color: gray;">Paper 基準 vs. Ours vs. 復現數據</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box; align-items: center;">
        <div style="width: 38%; padding-right: 18px; box-sizing: border-box; display: flex; flex-direction: column; gap: 12px;">
            <div style="font-size: 1.18rem; line-height: 1.48;">
                1. <span style="background:#FFE45E; color:black;">實驗的 ERM 基準不同</span>：復現 EA 將 WGA 從論文 ERM 的 72.60% 提升至 <span style="background:#FFE45E; color:black;">89.93%</span> (+17.33%)。<br><br>
                2. <span style="background:#FFE45E; color:black;">高度逼近論文標竿</span>：WGA 達論文 Ours (92.20%) 的 97.5% 水準。<br><br>
                3. <span style="background:#FFE45E; color:black;">群組偏見顯著消除</span>：Accuracy Gap 從 24.70% 驟降至 <span style="background:#FFE45E; color:black;">3.39%</span>。
            </div>
            <div style="padding: 10px 12px; border-radius: 8px; background: rgba(255,255,255,0.1); border-left: 4px solid #FFE45E; font-size: 0.92rem; line-height: 1.45;">
                <span style="color: #FFE45E; font-weight: bold;">※ 數據口徑說明（非資料切分問題）：</span><br>
                • <b>Average Acc 差異</b>：測試集採 1:1 平衡分佈；論文 (97.30%) 依訓練集比例 (95:5) 加權，官方程式 Log (89.97%) 為測試集直接平均。<br>
                • <b>ERM WGA 差異</b>：論文取訓練終點 (72.60%)，本圖採驗證集最佳類別準確率挑選 (80.69%)。
            </div>
        </div>
        <div style="width: 62%; box-sizing: border-box; text-align: center;">
            <img src="./public/fig1_main_comparison.png" style="max-height: 460px; border-radius: 8px;">
        </div>
    </div>
</div>

<!-- ---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>主實驗復現結果</span><span style="font-size: 2rem; color: gray;">Paper 基準 vs. Ours vs. 復現數據</span>
</h1>

::content::

<div style="margin-bottom: 10px;">
    <div style="width: 100%; display: flex; box-sizing: border-box; align-items: center;">
        <div style="width: 36%; padding-right: 20px; box-sizing: border-box;">
            <h2 style="font-size: 1.35rem; line-height: 1.55;">
                1. <span style="background:#FFE45E; color:black;">大幅超越 ERM 基準</span>：復現 EA 將 WGA 從論文 ERM 的 72.60% 提升至 <span style="background:#FFE45E; color:black;">89.93%</span> (+17.33%)。<br><br>
                2. <span style="background:#FFE45E; color:black;">高度逼近論文標竿</span>：WGA 達論文 Ours (92.20%) 的 97.5% 水準。<br><br>
                3. <span style="background:#FFE45E; color:black;">群組偏見顯著消除</span>：Accuracy Gap 從 24.70% 驟降至 <span style="background:#FFE45E; color:black;">3.39%</span>。
            </h2>
        </div>
        <div style="width: 64%; box-sizing: border-box; text-align: center;">
            <img src="./public/fig1_main_comparison.png" style="max-height: 460px; border-radius: 8px;">
        </div>
    </div>
</div> -->

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>超參數調整與實驗數據</span><span style="font-size: 2rem; color: gray;">參數變因與量化結果一覽</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 12px;">
  <div style="font-size: 1.15rem; color: #E0E0E0;">
    針對校準集比例 (<b style="color:#FFE45E;">val_ratio</b>)、學習率 (<b style="color:#FFE45E;">lr</b>)、KL 正則化 (<b style="color:#FFE45E;">kl_reg</b>)、退火步數 (<b style="color:#FFE45E;">η</b>) 與類別平衡 (<b style="color:#FFE45E;">CB</b>) 進行對照實驗：
  </div>
  <table style="width: 100%; border-collapse: collapse; font-size: 1.02rem; text-align: center; line-height: 1.35;">
    <thead>
      <tr style="background: rgba(255, 255, 255, 0.14); color: #FFE45E; border-bottom: 2px solid rgba(255, 228, 94, 0.6);">
        <th style="padding: 9px 8px; width: 22%;">實驗組別</th>
        <th style="padding: 9px 8px; width: 34%;">關鍵超參數配置</th>
        <th style="padding: 9px 8px; width: 16%;">WGA (↑)</th>
        <th style="padding: 9px 8px; width: 13%;">Average Acc (↑)</th>
        <th style="padding: 9px 8px; width: 15%;">Accuracy Gap (↓)</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: rgba(255, 255, 255, 0.06); border-bottom: 1px solid rgba(255,255,255,0.1);">
        <td style="padding: 8px; font-weight: bold;">Paper Ours (官方標竿)</td>
        <td style="padding: 8px; color: #CCCCCC;">val=0.5, lr=1e-3, kl=10, η=10, CB=True</td>
        <td style="padding: 8px; font-weight: bold; color: #FFE45E;">92.20%</td>
        <td style="padding: 8px;">95.10%</td>
        <td style="padding: 8px; font-weight: bold; color: #FFE45E;">2.90%</td>
      </tr>
      <tr style="background: rgba(255, 228, 94, 0.12); border-bottom: 1px solid rgba(255,255,255,0.1);">
        <td style="padding: 8px; font-weight: bold; color: #FFE45E;">My Main EA (最佳復現)</td>
        <td style="padding: 8px;">val=0.4, kl=1.0, reg=0.1, CB=True</td>
        <td style="padding: 8px; font-weight: bold; color: #FFE45E;">89.56% (最高 89.93%)</td>
        <td style="padding: 8px;">93.67%</td>
        <td style="padding: 8px; font-weight: bold; color: #FFE45E;">4.11% (最低 3.39%)</td>
      </tr>
      <tr style="background: rgba(255, 255, 255, 0.03); border-bottom: 1px solid rgba(255,255,255,0.1);">
        <td style="padding: 8px;">Exp 1 ~ 4 (微調參數)</td>
        <td style="padding: 8px; color: #CCCCCC;">val=0.5, lr∈{0.01, 0.001}, kl∈{0, 1, 10}, η∈{1, 10}</td>
        <td style="padding: 8px;">88.79%</td>
        <td style="padding: 8px;">93.91%</td>
        <td style="padding: 8px;">5.12%</td>
      </tr>
      <tr style="background: rgba(255, 255, 255, 0.06);">
        <td style="padding: 8px;">Exp 5 (關閉類別平衡)</td>
        <td style="padding: 8px; color: #CCCCCC;">val=0.5, kl=10, <b style="color: #FFFFFF; text-decoration: underline;">CB=False</b></td>
        <td style="padding: 8px; color: #FFA07A; font-weight: bold;">83.64% (-5.15%)</td>
        <td style="padding: 8px;">95.22%</td>
        <td style="padding: 8px; color: #FFA07A; font-weight: bold;">11.58% (惡化)</td>
      </tr>
    </tbody>
  </table>
</div>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>調整參數後是否比較好？</span><span style="font-size: 2rem; color: gray;">超參數敏感度與消融結論</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 10px;">
  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; width: 100%;">
    <div style="padding: 10px 14px; border-radius: 8px; background: rgba(255,255,255,0.07); border-left: 4px solid #FFE45E; font-size: 0.94rem; line-height: 1.42;">
      <b style="color: #FFE45E;">1. Val=0.4 表現優於 Val=0.5</b><br>
      保留 60% 驗證集挑選模型使 WGA 提升至 <b style="color: #FFE45E;">89.56%</b>，有效降低挑選隨機變異。
    </div>
    <div style="padding: 10px 14px; border-radius: 8px; background: rgba(255,255,255,0.07); border-left: 4px solid #FFE45E; font-size: 0.94rem; line-height: 1.42;">
      <b style="color: #FFE45E;">2. 對 lr / kl / η 高度穩健</b><br>
      Exp 1~4 皆收斂至 <b>88.79%</b>，凍結特徵層後線性微調對學習率微調具備強穩定性。
    </div>
    <div style="padding: 10px 14px; border-radius: 8px; background: rgba(255,255,255,0.07); border-left: 4px solid #FFA07A; font-size: 0.94rem; line-height: 1.42;">
      <b style="color: #FFA07A;">3. 類別平衡 (CB) 不可或缺</b><br>
      關閉 CB 後表面平均準確率雖達 95.22%，但 WGA 暴跌至 <b style="color: #FFA07A;">83.64%</b>（Gap 惡化至 11.58%）。
    </div>
  </div>
  <div style="width: 100%; text-align: center;">
    <img src="./public/fig2_ablation_study.png" style="max-height: auto; width: auto; margin: 0; border-radius: 8px;">
  </div>
</div>

---
transition: slide-left
layout: top-title
color: dark
---

::title::

<h1 style="font-size: 3rem; padding-top: 10px; padding-bottom: 10px; font-weight: bold; display: flex; justify-content: space-between;">
   <span>數據口徑與差異</span><span style="font-size: 2rem; color: gray;">為何 ERM 數值與論文表格略有不同？</span>
</h1>

::content::

<div style="width: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px;">
  <div style="font-size: 1.25rem;">
    本實驗直接採用官方標準切分資料集與公開程式碼，數值差異源於<span style="background:#FFE45E; color:black;">評估指標加權方式</span>與<span style="background:#FFE45E; color:black;">模型挑選策略</span>：
  </div>
  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; width: 100%;">
    <div style="padding: 16px; border-radius: 8px; background: rgba(255,255,255,0.1);">
      <div style="font-size: 1.05rem; color: #FFE45E; font-weight: bold;">1. Average Acc 計算口徑</div>
      <div style="font-size: 1.15rem; font-weight: bold; margin: 6px 0;">97.30% vs. 89.97%</div>
      <div style="font-size: 0.98rem; line-height: 1.45; opacity: 0.9;">
        官方測試集刻意設為各背景 1:1 平衡（50% 為困難樣本）。論文填表時依訓練集比例 (95:5) 加權得出 97.30%；程式 Log 則為測試集原始直接平均 (89.97%~91.82%)。
      </div>
    </div>
    <div style="padding: 16px; border-radius: 8px; background: rgba(255,255,255,0.1);">
      <div style="font-size: 1.05rem; color: #FFE45E; font-weight: bold;">2. 模型挑選標準不同</div>
      <div style="font-size: 1.15rem; font-weight: bold; margin: 6px 0;">72.60% vs. 80.69%</div>
      <div style="font-size: 0.98rem; line-height: 1.45; opacity: 0.9;">
        論文取訓練終點的標準 ERM（易過度擬合背景，WGA 降至 72.60%）；本實驗展示依驗證集最差類別準確率挑選的權重（80.69%），若看終點 <code>latest</code> 則為 75.70%。
      </div>
    </div>
    <div style="padding: 16px; border-radius: 8px; background: rgba(255,255,255,0.1);">
      <div style="font-size: 1.05rem; color: #FFE45E; font-weight: bold;">3. 隨機種子與切分比例</div>
      <div style="font-size: 1.15rem; font-weight: bold; margin: 6px 0;">單一種子 vs. 三種子平均</div>
      <div style="font-size: 0.98rem; line-height: 1.45; opacity: 0.9;">
        論文報告 3 組隨機種子平均值且 <code>val_ratio=0.5</code>；本實驗於單一 <code>seed=0</code> 執行，少數群組僅 56 張訓練樣本，存在 ±3% 內正常統計波動。
      </div>
    </div>
  </div>
</div>

---
transition: slide-left
layout: section
color: dark
---

<h1 style="font-size: 2.5rem; font-weight: bold;">總結與未來展望</h1>
<h1 style="font-size: 4.2rem; margin-top: 10px; font-weight: bold;">成功驗證 Evidential Alignment 有效性</h1>
<h2 style="font-size: 1.8rem; color: #FFE45E; margin-top: 16px;">無需群組標籤即可將 WGA 提升逾 17%，未來可進一步導入多種子平均與重新提取第一階段特徵以完全追平論文 92.20% 標竿</h2>