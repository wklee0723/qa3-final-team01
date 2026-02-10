"""
파일명: test_class_home.py
작성자: 박예진
작성일: 26/2/4 (최종 수정일 : 26/2/9)
대분류: 클래스 홈 페이지
목적: 
- 사용자 이름 & 학습 진행률 받아오는 API 테스트 (정상)
- 잘못된 student ID로 들어가는 케이스 (예외)
- 잘못된 classroom_id로 들어가는 케이스 (예외)
- 클래스 홈에서 2월 5일 일정(count:10) / 전체 일정(count:40)을 불러오기 (정상)
- 비정상 일정 갯수(count) 테스트 (예외)
- 이어서 학습 버튼 클릭 - 퀴즈페이지 (정상)
- 이어서 학습 버튼 클릭 - 잘못된 퀴즈 id (예외)

"""

import pytest, allure
from apis.class_home_api import ClassHomeAPI
from utils.config import ClassHomeConstant

@allure.epic("클래스 홈")
@allure.feature("클래스 홈 API 테스트")
class TestClassHome:

    @pytest.fixture
    def student_api(self,api_client):
        return ClassHomeAPI(api_client)

    @allure.id("추가예정")
    @allure.story("사용자 이름 & 학습 진행률 받아오는 케이스 (정상)")
    # ======= 사용자 이름 & 학습 진행률 받아오는 케이스 (정상) =========
    def test_get_name_and_learning_progress(self,student_api):
        response = student_api.get_name_and_learning_progress(
            student_id = ClassHomeConstant.student_id,
            classroom_id = ClassHomeConstant.classroom_id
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


    @allure.id("추가예정")
    @allure.story("잘못된 student ID로 들어가는 케이스 (예외)")
    # ======= 잘못된 student ID로 들어가는 케이스 (예외)  =========
    def test_get_name_and_learning_progress_invalid_id(self,student_api):
        response = student_api.get_name_and_learning_progress(
            student_id = ClassHomeConstant.invalid_student_id,
            classroom_id = ClassHomeConstant.classroom_id
        )

        data = response.json()
        assert response.status_code == 409, f"상태 코드가 409가 아님, 실제값: {response.status_code}"
        assert data["code"] == "model_not_found" # DB에 데이터가 없음
        # Student 데이터 중에서 account_id가 잘못돼서 생기는 409 오류인지 확인
        assert data["detail"].get("Student") == ["account_id"]

    @allure.id("추가예정")
    @allure.story("잘못된 classroom_id로 들어가는 케이스 (예외)")
    # ======= 잘못된 classroom_id로 들어가는 케이스 (예외)  =========
    def test_get_name_and_learning_progress_classroom_id(self,student_api):
        response = student_api.get_name_and_learning_progress(
            student_id = ClassHomeConstant.student_id,
            classroom_id = ClassHomeConstant.invalid_classroom_id
        )

        data = response.json()
        assert response.status_code == 409, f"상태 코드가 409가 아님, 실제값: {response.status_code}"
        assert data["code"] == "model_not_found" # DB에 데이터가 없음
        # Classroom 데이터 중에서 classroom_id가 잘못돼서 생기는 409 오류인지 확인
        assert data["detail"].get("Classroom") == ["classroom_id"]


    @allure.id("추가예정")
    @allure.story("클래스 홈에서 2월 5일 일정(count:10) / 전체 일정(count:40)을 불러오기 (정상)")
    # ======= 클래스 홈에서 2월 5일 일정(count:10) / 전체 일정(count:40)을 불러오기 (정상) =========
    @pytest.mark.parametrize("count_value", [10, 40])

    def test_get_schedules_by_count(self,student_api, count_value):
        response = student_api.get_all_schedules(
            classroom_id = ClassHomeConstant.classroom_id,
            dt_start_ge = ClassHomeConstant.dt_start_ge,
            dt_start_le = ClassHomeConstant.dt_start_le,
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


    # TODO : 상태코드 수정예정
    @allure.id("추가예정")
    @allure.story("비정상 일정 갯수(count) 테스트 (예외)")
    # ======= 비정상 일정 갯수(count) 테스트 (예외) =========
    @pytest.mark.parametrize("count_value, expected_status", [
        (0, 200), # count=0, 200처리되지만 빈배열 [] 
        (-1, 409) # count=-1, 409 에러
    ])

    def test_get_schedules_invalid_count(self,student_api, count_value, expected_status): 
        response = student_api.get_all_schedules(
            classroom_id = ClassHomeConstant.classroom_id,
            dt_start_ge = ClassHomeConstant.dt_start_ge,
            dt_start_le = ClassHomeConstant.dt_start_le,
            count = count_value
        )

        assert response.status_code == expected_status, f"count {count_value} 요청 시 {expected_status}를 기대했으나 {response.status_code}가 옴"

        if expected_status == 200:
            data = response.json()
            assert len(data) == 0, f"data가 빈 배열이 아님"

        elif expected_status == 409:
            data = response.json()
            assert response.status_code == 409, f"상태 코드가 409가 아님, 실제값: {response.status_code}"
            # 에러코드 확인
            assert data.get("code") == "elice_calendar_unexpected_result"
            # detail 내부의 상태값이 500(서버에러)인지 확인
            assert data["detail"]["status_code"] == 500

    
    @allure.id("추가예정")
    @allure.story("이어서 학습 버튼 클릭 - 퀴즈페이지 (정상)")
    # ======= 이어서 학습 버튼 클릭 - 퀴즈페이지 (정상) =========
    def test_continue_learning(self,student_api): 
        response = student_api.get_continue_learning(
            ts = ClassHomeConstant.ts,
            material_quiz_id = ClassHomeConstant.material_quiz_id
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

    @allure.id("추가예정")
    @allure.story("이어서 학습 버튼 클릭 - 잘못된 퀴즈 id (예외)")
    # ======= 이어서 학습 버튼 클릭 - 잘못된 퀴즈 id (예외) =========
    def test_continue_learning_invalid_quizid(self,student_api): 
        response = student_api.get_continue_learning(
            ts = ClassHomeConstant.ts,
            material_quiz_id = ClassHomeConstant.invalid_material_quiz_id
        )

        # 상태 코드는 성공(200), body 안에 status_code가 409로 돼있음
        assert response.status_code == 200, f"상태 코드가 200가 아님, 실제값: {response.status_code}"
        data = response.json()

        # 바디 내부 비즈니스 로직 검증
        assert data["_result"]["status_code"] == 409
        assert data["fail_code"] == "not_found_lecture_page"

    # TODO : 개발 중 ..
    @allure.id("추가예정")
    @allure.story(" 클래스홈에서 '게시판 목록' 가져오기 (정상)")
    # ======= 클래스홈에서 '게시판 목록' 가져오기 (정상) =========
    def test_get_classhome_board_list(self,student_api): 
        response = student_api.get_classhome_board_list(
            classroom_id = ClassHomeConstant.classroom_id,
            filter_title = ClassHomeConstant.filter_title,
            board_list_sort_by = ClassHomeConstant.board_list_sort_by,
            board_list_skip = ClassHomeConstant.board_list_skip ,
            board_list_count = ClassHomeConstant.board_list_count
        )

        assert response.status_code == 200, f"상태 코드가 200가 아님, 실제값: {response.status_code}"
        data = response.json()




    

       