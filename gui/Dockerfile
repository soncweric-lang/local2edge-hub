FROM python:3.9-slim

WORKDIR /app

# 1. 재료 명세서 복사 (현 위치인 gui/ 폴더 안의 파일)
COPY requirements.txt .

# 2. 라이브러리 설치
RUN pip install --no-cache-dir -r requirements.txt

# 3. 소스 코드 복사 (gui/ 폴더 안의 dashboard.py 등)
COPY . .

# 4. 실행 파일 명시 (GUI는 dashboard.py)
CMD ["python", "dashboard.py"]  # <--- 이 부분이 엔진과 달라야 함!
