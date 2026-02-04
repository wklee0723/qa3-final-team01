"""
파일명: test_class_home.py
작성자: 박예진
작성일: 26/2/4
대분류: 클래스 홈 페이지
목적: 사용자 이름 & 학습 진행률 받아오는 API 테스트 진행


테스트 범위:
- 정상케이스 (서버응답, 필수필드 확인, 타입검증, learning_progress & fullname 값 검증)
- 예외케이스 ()
"""


import pytest
from apis.class_home_api import ClassHomeAPI

STUDENT_ID = 8867150
CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"

@pytest.fixture
def student_api(api_client):
    return ClassHomeAPI(api_client)

# ======= 사용자 이름 & 학습 진행률 받아오는 정상 케이스 =========
def test_get_name_and_learning_progress(student_api):
    response = student_api.get_name_and_learning_progress(
        student_id = STUDENT_ID,
        classroom_id = CLASSROOM_ID
    )

    assert response.status_code == 200

    data = response.json()

    # 필수필드 확인
    assert "account" in data
    assert "learning_progress" in data
    assert "fullname" in data["account"]
    
    # 타입 검증
    assert isinstance(data["account"], dict)
    assert isinstance(data["account"]["fullname"], str)
    assert isinstance(data["learning_progress"], (str, int, float))

    # 값 검증
    assert data["account"]["fullname"].strip() != ""
    progress = float(data["learning_progress"])
    assert 0 <= progress <= 100

# ======= 사용자 이름 & 학습 진행률 받아오는 예외 케이스 (토큰이 없을 때)=========

def test_get_name_and_learning_progress_without_token(student_api):
    # 토큰 제거
    student_api.client.session.headers.pop("Authorization", None)

    response = student_api.get_name_and_learning_progress(
        student_id=STUDENT_ID,
        classroom_id=CLASSROOM_ID
    )

    assert response.status_code in [401, 403]


  




