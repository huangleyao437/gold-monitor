import requests
import time
from datetime import datetime

def get_gold_price():
    """获取现货黄金 XAUUSD 价格"""
    url = "https://gold-api.com/api/v1/prices/XAUUSD"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"请求失败: {e}")
        return None

def main():
    """每 10 秒查询一次"""
    while True:
        data = get_gold_price()
        
        if data:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] XAUUSD: ${data['price']}")
        
        time.sleep(10)  # 等待 10 秒

if __name__ == "__main__":
    main()