from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json

app = FastAPI()

# 과제 데이터 구조 정의
class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

JSON_FILE = "courses.json"

# (1) GET /courses: 전체 수강기록 반환
@app.get("/courses")
def get_courses():
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

# (2) POST /courses: 수강기록 추가
@app.post("/courses")
def add_course(course: Course):
    try:
        # 1. 기존 데이터 읽기
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # 2. 새 데이터 추가
        data.append(course.dict())
        
        # 3. 파일에 다시 저장
        with open(JSON_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        return {"message": "추가 성공", "course": course}
    except Exception as e:
        # 에러가 나도 서버가 죽지 않게 처리
        raise HTTPException(status_code=500, detail=str(e))
