"""
파일명: test_schedule.py
작성자: 김성호
작성일: 260204
대분류: 수업일정
목적: 수업일정 페이지에서 일정관련 정보 get/특정 날짜의 수업일정 요소 가져오기/수업일정 페이지에서 실시간 강의실 1,2,3팀 참여하기
"""

import pytest
# from utils.api_client import ApiClient
from apis.schedule_api import SchedulesApi
from utils.config import CLASSROOM_ID


# LECTURE_ROOM_ID = 135107

@pytest.fixture
def schedule_api(api_client):
    return SchedulesApi(api_client)

#수업일정 페이지 모든 일정 요소 불러오기
def test_get_schedules(schedule_api):
    # 1.api 호출
    response = schedule_api.schedule_get_imformation(CLASSROOM_ID)
    # 2. 응답 코드 확인
    print("\n응답 코드 :",response.status_code)
    print("\n 응답결과:",response.json())
    assert response.status_code == 200
   
    # 3. 응답 데이터 구조 검증
    data = response.json()
    assert isinstance(data, list) # 응답이 리스트 형태인지

    # 4. 특정 데이터가 포함되어 있는지 (예: QR 체크인)
    if len(data) > 0:
        assert "summary" in data[0]
        print(f"첫 번째 일정: {data[0]['summary']}")

#수업일정 페이지 금일 수업일정 요소 가져오기 
def test_print_today_schedules(schedule_api):
    response = schedule_api.schedule_get_imformation(CLASSROOM_ID)
    all_schedules = response.json()
    
    # 1. 2026-02-05로 시작하는 일정만 필터링
    today_schedules = [
        item for item in all_schedules 
        if item["dt_start"].startswith("2026-02-05")
    ]
    
    # 2. 결과 출력
    print(f"\n📢 2026년 2월 5일 일정 총 {len(today_schedules)}건 발견!")
    for idx, schedule in enumerate(today_schedules, 1):
        print(f"{idx}. [{schedule['summary']}]")
        print(f"   - 시작: {schedule['dt_start']}")
        print(f"   - 종료: {schedule['dt_end']}")
        print(f"   - 설명: {schedule.get('description', '내용 없음')}")
        print("-" * 30)
        

#1팀,2팀,3팀 강의실 lecturoom_id
@pytest.mark.parametrize("room_id", [135107, 135109, 135111])
#수업일정 페이지에서 강의실 참가
def test_schedule_lecturoom_enter(schedule_api,room_id):
    response = schedule_api.schedule_into_lecureroom(room_id)
    assert response.status_code == 200
    # print("\n응답 코드 :",response["_result"])

    data = response.json()
    print("\n응답 코드 :",data["_result"])
    assert data["_result"]["status"] == "ok"
    assert data["lectureroom"]["id"] == room_id
    print("lecture_room_id:",data["lectureroom"]["id"])
    # 확인용 출력
    print(f"강의실 정보: {data["lectureroom"]["title"]}")
    print(f"실시간 참여중인 교육자: {data["lectureroom"]["educator_user_count"]}")
    print(f"실시간 참여중인 수강자: {data["lectureroom"]["student_user_count"]}")

