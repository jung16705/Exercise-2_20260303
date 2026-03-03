#!/usr/bin/env python3
"""
台灣即時 AQI 監測系統 - 主程式入口
執行環境部 API 數據獲取、地圖視覺化與距離分析
"""

from aqi_monitor import AQIMonitor

def main():
    """主程式入口"""
    print("=" * 50)
    print("台灣即時 AQI 監測系統")
    print("=" * 50)
    
    monitor = AQIMonitor()
    monitor.run()
    
    print("\n" + "=" * 50)
    print("程式執行完成！")
    print("輸出檔案：")
    print("- 地圖：outputs/aqi_map.html")
    print("- 數據：outputs/aqi_data_*.csv")
    print("=" * 50)

if __name__ == "__main__":
    main()
