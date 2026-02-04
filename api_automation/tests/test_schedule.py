import pytest
from utils.api_client import ApiClient
from apis.schedule_api import SchedulesApi

CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
LECTURE_ROOM_ID = 135107

@pytest.fixture
def schedule_api(api_client):
    return SchedulesApi(api_client)
#수업일정 페이지 모든 일정 요소 불러오기
def test_get_schedules(schedule_api):
    # 1.api 호출
    response = schedule_api.schedule_get_imformation(CLASSROOM_ID)
    # 2. 응답 코드 확인
    assert response.status_code == 200
    print("\n응답 코드 :",response.status_code)
    # 3. 응답 데이터 구조 검증
    data = response.json()
    assert isinstance(data, list) # 응답이 리스트 형태인지
    
    # 4. 특정 데이터가 포함되어 있는지 (예: QR 체크인)
    if len(data) > 0:
        assert "summary" in data[0]
        print(f"\n첫 번째 일정: {data[0]['summary']}")

#수업일정 페이지에서 1팀 강의실 참가
def test_schedule_lecturoom_enter(schedule_api):
    response = schedule_api.schedule_into_lecureroom(LECTURE_ROOM_ID)
    assert response.status_code == 200
    print("\n응답 코드 :",response.status_code)

    data = response.json()
    assert data["_result"]["status"] == "ok"
    assert data["lectureroom"]["id"] == LECTURE_ROOM_ID
    # 확인용 출력
    print(f"\n강의실 정보: {data["lectureroom"]["title"]}")
    print(f"실시간 참여중인 교육자: {data["lectureroom"]["educator_user_count"]}")
    print(f"실시간 참여중인 수강자: {data["lectureroom"]["student_user_count"]}")

