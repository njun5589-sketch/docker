# 1. 파이썬 3.10 버전을 베이스로 사용합니다[cite: 451, 467].
FROM python:3.10

# 2. 컨테이너 내부의 작업 폴더를 /app/ 으로 지정합니다[cite: 455, 468].
WORKDIR /app/

# 3. requirements.txt 파일을 먼저 복사하고 라이브러리를 설치합니다[cite: 452, 453, 470].
COPY requirements.txt .
RUN pip install -r requirements.txt

# 4. 나머지 내 폴더의 모든 파일(main.py, courses.json 등)을 컨테이너로 복사합니다[cite: 452, 469].
COPY . .

# 5. 컨테이너 내부에서 80번 포트를 열어둡니다[cite: 455, 471].
EXPOSE 80

# 6. 컨테이너가 켜질 때 최종적으로 실행할 명령어입니다[cite: 454].
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
