import pytest
from apis.schedule_api import SchedulesApi
from utils.config import CLASSROOM_ID

@pytest.fixture
def schedule_api(api_client):
    return SchedulesApi(api_client)

# 1. 수업일정 페이지 모든 일정 요소 불러오기
def test_get_schedules(schedule_api):
    print("\n\n=== [정상] 모든 수업 일정 정보 조회 테스트 시작 ===")
    response = schedule_api.schedule_get_imformation(CLASSROOM_ID)
    
    print(f"▶ 응답 코드: {response.status_code}")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)

    if len(data) > 0:
        assert "summary" in data[0]
        print(f"✅ 첫 번째 일정 요약: {data[0]['summary']}")

# 2. 수업일정 페이지 금일 수업일정 요소 가져오기 아옹아
def test_print_today_schedules(schedule_api):
    print("\n\n=== [정상] 특정 날짜 일정 필터링 테스트 시작 ===")
    response = schedule_api.schedule_get_imformation(CLASSROOM_ID)
    all_schedules = response.json()
    
    today_schedules = [
        item for item in all_schedules 
        if item["dt_start"].startswith("2026-02-09")
    ]
    
    print(f"📢 필터링 결과: 총 {len(today_schedules)}건 발견")
    for idx, schedule in enumerate(today_schedules, 1):
        print(f"{idx}. [{schedule['summary']}] ({schedule['dt_start']} ~ {schedule['dt_end']})")

# 3. 강의실 참가 테스트 (1팀, 2팀, 3팀)
@pytest.mark.parametrize("room_id", [135107, 135109, 135111])
def test_schedule_lecturoom_enter(schedule_api, room_id):
    print(f"\n\n=== [정상] 강의실 입장 테스트 (ID: {room_id}) 시작 ===")
    response = schedule_api.schedule_into_lecureroom(room_id)
    assert response.status_code == 200

    data = response.json()
    print(f"▶ 서버 응답 상태: {data['_result']['status']}")
    assert data["_result"]["status"] == "ok"
    assert data["lectureroom"]["id"] == room_id
    print(f"✅ 입장 완료: {data['lectureroom']['title']} (참여 인원: {data['lectureroom']['student_user_count']}명)")

# 4. 강의실 중복 입장 테스트
def test_schedule_lecturoom_duplicate_enter(schedule_api):
    print("\n\n=== [예외] 강의실 중복 입장 시 상태 코드 확인 테스트 시작 ===")
    room_id = 135107 
    
    resp1 = schedule_api.schedule_into_lecureroom(room_id)
    resp2 = schedule_api.schedule_into_lecureroom(room_id)
    
    print(f"▶ 1차 시도: {resp1.status_code} | 2차 시도: {resp2.status_code}")
    
    if resp2.status_code == 200:
        print("⚠️ 결과: 서버가 중복 입장을 허용하고 있음 (기획 확인 필요)")
    else:
        assert resp2.status_code == 409
        print("✅ 결과: 409 Conflict 발생 (중복 방어 확인)")

# 5. 유효하지 않은 강의실 ID 조회 테스트(classroom_id)
def test_get_schedules_invalid_id(schedule_api):
    print("\n\n=== [예외] 유효하지 않은 형식의 강의실 ID 조회 테스트 시작 ===")
    invalid_id = "ksh_invalid_test_999" 
    
    print(f"▶ 입력 ID: {invalid_id}")
    response = schedule_api.schedule_get_imformation(invalid_id)
    
    print(f"▶ 응답 코드: {response.status_code}")
    assert response.status_code != 200
    
    try:
        print(f"✅ 서버 에러 메시지: {response.json()['detail'][0]['msg']}")
    except:
        print("▶ 응답 상세: JSON 파싱 불가")

# 6. 필수 파라미터 누락 테스트
def test_get_schedules_typo_param(schedule_api):
    print("\n\n=== [예외] 필수 파라미터 누락 테스트 시작 ===")
    bad_params = {
        "classroom_id": CLASSROOM_ID, 
        }
    response = schedule_api.schedule_get_custom_params(bad_params)
    
    print(f"▶ 응답 코드: {response.status_code}")
    # 422 응답이 오는지 확인
    assert response.status_code == 422 
    # JSON에서 detail 리스트를 가져와서 분석함
    data = response.json()
    if "detail" in data:
        print("❌ 서버가 지적한 누락 파라미터:")
        for error in data["detail"]:
            # loc 리스트의 마지막 요소가 파라미터의 이름
            target_param = error['loc'][-1]
            error_msg = error['msg']
            print(f"   - [{target_param}]: {error_msg}")

    assert response.status_code == 422 
    print(f"✅ 결과: 서버가 필수값 누락을 422로 잘 차단함")

# 7. 시작/종료 날짜 뒤집기 테스트
def test_get_schedules_reversed_date(schedule_api):
    print("\n\n=== [예외] 시작 날짜와 종료 날짜 역전 테스트 시작 ===")
    reversed_params = {
        "classroom_id": CLASSROOM_ID,
        "dt_start_ge": "2026-03-14T14:59:59.999Z", # 미래
        "dt_start_le": "2026-01-17T15:00:00.000Z", # 과거
        "count": 40
    }
    response = schedule_api.schedule_get_custom_params(reversed_params)
    
    print(f"▶ 응답 결과: {response.status_code}")
    print(f"▶ 응답 바디: {response.json()}")
    print("✅ 결과: 논리적 오류에 대한 서버 응답 확인 완료")