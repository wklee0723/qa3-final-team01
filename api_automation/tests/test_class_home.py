"""
파일명: test_class_home.py
작성자: 박예진
작성일: 26/2/4 (최종 수정일 : 26/2/12)
대분류: 클래스 홈 페이지
목적: 
- 사용자 이름 & 학습 진행률 받아오는 API 테스트 (정상)
- 잘못된 student ID로 들어가는 케이스 (예외)
- 잘못된 classroom_id로 들어가는 케이스 (예외)
- 클래스 홈에서 2월 5일 일정(count:10) / 전체 일정(count:40)을 불러오기 (정상)
- 비정상 일정 갯수(count:0,-1) 테스트 (예외)
- 이어서 학습 버튼 클릭 - 퀴즈페이지 (정상)
- 이어서 학습 버튼 클릭 - 잘못된 퀴즈 id (예외)
- 클래스 홈에서 '게시판 목록' 가져오기 (정상)
- 클래스 홈에서 게시글 0개(count:0), -1개(count:-1) 가져오기 (예외)
- 오늘의 일정에서 QR 체크인 & 체크아웃 (정상/예외)
"""

import pytest, allure, datetime
from apis.class_home_api import ClassHomeAPI
from utils.constants import (
    CLASSROOM_ID, 
    CLASSHOME_STUDENT_ID,
    INVALID_STUDENT_ID_CLASSHOME, 
    INVALID_CLASSROOM_ID_CLASSHOME,
    DT_START_GE, 
    DT_START_LE, 
    TS, MATERIAL_QUIZ_ID, 
    INVALID_MATERIAL_QUIZ_ID,
    FILTER_TITLE,
    BOARD_LIST_SORT_BY,
    BOARD_LIST_SKIP,
    BOARD_LIST_COUNT,
    LECTURE_PAGE_ID
)

