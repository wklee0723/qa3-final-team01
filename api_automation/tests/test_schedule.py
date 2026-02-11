"""
파일명: test_schedule.py
작성자: 김성호
작성일: 26/2/8 최종수정일 0211
대분류: 수업 일정 페이지
목적: 
- 
수업 일정 페이지에서 캘린더에 있는 모든 정보 가져오기,
캘린더의 모든 수업 일정 정보 중에서 특정 날짜의 정보 가져오기,
수업 일정 페이지에서 각 강의실에 참여 되는지 확인,
(예외)중복으로 강의실이 참여가 되는지 확인
(예외)유효하지 않은 classroom_id를 넣고 수업 일정 정보 가져오는 요청
(예외)필수 파라미터들을 누락 시키고 수업 일정 정보를 가져오는 요청 보내보기
(예외)시작일과 종료일을 뒤바꿔서 요청 보내보기

"""

import pytest
import allure
from apis.schedule_api import SchedulesApi
from utils.constants import CLASSROOM_ID,DT_START_GE,DT_START_LE,INVALID_ARTICLE_ID,SCHEDULE_COUNT

@pytest.fixture
def schedule_api(api_client):
    return SchedulesApi(api_client)

class TestSchedule:

    @allure.id("TC-SCH-01") #no
    @allure.feature("수업 일정 조회")#중분류
    @allure.story("전체 일정 조회")#기능
    @allure.title("[정상] classroom_id를 사용해 캘린더에 있는 모든 수업 일정 정보 조회")#시나리오
    def test_get_schedules(self, schedule_api):
        with allure.step("모든 수업 일정 정보 조회 API 호출"):
            response = schedule_api.schedule_get_imformation(
                classroom_id = CLASSROOM_ID,
                dt_start_ge = DT_START_GE,
                dt_start_le = DT_START_LE,
                count = SCHEDULE_COUNT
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


    @allure.id("TC-SCH-02") #no
    @allure.feature("수업 일정 조회")#중분류
    @allure.story("특정 날짜 일정 조회")#기능
    @allure.title("[정상] 특정 날짜 입력하여 수업 일정 요소 필터링")#시나리오
    def test_print_today_schedules(self, schedule_api):
        with allure.step("전체 일정 조회"):
            response = schedule_api.schedule_get_imformation(
                classroom_id = CLASSROOM_ID,
                dt_start_ge = DT_START_GE,
                dt_start_le = DT_START_LE,
                count = SCHEDULE_COUNT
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

    @allure.id("TC-SCH-03") #no
    @allure.feature("강의실 참여")#중분류
    @allure.story("강의실 입장")#기능
    @allure.title("[정상] lectureroom_id를 이용해 강의실 참가 테스트")#테스트시나리오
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
    
    @allure.id("TC-SCH-04") #no
    @allure.feature("강의실 참여")#중분류
    @allure.story("강의실 입장")
    @allure.title("[예외] 강의실 중복 입장 체크")
    def test_schedule_lecturoom_duplicate_enter(self, schedule_api):
        room_id = 135107 
        with allure.step("1차 입장 시도"):
            schedule_api.schedule_into_lecureroom(room_id)
        
        with allure.step("2차 중복 입장 시도 및 결과 확인"):
            resp2 = schedule_api.schedule_into_lecureroom(room_id)
            allure.attach(str(resp2.status_code), name="2차 시도 응답 코드",attachment_type=allure.attachment_type.TEXT)
            assert resp2.status_code == 409, f"⚠️ 서버가 중복 입장을 허용하고 있음 (결과: {resp2.status_code})"

    @allure.id("TC-SCH-05") #no
    @allure.feature("수업 일정 조회")#중분류        
    @allure.story("수업 일정 조회")#기능
    @allure.title("[예외] 유효하지 않은 classroom_ID를 넣어 조회")#테스트 시나리오
    def test_get_schedules_invalid_id(self, schedule_api):
        invalid_id = INVALID_ARTICLE_ID
        with allure.step(f"유효하지 않은 ID({invalid_id})로 조회"):
            response = schedule_api.schedule_get_imformation(
                classroom_id = INVALID_ARTICLE_ID,
                dt_start_ge = DT_START_GE,
                dt_start_le = DT_START_LE,
                count = SCHEDULE_COUNT
                )
            assert response.status_code != 200

        with allure.step("에러 메시지 확인"):
            try:
                msg = response.json()['detail'][0]['msg']
                allure.attach(msg, name="서버 에러 메시지",attachment_type=allure.attachment_type.TEXT)
            except:
                allure.attach("JSON 파싱 불가", name="상세")

    @allure.id("TC-SCH-06") #no
    @allure.feature("수업 일정 조회")#중분류
    @allure.story("수업 일정 조회")#기능
    @allure.title("[예외] 필수 파라미터 누락시켜서 수업 일정 조회 테스트")#테스트 시나리오
    def test_get_schedules_typo_param(self, schedule_api):
        bad_params = {"classroom_id": CLASSROOM_ID}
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

    @allure.id("TC-SCH-07") #no
    @allure.feature("수업 일정 조회")#중분류
    @allure.story("수업 일정 조회")#기능
    @allure.title("[예외] 시작/종료 날짜 뒤집어 수업 일정 조회 요청 보내기")#테스트 시나리오
    def test_get_schedules_reversed_date(self, schedule_api):
        reversed_params = {
            "classroom_id":CLASSROOM_ID,
            "dt_start_ge" : DT_START_LE,
            "dt_start_le" : DT_START_GE,
            "count" : SCHEDULE_COUNT
        }
        with allure.step("날짜가 역전된 파라미터로 요청 전송"):
            response = schedule_api.schedule_get_custom_params(reversed_params)
            allure.attach(str(response.json()), name="응답 바디",attachment_type=allure.attachment_type.TEXT)
            assert response.status_code == 409
            