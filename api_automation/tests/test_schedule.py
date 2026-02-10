import pytest
import allure
from apis.schedule_api import SchedulesApi
from utils.config import Schedule

@pytest.fixture
def schedule_api(api_client):
    return SchedulesApi(api_client)

@allure.epic("수업 일정 관리")
@allure.feature("수업 일정 조회")
class TestSchedule:

    @allure.story("전체 일정 조회")
    @allure.title("[정상] 모든 수업 일정 정보 조회")
    @allure.description("강의실 ID를 사용하여 해당 강의실의 모든 수업 일정을 성공적으로 불러오는지 확인합니다.")
    def test_get_schedules(self, schedule_api):
        with allure.step("모든 수업 일정 정보 조회 API 호출"):
            response = schedule_api.schedule_get_imformation(
                classroom_id = Schedule.classroom_id,
                dt_start_ge = Schedule.dt_start_ge,
                dt_start_le = Schedule.dt_start_le,
                count = Schedule.count
            )
        
        with allure.step("응답 코드 및 데이터 형식 검증"):
            allure.attach(str(response.status_code), name="응답 코드")
            assert response.status_code == 200
            print(response.status_code)
            data = response.json()
            assert isinstance(data, list)

        if len(data) > 0:
            with allure.step("응답 데이터 필드 검증"):
                assert "summary" in data[0]
                allure.attach(data[0]['summary'], name="첫 번째 일정 요약",attachment_type=allure.attachment_type.TEXT)

    @allure.story("오늘의 일정 필터링")
    @allure.title("[정상] 금일 수업 일정 요소 필터링")
    def test_print_today_schedules(self, schedule_api):
        with allure.step("전체 일정 조회"):
            response = schedule_api.schedule_get_imformation(
                classroom_id = Schedule.classroom_id,
                dt_start_ge = Schedule.dt_start_ge,
                dt_start_le = Schedule.dt_start_le,
                count = Schedule.count
            )
            all_schedules = response.json()
        
        with allure.step("오늘 날짜(2026-02-09) 데이터 필터링"):
            today_schedules = [
                item for item in all_schedules 
                if item["dt_start"].startswith("2026-02-09")
            ]
            allure.attach(f"필터링 된 건수: {len(today_schedules)}", name="결과 요약",attachment_type=allure.attachment_type.TEXT)
        
        for idx, schedule in enumerate(today_schedules, 1):
            with allure.step(f"일정 확인: {schedule['summary']}"):
                pass

    @allure.story("강의실 입장")
    @allure.title("[정상] 강의실 참가 테스트")
    @pytest.mark.parametrize("room_id", [135107, 135109, 135111])
    def test_schedule_lecturoom_enter(self, schedule_api, room_id):
        with allure.step(f"강의실(ID: {room_id}) 입장 시도"):
            response = schedule_api.schedule_into_lecureroom(room_id)
            assert response.status_code == 200

        with allure.step("서버 응답 데이터 검증"):
            data = response.json()
            assert data["_result"]["status"] == "ok"
            assert data["lectureroom"]["id"] == room_id
            allure.attach(data['lectureroom']['title'], name="입장한 강의실 이름",attachment_type=allure.attachment_type.TEXT)

    @allure.story("예외 케이스")
    @allure.title("[예외] 강의실 중복 입장 체크")
    def test_schedule_lecturoom_duplicate_enter(self, schedule_api):
        room_id = 135107 
        with allure.step("1차 입장 시도"):
            schedule_api.schedule_into_lecureroom(room_id)
        
        with allure.step("2차 중복 입장 시도 및 결과 확인"):
            resp2 = schedule_api.schedule_into_lecureroom(room_id)
            allure.attach(str(resp2.status_code), name="2차 시도 응답 코드",attachment_type=allure.attachment_type.TEXT)
            assert resp2.status_code == 409, f"⚠️ 서버가 중복 입장을 허용하고 있음 (결과: {resp2.status_code})"
            
    @allure.story("예외 케이스")
    @allure.title("[예외] 유효하지 않은 강의실 ID 조회")
    def test_get_schedules_invalid_id(self, schedule_api):
        invalid_id = Schedule.invalid_id 
        with allure.step(f"유효하지 않은 ID({invalid_id})로 조회"):
            response = schedule_api.schedule_get_imformation(
                classroom_id = Schedule.invalid_id,
                dt_start_ge = Schedule.dt_start_ge,
                dt_start_le = Schedule.dt_start_le,
                count = Schedule.count)
            assert response.status_code != 200

        with allure.step("에러 메시지 확인"):
            try:
                msg = response.json()['detail'][0]['msg']
                allure.attach(msg, name="서버 에러 메시지",attachment_type=allure.attachment_type.TEXT)
            except:
                allure.attach("JSON 파싱 불가", name="상세")

    @allure.story("예외 케이스")
    @allure.title("[예외] 필수 파라미터 누락")
    def test_get_schedules_typo_param(self, schedule_api):
        bad_params = {"classroom_id": Schedule.classroom_id}
        with allure.step("필수 파라미터 누락된 요청 전송"):
            response = schedule_api.schedule_get_custom_params(bad_params)
            assert response.status_code == 422 
            print(response.json())
            print(response.status_code)
            
        with allure.step("누락된 파라미터 위치(loc) 분석"):
            data = response.json()
            if "detail" in data:
                for error in data["detail"]:
                    target_param = error['loc'][-1]
                    allure.attach(error['msg'], name=f"누락된 필드: {target_param}",attachment_type=allure.attachment_type.TEXT)

    @allure.story("예외 케이스")
    @allure.title("[예외] 시작/종료 날짜 뒤집기")
    def test_get_schedules_reversed_date(self, schedule_api):
        reversed_params = {
            "classroom_id":Schedule.classroom_id,
            "dt_start_ge" : Schedule.dt_start_le,
            "dt_start_le" : Schedule.dt_start_ge,
            "count" : Schedule.count
        }
        with allure.step("날짜가 역전된 파라미터로 요청 전송"):
            response = schedule_api.schedule_get_custom_params(reversed_params)
            allure.attach(str(response.json()), name="응답 바디",attachment_type=allure.attachment_type.TEXT)
            assert response.status_code == 409
            