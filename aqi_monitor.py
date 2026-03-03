#!/usr/bin/env python3
"""
環境部 AQI 即時監測地圖
串接環境部 API 獲取全台即時 AQI 數據，並使用 Folium 在地圖上視覺化
"""

import os
import requests
import folium
from dotenv import load_dotenv
import pandas as pd
from typing import Dict, List, Optional
import math
import csv
from datetime import datetime

# 載入環境變數
load_dotenv()

class AQIMonitor:
    def __init__(self):
        self.api_key = os.getenv('EPA_API_KEY')
        self.base_url = "https://data.epa.gov.tw/api/v2"
        self.dataset_id = "aqx_p_432"
        self.taipei_station = (25.0478, 121.5170)  # 台北車站坐標
        
    def calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """計算兩點間的距離（公里）使用 Haversine 公式"""
        R = 6371  # 地球半徑（公里）
        
        lat1_rad = math.radians(lat1)
        lon1_rad = math.radians(lon1)
        lat2_rad = math.radians(lat2)
        lon2_rad = math.radians(lon2)
        
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad
        
        a = math.sin(dlat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
        
    def get_aqi_data(self) -> Optional[List[Dict]]:
        """獲取環境部 AQI 即時數據"""
        if not self.api_key:
            print("錯誤：請在 .env 檔案中設定 EPA_API_KEY")
            return None
            
        params = {
            'api_key': self.api_key,
            'format': 'json'
        }
        
        try:
            response = requests.get(f"{self.base_url}/{self.dataset_id}", params=params)
            response.raise_for_status()
            data = response.json()
            
            if 'records' in data:
                return data['records']
            else:
                print("錯誤：API 回應格式不正確")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"API 請求錯誤：{e}")
            print("使用模擬數據進行測試...")
            return self.get_mock_data()
        except Exception as e:
            print(f"處理數據時發生錯誤：{e}")
            return self.get_mock_data()
    
    def get_mock_data(self) -> List[Dict]:
        """獲取模擬 AQI 數據用於測試"""
        return [
            {
                'Site': '台北',
                'County': '臺北市',
                'AQI': '45',
                'Latitude': '25.0478',
                'Longitude': '121.5170'
            },
            {
                'Site': '新店',
                'County': '新北市',
                'AQI': '68',
                'Latitude': '24.9795',
                'Longitude': '121.5370'
            },
            {
                'Site': '板橋',
                'County': '新北市',
                'AQI': '72',
                'Latitude': '25.0128',
                'Longitude': '121.4629'
            },
            {
                'Site': '桃園',
                'County': '桃園市',
                'AQI': '85',
                'Latitude': '24.9936',
                'Longitude': '121.3010'
            },
            {
                'Site': '新竹',
                'County': '新竹市',
                'AQI': '38',
                'Latitude': '24.8138',
                'Longitude': '120.9675'
            },
            {
                'Site': '台中',
                'County': '臺中市',
                'AQI': '92',
                'Latitude': '24.1477',
                'Longitude': '120.6736'
            },
            {
                'Site': '嘉義',
                'County': '嘉義市',
                'AQI': '56',
                'Latitude': '23.4801',
                'Longitude': '120.4491'
            },
            {
                'Site': '台南',
                'County': '臺南市',
                'AQI': '78',
                'Latitude': '22.9999',
                'Longitude': '120.2269'
            },
            {
                'Site': '高雄',
                'County': '高雄市',
                'AQI': '105',
                'Latitude': '22.6273',
                'Longitude': '120.3014'
            },
            {
                'Site': '宜蘭',
                'County': '宜蘭縣',
                'AQI': '42',
                'Latitude': '24.6917',
                'Longitude': '121.7998'
            },
            {
                'Site': '花蓮',
                'County': '花蓮縣',
                'AQI': '35',
                'Latitude': '23.8227',
                'Longitude': '121.5403'
            },
            {
                'Site': '台東',
                'County': '臺東縣',
                'AQI': '28',
                'Latitude': '22.7560',
                'Longitude': '121.1609'
            }
        ]
    
    def get_aqi_color(self, aqi_value: int) -> str:
        """根據 AQI 數值返回對應顏色"""
        if aqi_value <= 50:
            return 'green'
        elif aqi_value <= 100:
            return 'orange'
        else:
            return 'red'
    
    def get_aqi_level(self, aqi_value: int) -> str:
        """根據 AQI 數值返回空氣品質等級"""
        if aqi_value <= 50:
            return '良好'
        elif aqi_value <= 100:
            return '普通'
        elif aqi_value <= 150:
            return '對敏感族群不健康'
        elif aqi_value <= 200:
            return '對所有族群不健康'
        elif aqi_value <= 300:
            return '非常不健康'
        else:
            return '危害'
    
    def create_map(self, aqi_data: List[Dict]) -> folium.Map:
        """建立 AQI 監測地圖"""
        # 以台灣中心為初始地圖位置
        taiwan_map = folium.Map(
            location=[23.8, 121.0],
            zoom_start=7,
            tiles='OpenStreetMap'
        )
        
        # 添加標題
        title_html = '''
        <h3 align="center" style="font-size:16px"><b>台灣即時 AQI 監測地圖</b></h3>
        '''
        taiwan_map.get_root().html.add_child(folium.Element(title_html))
        
        # 處理每個測站數據
        for station in aqi_data:
            try:
                # 提取必要資訊
                station_name = station.get('Site', '未知測站')
                county = station.get('County', '未知地區')
                aqi_str = station.get('AQI', '')
                latitude = float(station.get('Latitude', 0))
                longitude = float(station.get('Longitude', 0))
                
                # 處理 AQI 數值
                if aqi_str == '' or aqi_str is None:
                    continue
                    
                aqi_value = int(aqi_str)
                color = self.get_aqi_color(aqi_value)
                level = self.get_aqi_level(aqi_value)
                
                # 建立彈出視窗內容
                popup_content = f"""
                <div style="font-family: Arial, sans-serif;">
                    <h4 style="margin: 5px 0; color: {color};">{station_name}</h4>
                    <p style="margin: 3px 0;"><b>所在地：</b>{county}</p>
                    <p style="margin: 3px 0;"><b>AQI 數值：</b>{aqi_value}</p>
                    <p style="margin: 3px 0;"><b>空氣品質：</b>{level}</p>
                </div>
                """
                
                # 添加圓形標記
                folium.CircleMarker(
                    location=[latitude, longitude],
                    radius=8,
                    popup=folium.Popup(popup_content, max_width=250),
                    color='black',
                    weight=1,
                    fillColor=color,
                    fillOpacity=0.7
                ).add_to(taiwan_map)
                
            except (ValueError, KeyError) as e:
                print(f"處理測站 {station.get('Site', '未知')} 數據時發生錯誤：{e}")
                continue
        
        # 添加圖例
        legend_html = '''
        <div style="position: fixed; 
                    bottom: 50px; left: 50px; width: 150px; height: 90px; 
                    background-color: white; border:2px solid grey; z-index:9999; 
                    font-size:14px; padding: 10px">
        <p style="margin: 5px 0;"><b>AQI 等級圖例</b></p>
        <p style="margin: 3px 0;"><i class="fa fa-circle" style="color:green"></i> 0-50 良好</p>
        <p style="margin: 3px 0;"><i class="fa fa-circle" style="color:orange"></i> 51-100 普通</p>
        <p style="margin: 3px 0;"><i class="fa fa-circle" style="color:red"></i> 101+ 不健康</p>
        </div>
        '''
        taiwan_map.get_root().html.add_child(folium.Element(legend_html))
        
        return taiwan_map
    
    def export_to_csv(self, aqi_data: List[Dict]) -> str:
        """將 AQI 數據匯出為 CSV 檔案"""
        csv_data = []
        
        for station in aqi_data:
            try:
                # 提取必要資訊
                station_name = station.get('Site', '未知測站')
                county = station.get('County', '未知地區')
                aqi_str = station.get('AQI', '')
                latitude = float(station.get('Latitude', 0))
                longitude = float(station.get('Longitude', 0))
                
                # 處理 AQI 數值
                if aqi_str == '' or aqi_str is None:
                    continue
                    
                aqi_value = int(aqi_str)
                
                # 計算到台北車站的距離
                distance = self.calculate_distance(
                    latitude, longitude,
                    self.taipei_station[0], self.taipei_station[1]
                )
                
                # 空氣品質等級
                level = self.get_aqi_level(aqi_value)
                
                csv_data.append({
                    '測站名稱': station_name,
                    '縣市': county,
                    'AQI數值': aqi_value,
                    '空氣品質等級': level,
                    '緯度': latitude,
                    '經度': longitude,
                    '距離台北車站(公里)': round(distance, 2)
                })
                
            except (ValueError, KeyError) as e:
                print(f"處理測站 {station.get('Site', '未知')} CSV 數據時發生錯誤：{e}")
                continue
        
        # 生成檔案名稱（包含時間戳）
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = f"outputs/aqi_data_{timestamp}.csv"
        
        # 寫入 CSV 檔案
        with open(csv_file, 'w', newline='', encoding='utf-8-sig') as file:
            if csv_data:
                writer = csv.DictWriter(file, fieldnames=csv_data[0].keys())
                writer.writeheader()
                writer.writerows(csv_data)
        
        print(f"CSV 數據已儲存至：{csv_file}")
        return csv_file
    
    def run(self):
        """執行 AQI 監測程式"""
        print("正在獲取環境部 AQI 數據...")
        aqi_data = self.get_aqi_data()
        
        if not aqi_data:
            print("無法獲取 AQI 數據，程式終止")
            return
        
        print(f"成功獲取 {len(aqi_data)} 個測站數據")
        
        # 建立地圖
        print("正在建立地圖...")
        aqi_map = self.create_map(aqi_data)
        
        # 儲存地圖
        output_file = "outputs/aqi_map.html"
        aqi_map.save(output_file)
        print(f"地圖已儲存至：{output_file}")
        
        # 匯出 CSV 數據
        print("正在匯出 CSV 數據...")
        csv_file = self.export_to_csv(aqi_data)
        
        # 顯示統計資訊
        valid_stations = [s for s in aqi_data if s.get('AQI') and s.get('AQI') != '']
        print(f"有效測站數量：{len(valid_stations)}")
        
        if valid_stations:
            aqi_values = [int(s['AQI']) for s in valid_stations]
            avg_aqi = sum(aqi_values) / len(aqi_values)
            max_aqi = max(aqi_values)
            min_aqi = min(aqi_values)
            
            print(f"平均 AQI：{avg_aqi:.1f}")
            print(f"最高 AQI：{max_aqi}")
            print(f"最低 AQI：{min_aqi}")
            
            # 距離統計
            distances = []
            for station in valid_stations:
                try:
                    lat = float(station.get('Latitude', 0))
                    lon = float(station.get('Longitude', 0))
                    if lat != 0 and lon != 0:
                        distance = self.calculate_distance(
                            lat, lon,
                            self.taipei_station[0], self.taipei_station[1]
                        )
                        distances.append(distance)
                except (ValueError, TypeError):
                    continue
            
            if distances:
                print(f"距離台北車站平均距離：{sum(distances)/len(distances):.1f} 公里")
                print(f"距離台北車站最近：{min(distances):.1f} 公里")
                print(f"距離台北車站最遠：{max(distances):.1f} 公里")

if __name__ == "__main__":
    monitor = AQIMonitor()
    monitor.run()