@allure.epic("클래스 홈 API 테스트")
# @allure.feature("클래스 홈 API 테스트")
class TestClassHome:

    @pytest.fixture
    def student_api(self,api_client):
        return ClassHomeAPI(api_client)

    @allure.id("TC-CLH-03")
    @allure.story("사용자 정보 & 학습 진행률 조회")
    @allure.title("사용자 이름 & 학습 진행률 받아오는 케이스 (정상)")
    # ======= 사용자 이름 & 학습 진행률 받아오는 케이스 (정상) =========
    def test_get_name_and_learning_progress(self,student_api):
        response = student_api.get_name_and_learning_progress(
            student_id = CLASSHOME_STUDENT_ID,
            classroom_id = CLASSROOM_ID
        )

        assert response.status_code == 200, f"상태 코드가 200이 아님, 실제값: {response.status_code}"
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


    @allure.id("TC-CLH-04")
    @allure.story("사용자 정보 & 학습 진행률 조회")
    @allure.title("잘못된 student ID로 들어가는 케이스 (예외)")
    # ======= 잘못된 student ID로 들어가는 케이스 (예외)  =========
    def test_get_name_and_learning_progress_invalid_id(self,student_api):
        response = student_api.get_name_and_learning_progress(
            student_id = INVALID_STUDENT_ID_CLASSHOME,
            classroom_id = CLASSROOM_ID
        )

        data = response.json()
        assert response.status_code == 409, f"상태 코드가 409가 아님, 실제값: {response.status_code}"
        # assert data["code"] == "model_not_found" # DB에 데이터가 없음
        # Student 데이터 중에서 account_id가 잘못돼서 생기는 409 오류인지 확인
        assert data["detail"].get("Student") == ["account_id"]


    @allure.id("TC-CLH-05")
    @allure.story("사용자 정보 & 학습 진행률 조회")
    @allure.title("잘못된 classroom_id로 들어가는 케이스 (예외)")
    # ======= 잘못된 classroom_id로 들어가는 케이스 (예외)  =========
    def test_get_name_and_learning_progress_classroom_id(self,student_api):
        response = student_api.get_name_and_learning_progress(
            student_id = CLASSHOME_STUDENT_ID,
            classroom_id = INVALID_CLASSROOM_ID_CLASSHOME
        )
        data = response.json()
        assert response.status_code == 409, f"상태 코드가 409가 아님, 실제값: {response.status_code}"
        # assert data["code"] == "model_not_found" # DB에 데이터가 없음
        # Classroom 데이터 중에서 classroom_id가 잘못돼서 생기는 409 오류인지 확인
        assert data["detail"].get("Classroom") == ["classroom_id"]


    @allure.id("TC-CLH-06")
    @allure.story("오늘의 일정 조회")
    @allure.title("클래스 홈에서 2월 5일 일정(count:10) / 전체 일정(count:40)을 불러오기 (정상)")
    # ======= 클래스 홈에서 2월 5일 일정(count:10) / 전체 일정(count:40)을 불러오기 (정상) =========
    @pytest.mark.parametrize("count_value", [10, 40])

    def test_get_schedules_by_count(self,student_api, count_value):
        response = student_api.get_all_schedules(
            classroom_id = CLASSROOM_ID,
            dt_start_ge = DT_START_GE,
            dt_start_le = DT_START_LE,
            count = count_value
        )
        assert response.status_code == 200, f"상태 코드가 200가 아님, 실제값: {response.status_code}"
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

    @allure.id("TC-CLH-07")
    @allure.story("오늘의 일정 조회")
    @allure.title("비정상 일정 갯수(count) 테스트 (예외)")
    # ======= 비정상 일정 갯수(count) 테스트 (예외) =========
    @pytest.mark.parametrize("count_value, expected_status", [
        (0, 409), # count=0, 409 에러
        (-1, 409) # count=-1, 409 에러
    ])

    def test_get_schedules_invalid_count(self,student_api, count_value, expected_status): 
        response = student_api.get_all_schedules(
            classroom_id = CLASSROOM_ID,
            dt_start_ge = DT_START_GE,
            dt_start_le = DT_START_LE,
            count = count_value
        )

        assert response.status_code == expected_status, f"상태코드가 {expected_status}가 아님, 실제값: {response.status_code}"
        data = response.json()
    
        # 비정상적인(무의미한) 요청 (논리오류 - 422)
        assert data["detail"]["status_code"] == 422 
        # inner_detail = data["detail"]["resp_json"]["detail"]
        # 설정된 값(1)보다 크거나 같지 않음
        # assert inner_detail["type"] == "value_error.number.not_ge"

    @allure.id("TC-CLH-08")
    @allure.story("이어서 학습 기능")
    @allure.title("이어서 학습 버튼 클릭 - 퀴즈페이지 (정상)")
    # ======= 이어서 학습 버튼 클릭 - 퀴즈페이지 (정상) =========
    def test_continue_learning(self,student_api): 
        response = student_api.get_continue_learning(
            ts = TS,
            material_quiz_id = MATERIAL_QUIZ_ID
        )

        assert response.status_code == 200, f"상태 코드가 200가 아님, 실제값: {response.status_code}"
        data = response.json()

        # body안의 material_quiz 딕셔너리
        quiz = data.get("material_quiz")
    
        # 필수 필드 검증 
        assert quiz is not None, "퀴즈가 없음"
        assert "title" in quiz, "퀴즈에 title(퀴즈제목)가 없음."
        assert "question_title" in quiz, "퀴즈에 question_title(퀴즈 문항)가 없음."
        assert "options" in quiz, "퀴즈에 options(보기)가 없음."
        # options(퀴즈보기)안의 0번째 임의의 데이터를 추출
        first_option = quiz["options"][0]
        assert "content" in first_option, "퀴즈보기의 내용이 없음"

        # 타입 검증
        assert isinstance(quiz["title"], str), "퀴즈제목이 str이 아님"
        assert isinstance(quiz["question_title"], str), "퀴즈문항이 str이 아님"
        assert isinstance(quiz["options"], list), "퀴즈보기가 list가 아님"
        assert isinstance(first_option["content"], str), "퀴즈보기의 내용이 str이 아님"

        # 값 검증
        assert len(quiz["title"]) > 0, "퀴즈제목이 비어있음"
        assert len(quiz["question_title"]) > 0, "퀴즈문항이 비어있음"
        assert len(first_option["content"]) > 0, "퀴즈보기의 내용이 비어있음"

    @allure.id("TC-CLH-09")
    @allure.story("이어서 학습 기능")
    @allure.title("이어서 학습 버튼 클릭 - 잘못된 퀴즈 id (예외)")
    # ======= 이어서 학습 버튼 클릭 - 잘못된 퀴즈 id (예외) =========
    def test_continue_learning_invalid_quizid(self,student_api): 
        response = student_api.get_continue_learning(
            ts = TS,
            material_quiz_id = INVALID_MATERIAL_QUIZ_ID
        )

        # 상태 코드는 성공(200), body 안에 status_code가 409로 돼있음 --> 버그?
        assert response.status_code == 200, f"상태 코드가 200가 아님, 실제값: {response.status_code}"
        data = response.json()

        # 바디 내부 비즈니스 로직 검증
        assert data["_result"]["status_code"] == 409
        assert data["fail_code"] == "not_found_lecture_page"


    @allure.id("TC-CLH-10")
    @allure.story("게시판 목록 조회")
    @allure.title("클래스 홈에서 '게시판 목록' 한 개의 페이지(count:10) 가져오기 (정상)")
    # ======= 클래스 홈에서 '게시판 목록' 가져오기 (정상) =========
    def test_get_classhome_board_list(self,student_api): 
        response = student_api.get_classhome_board_list(
            classroom_id = CLASSROOM_ID,
            filter_title = FILTER_TITLE,
            board_list_sort_by = BOARD_LIST_SORT_BY,
            board_list_skip =   BOARD_LIST_SKIP,  
            board_list_count = BOARD_LIST_COUNT
        )

        assert response.status_code == 200, f"상태 코드가 200가 아님, 실제값: {response.status_code}"
        data = response.json()

        # 필수 필드 검증 (게시글이 있을 때, 0번째 임의의 데이터를 추출)
        if len(data) > 0:
            first_post = data[0]  
            
            assert "user" in first_post, "user 정보가 없음"
            user_info = first_post["user"]
            assert "fullname" in user_info, "user 이름이 없음"
            assert "board_id" in first_post, "게시물 id가 없음"
            assert "title" in user_info, "게시글 제목이 없음"
            assert "content" in user_info, "게시글 내용이 없음"
            assert "like_count" in user_info, "게시글 좋아요가 없음"
            assert "created" in user_info, "게시글 작성시간이 없음"

            # 타입 검증
            assert isinstance(user_info.get("fullname"), str), "user 이름이 str이 아님"
            assert isinstance(first_post["board_id"], int), "게시물 id가 숫자가 아님"
            assert isinstance(first_post["title"], str), "게시글 제목이 문자열이 아님"
            assert isinstance(first_post["content"], str), "게시글 내용이 문자열이 아님"
            assert isinstance(first_post["like_count"], int), "게시글 좋아요가 숫자가 아님"
            assert isinstance(first_post["created"], str), "게시글 작성시간이 문자열이 아님"

            # 값 검증
            assert len(first_post["title"]) > 0, "게시글 제목이 비어있음"
            assert len(first_post["content"]) > 0, "게시글 내용이 비어있음"
            assert first_post["like_count"] >= 0, "좋아요 수가 음수임"

    @allure.id("TC-CLH-11")
    @allure.story("게시판 목록 조회")
    @allure.title("클래스 홈에서 게시글 0개(count:0), -1개(count:-1) 가져오기 (예외)")
    # ======= 클래스 홈에서 게시글 0개(count:0), -1개(count:-1) 가져오기 (예외) =========
    @pytest.mark.parametrize("count_value, expected_status", [
        (0, 200), # count=0, 200 [] 
        (-1, 422) # count=-1, 422 에러
    ])

    def test_get_classhome_board_list_invalid_count(self,student_api,count_value,expected_status): 
        response = student_api.get_classhome_board_list(
            classroom_id = CLASSROOM_ID,
            filter_title = FILTER_TITLE,
            board_list_sort_by = BOARD_LIST_SORT_BY,
            board_list_skip =   BOARD_LIST_SKIP,  
            board_list_count = count_value
        )

        assert response.status_code == expected_status, f"상태코드가 {expected_status}가 아님, 실제값: {response.status_code}"
        data = response.json()

        if count_value == 0:
            assert isinstance(data, list), "응답이 리스트 형식이 아님"
            assert len(data) == 0, f"요청 개수가 0일 때 결과도 0개여야 함 (실제: {len(data)})"

        elif count_value == -1:
            error = data["detail"][0]
            assert "count" in error["loc"], "에러가 발생한 필드가 'count'가 아님"
            assert str(error["input"]) == "-1", f"서버에 기록된 입력값이 -1이 아님 (실제: {error['input']})"

  
    @allure.id("TC-CLH-12")
    @allure.story("오늘의 일정 조회")
    @allure.title("오늘의 일정'에서 QR 체크인&체크아웃 (정상/예외)")
    # ======= '오늘의 일정'에서 QR 체크인&체크아웃 (정상/예외) =========
    def test_get_classhome_qr_code(self,student_api): 
        # 현재 시각
        now = datetime.datetime.now().time()
        # QR 체크인 / 체크아웃 가능 시간 (08:00 ~ 10:00 / 22:50~22:00)
        am_start, am_end = datetime.time(9, 50), datetime.time(10, 10)
        pm_start, pm_end = datetime.time(20, 50), datetime.time(22, 0)
        response = student_api.get_classhome_qr_code(
                lecture_page_id = LECTURE_PAGE_ID
            )
        data = response.json()
        status_code = data["_result"]["status_code"]
        
        # qr 가능한 시간대인지? (오전 or 오후)
        is_qr_available  = (am_start <= now <= am_end) or (pm_start <= now <= pm_end)

        if is_qr_available :
            assert status_code == 200, f"운영 시간({now})인데 실패함. 코드: {status_code}"
            assert data["_result"]["status"] == "ok"
        else:
            assert status_code == 409, f"운영 시간 외({now})인데 성공함. 코드: {status_code}"
            assert data["_result"]["status"] == "fail"

   


            

    


            


    






        

       