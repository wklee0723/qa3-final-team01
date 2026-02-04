import sys
import os
# 현재 파일의 부모의 부모 폴더(sungho)를 경로에 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from api_auto.course_api import get_schedule,get_lecture_room_info

# 실제 테스트에서 사용할 데이터
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJfaWQiOjg4NjgxNzAsIm5vbmNlIjoiakJYaENnWXNDZkk5Q1FteCIsImlhdCI6MTc2NTI3NjAyNiwiaXNzIjoiZWxpY2UtYWNjb3VudC1hcGkifQ.yFmLvQmRUDxGeGbVdTa24eIzJoxwJRkPxYQWt8-2EU8" # Postman Authorization에 있던 긴 토큰값
CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
LECTURE_ROOM_ID = 135107

def test_get_schedule_success():
    # 1. API 호출
    response = get_schedule(TOKEN, CLASSROOM_ID)
    print(f"\n 수업일정 정보: {response.text}") #수업일정에 관한 모든 정보를 아려줌
    
    # 2. 응답 상태 코드 검증 (200 OK인지)
    assert response.status_code == 200
    
    # 3. 응답 데이터 구조 검증
    data = response.json()
    assert isinstance(data, list) # 응답이 리스트 형태인지
    
    # 4. 특정 데이터가 포함되어 있는지 (예: QR 체크인)
    if len(data) > 0:
        assert "summary" in data[0]
        print(f"\n첫 번째 일정: {data[0]['summary']}")

def test_get_lecture_room_success():
    # 1. API 호출
    response = get_lecture_room_info(TOKEN, LECTURE_ROOM_ID)
    
    # 2. 상태 코드 검증
    assert response.status_code == 200
    print("\n응답코드:", response.status_code)
    
    # 3. 응답 데이터 검증
    data = response.json()
    assert data["_result"]["status"] == "ok"
    assert data["lectureroom"]["id"] == 135107
    
    # 확인용 출력
    print(f"\n강의실 정보:{data["lectureroom"]["title"]}")
    print(f"참여중인 교육자:{data["lectureroom"]["educator_user_count"]}")
    print(f"참여중인 수강자:{data["lectureroom"]["student_user_count"]}")
    