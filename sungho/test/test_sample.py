import sys
import os
# 현재 파일의 부모의 부모 폴더(sungho)를 경로에 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from api_auto.course_api import get_schedule

# 실제 테스트에서 사용할 데이터
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJfaWQiOjg4NjgxNzAsIm5vbmNlIjoiakJYaENnWXNDZkk5Q1FteCIsImlhdCI6MTc2NTI3NjAyNiwiaXNzIjoiZWxpY2UtYWNjb3VudC1hcGkifQ.yFmLvQmRUDxGeGbVdTa24eIzJoxwJRkPxYQWt8-2EU8" # Postman Authorization에 있던 긴 토큰값
CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"

def test_get_schedule_success():
    # 1. API 호출
    response = get_schedule(TOKEN, CLASSROOM_ID)
    print(f"\n에러 메시지: {response.text}") # 서버가 보내는 진짜 이유 출력
    
    # 2. 응답 상태 코드 검증 (200 OK인지)
    assert response.status_code == 200
    
    # 3. 응답 데이터 구조 검증
    data = response.json()
    assert isinstance(data, list) # 응답이 리스트 형태인지
    
    # 4. 특정 데이터가 포함되어 있는지 (예: QR 체크인)
    if len(data) > 0:
        assert "summary" in data[0]
        print(f"\n첫 번째 일정: {data[0]['summary']}")