"""
파일명: test_class_home.py
작성자: 박예진
작성일: 26/2/4
대분류: 클래스 홈 페이지
목적: 사용자 이름 & 학습 진행률 받아오는 API 테스트 진행
"""


import pytest
from apis.class_home_api import ClassHomeAPI

STUDENT_ID = 8867150


@pytest.fixture
def student_api(api_client):
    return ClassHomeAPI(api_client)



# ======= 사용자 이름 & 학습 진행률 받아오는 정상 케이스 =========


def test_get_name_and_learning_progress(student_api):

    classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"

    response = student_api.get_name_and_learning_progress(
        student_id = STUDENT_ID,
        classroom_id = classroom_id
    )

    assert response.status_code == 200

    data = response.json()

    # 필수필드 확인
    assert "account" in data, "응답 데이터에 'account'없음"
    assert "learning_progress" in data, "응답 데이터에 'learning_progress'없음"
    assert "fullname" in data["account"], "응답 데이터에 'fullname'없음"
    
    # 타입 검증
    assert isinstance(data["account"], dict), "'account'가 'dict' 형태가 아님"
    assert isinstance(data["account"]["fullname"], str), "'fullname'가 'str' 형태가 아님"
    assert isinstance(data["learning_progress"], (str, int, float)), "'learning_progress' 데이터타입이 잘못됨"

    # 값 검증
    assert data["account"]["fullname"].strip() != "", "fullname이 빈값임"
    progress = float(data["learning_progress"])
    assert 0 <= progress <= 100, "'learning_progress' 올바르지 않은 범위"


# ======= 클래스 홈에서 전체 일정을 불러오기 =========

def test_get_all_schedules(student_api):
    # {{classroom_url}}/schedule?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&dt_start_ge=2026-01-17T15%3A00%3A00.000Z&dt_start_le=2026-03-14T14%3A59%3A59.999Z&count=40

    classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    # 필수 파라미터
    response = student_api.get_all_schedules(
        classroom_id = classroom_id,
        dt_start_ge = "2026-01-17T15:00:00.000Z",
        dt_start_le = "2026-03-14T14:59:59.999Z",
        count = 40
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0, "일정 데이터가 없음"

    # 응답데이터가 리스트 안에 딕셔너리가 있기 때문에, 임의로 0번째 데이터를 꺼내서 검증 
    # 리스트의 첫 번째 딕셔너리 값 
    first_schedule = data[0]

    # 필수필드 확인
    assert "dt_start" in first_schedule, "첫 번째 일정에 시작 날짜가 없음"
    assert "dt_end" in first_schedule, "첫 번째 일정에 종료날짜가 없음"
    assert "summary" in first_schedule, "첫 번째 일정에 과목이름이 없음"

    # 타입 검증
    assert isinstance(first_schedule["dt_start"], str), "시작날짜가 'str' 형태가 아님"
    assert isinstance(first_schedule["dt_end"], str), "종료날짜가 'str' 형태가 아님"
    assert isinstance(first_schedule["summary"], str), "과목이름이 'str' 형태가 아님"











