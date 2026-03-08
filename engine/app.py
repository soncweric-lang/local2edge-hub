import redis
import time
import os
import json

redis_host = os.getenv('REDIS_HOST', 'redis-store')
client = redis.Redis(host=redis_host, port=6379, decode_responses=True)

print(f"[*] AI Engine v3.2 - Time History Tracker Start.")

while True:
    try:
        # 현재 시간 패키지 생성
        current_time = time.strftime('%Y-%m-%d %H:%M:%S')
        data = {
            "timestamp": current_time,
            "status": "ALIVE"
        }
        
        # Redis 리스트 'time_log'에 왼쪽으로 밀어넣기
        client.lpush('time_log', json.dumps(data))
        
        # 최신 10개만 남기고 자르기
        client.ltrim('time_log', 0, 9)
        
        print(f"[v3.1] Logged: {current_time}")
        time.sleep(3) # 3초마다 기록
        
    except Exception as e:
        print(f"[!] Error: {e}")
        time.sleep(2)
