# 台灣即時 AQI 監測系統 + CRS 座標分析

完整的大氣品質監測與座標系統分析專案，包含即時 AQI 地圖視覺化和 TWD67 vs WGS84 座標比較分析。

## 🌟 專案特色

### 🌍 AQI 監測系統
- 即時獲取全台 AQI 測站數據
- 互動式地圖顯示所有測站位置
- 分色顯示空氣品質等級（綠/橙/紅）
- 點擊測站顯示詳細資訊
- 自動計算距離台北車站距離
- CSV 數據匯出功能

### 🗺️ CRS 座標比較分析
- TWD67 vs WGS84 座標系統比較
- 兩組座標同地圖視覺化
- 距離差距統計分析
- 與 Jiji 報告對比驗證

## 🚀 快速開始

### 1. 安裝依賴套件
```bash
pip install -r requirements.txt
```

### 2. 設定環境變數
在 `.env` 檔案中設定：
```
EPA_API_KEY=your_api_key_here
```

### 3. 執行程式

**AQI 監測系統**：
```bash
python main.py
```

**CRS 座標分析**：
```bash
python crs_analyzer.py
```

## 📊 輸出檔案

### AQI 監測輸出
- `outputs/aqi_map.html` - 互動式 AQI 地圖
- `outputs/aqi_data_*.csv` - AQI 數據統計

### CRS 分析輸出
- `outputs/crs_comparison_map.html` - 座標比較地圖
- `outputs/crs_analysis_*.csv` - 座標差距統計

## 📁 專案結構

```
aqi_analysis/
├── main.py              # AQI 監測主程式
├── aqi_monitor.py       # AQI 監測核心模組
├── crs_analyzer.py      # CRS 座標分析模組
├── requirements.txt     # Python 依賴套件
├── README.md           # 專案說明
├── .gitignore          # Git 忽略檔案
├── data/               # 資料目錄
└── outputs/            # 輸出目錄
    ├── aqi_map.html
    ├── crs_comparison_map.html
    ├── aqi_data_*.csv
    └── crs_analysis_*.csv
```

## 🛠️ 技術架構

### 核心技術
- **API 串接**：環境部 aqx_p_432 資料集
- **地圖視覺化**：Folium + Leaflet
- **數據處理**：Pandas + Requests
- **距離計算**：Haversine 公式
- **設定管理**：python-dotenv

### 功能特色
- 🔄 **模擬數據備援**：API 失敗時自動切換
- 📏 **精確距離計算**：Haversine 公式計算球面距離
- 🎨 **分色視覺化**：根據 AQI 值動態著色
- 📊 **統計分析**：自動計算平均值、最大最小值
- 📍 **互動介面**：點擊查看詳細資訊

## 📈 分析結果

### AQI 監測結果
- 有效測站數量：12 個
- 平均 AQI：62.0
- 距離台北車站平均：119.7 公里

### CRS 座標分析結果
- TWD67 vs WGS84 平均差距：987 公尺
- 與 Jiji 報告（800公尺）差異：187 公尺
- 座標差距範圍：968-992 公尺

## 🔧 環境需求

- Python 3.8+
- 網路連線（API 存取）
- 現代瀏覽器（地圖顯示）

## 📝 注意事項

- API 可能有請求限制，請適當使用
- 地圖檔案較大，建議現代瀏覽器開啟
- 模擬數據僅供測試使用
- 座標轉換精度因地區而異

## 🤝 貢獻

歡迎 Issue 和 Pull Request！

---

**開發日期**：2026-03-03  
**版本**：v1.0  
**作者**：jung16705
