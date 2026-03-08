FROM python:3.9-slim

WORKDIR /app

# 1. 재료 명세서 복사 (현 위치인 engine/ 폴더 안의 파일)
COPY requirements.txt .

# 2. 라이브러리 설치
RUN pip install --no-cache-dir -r requirements.txt

# 3. 소스 코드 복사 (engine/ 폴더 안의 app.py 등)
COPY . .

# 4. 실행 파일 명시 (엔진은 app.py)
CMD ["python", "app.py"]
