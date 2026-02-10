"""
파일명: test_coursedashboard.py
작성자: 채은영
작성일: 2026-02-10
대분류: 학습 대시보드 페이지
목적: 
- 대시보드 API의 주요 기능에 대한 자동화 테스트 케이스 구현
- 각 API 호출이 예상대로 동작하는지 검증
- 상태코드 200 응답 확인
- 응답 데이터의 주요 필드 검증
- 네거티브 케이스 처리 검증
- Allure 보고서 작성을 위한 데코레이터 활용
"""

import time
from unittest import result
import allure
import pytest
from utils.config import DashboardConstant

    
# =================== 과목 > 강의 목록 조회 테스트 ====================
@allure.epic("학습 대시보드")
@allure.feature("과목 관리")
class TestGetCourseLectures:
    
    @allure.id("D-001")
    @allure.story("강의 목록 조회 (정상)")
    @allure.title("상태코드 200 확인")
    @allure.severity(allure.severity_level.CRITICAL) 
    def test_get_course_lectures_status_200(self, dashboard_api):
        """
        1. 상태코드 200 반환
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=DashboardConstant.CLASSROOM_ID, 
            filter_title="%%",         
            skip=0,                     
            count=40                    
        )
        
        assert response.status_code == 200, f"예상: 200, 실제: {response.status_code}, 응답: {response.text}"
    @allure.id("D-002")
    @allure.story("강의 목록 조회 (정상)")
    @allure.title("필수 필드 존재 확인")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_course_lectures_required_fields(self, dashboard_api):
        """
        2. 필수 필드 존재 확인
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=DashboardConstant.CLASSROOM_ID,
            filter_title="%%",
            skip=0,
            count=40
        )
        
        data = response.json()
        
        # 응답이 리스트인지 확인
        assert isinstance(data, list), "응답은 리스트여야 합니다"
        
        # 데이터가 비어있지 않은지 확인
        assert len(data) > 0, "강의 목록이 비어있습니다"
        
        # 첫 번째 강의 데이터 검증
        first_lecture = data[0]
        
        # course_id: 강의 고유 번호
        assert "course_id" in first_lecture, "course_id 필드가 없습니다"
        
        # classroom_course_status: 강의 상태 (예: active, inactive)
        assert "classroom_course_status" in first_lecture, "classroom_course_status 필드가 없습니다"
        
        # classroom_course_progress_data: 진행률 정보
        assert "classroom_course_progress_data" in first_lecture, "classroom_course_progress_data 필드가 없습니다"
        
        # 진행률 데이터 내부 검증
        progress_data = first_lecture["classroom_course_progress_data"]
        assert "progress" in progress_data, "progress 필드가 없습니다"
        assert 0 <= progress_data["progress"] <= 100, "진행률은 0에서 100 사이여야 합니다"
        
    @allure.id("D-003")
    @allure.story("강의 목록 조회 (정상)")
    @allure.title("데이터 타입 확인")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_course_lectures_data_types(self, dashboard_api):
        """
        3. 데이터 타입 확인
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=DashboardConstant.CLASSROOM_ID,
            filter_title="%%",
            skip=0,
            count=40
        )
        
        data = response.json()
        first_lecture = data[0]
        
        # course_id는 정수
        assert isinstance(first_lecture["course_id"], int), "course_id는 정수여야 합니다"
        
        # classroom_course_status는 문자열
        assert isinstance(first_lecture["classroom_course_status"], str), "classroom_course_status는 문자열이어야 합니다"
        
        # classroom_course_progress_data는 딕셔너리
        assert isinstance(first_lecture["classroom_course_progress_data"], dict), "classroom_course_progress_data는 딕셔너리여야 합니다"
        
        # progress는 숫자 (정수 또는 실수)
        progress_data = first_lecture["classroom_course_progress_data"]
        assert isinstance(progress_data["progress"], (int, float)), "progress는 숫자여야 합니다"
    
    @allure.id("D-004")
    @allure.story("강의 목록 조회 (예외)")
    @allure.title("존재하지 않는 classroom_id 처리")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_course_lectures_invalid_classroom_id(self, dashboard_api):
        """
        4. 존재하지 않는 classroom_id
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=DashboardConstant.INVALID_CLASSROOM_ID,
            filter_title="%%",
            skip=0,
            count=40
        )
        
        assert response.status_code in [409], f"예상: 409, 실제: {response.status_code}"
    @allure.id("D-005")
    @allure.story("강의 목록 조회 (예외)")
    @allure.title("음수 skip 값 처리")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_course_lectures_negative_skip(self, dashboard_api):
        """
        5. 음수 skip 값
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=DashboardConstant.CLASSROOM_ID,
            filter_title="%%",
            skip=-1, 
            count=40
        )
        
        assert response.status_code == 422, f"예상: 422, 실제: {response.status_code}, 응답: {response.text}"
    @allure.id("D-006")
    @allure.story("강의 목록 조회 (예외)")
    @allure.title("과도한 count 값 처리")
    @allure.severity(allure.severity_level.MINOR)
    def test_get_course_lectures_excessive_count(self, dashboard_api):
        """
        6. 과도한 count 값 처리
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=DashboardConstant.CLASSROOM_ID,
            filter_title="%%",
            skip=0,
            count=10000
        )
        
        # 1: 서버가 400 에러를 반환하는 경우
        if response.status_code == 400:
            assert True, "서버가 올바르게 400 에러 반환"
        
        # 2: 서버가 200을 반환하지만 데이터를 제한하는 경우
        elif response.status_code == 200:
            data = response.json()
            assert len(data) < 10000, f"서버가 데이터 개수를 제한해야 합니다. 실제 개수: {len(data)}"
        
        else:
            assert False, f"예상치 못한 상태코드: {response.status_code}"
            
# ==================== 학습자 정보 조회 테스트 ====================
@allure.epic("학습 대시보드")
@allure.feature("학습자 정보 조회")
class TestGetStudentInfo:
    """학습자 정보 조회 API 테스트"""
    @allure.id("D-추가")
    @allure.story("학습자 정보 조회 (정상)")
    @allure.title("상태코드 200 확인")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_student_info_status_code_200(self, dashboard_api):
        """
        1. 상태코드 200 반환
        """
        response = dashboard_api.get_student_info(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID
        )
        
        assert response.status_code == 200, f"예상: 200, 실제: {response.status_code}, 응답: {response.text}"
    
    @allure.id("D-추가")
    @allure.story("학습자 정보 조회 (정상)")
    @allure.title("필수 필드 존재 확인")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_student_info_required_fields(self, dashboard_api):
        """
        2. 필수 필드 존재 확인
        """
        response = dashboard_api.get_student_info(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID
        )
        
        data = response.json()
        
        # 최상위 필수 필드 검증
        assert "account" in data, "account 필드가 없습니다"
        assert "learning_progress" in data, "learning_progress 필드가 없습니다"
        assert "test_score" in data, "test_score 필드가 없습니다"
        assert "practice_score" in data, "practice_score 필드가 없습니다"
        assert "submit_cnt" in data, "submit_cnt 필드가 없습니다"
        assert "test_completed_cnt" in data, "test_completed_cnt 필드가 없습니다"
        
        # account 객체 내부 필드 검증
        account = data["account"]
        assert "id" in account, "account.id 필드가 없습니다"
        assert "email" in account, "account.email 필드가 없습니다"
        assert "fullname" in account, "account.fullname 필드가 없습니다"
        
        # 학생 ID 일치 확인
        assert account["id"] == int(DashboardConstant.STUDENT_ID), f"학생 ID 불일치: 요청 {DashboardConstant.STUDENT_ID}, 응답 {account['id']}"
        
        # 진행률 범위 검증
        progress = float(data["learning_progress"])
        assert 0 <= progress <= 100, f"학습 진행률은 0~100 사이여야 합니다: {progress}"
    
    @allure.id("D-추가")
    @allure.story("학습자 정보 조회 (정상)")
    @allure.title("데이터 타입 확인")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_student_info_data_types(self, dashboard_api):
        """
        3. 데이터 타입 확인
        """
        response = dashboard_api.get_student_info(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID
        )
        
        data = response.json()
        
        # account 타입 검증
        assert isinstance(data["account"], dict), "account는 딕셔너리여야 합니다"
        assert isinstance(data["account"]["id"], int), "account.id는 정수여야 합니다"
        assert isinstance(data["account"]["email"], str), "account.email은 문자열이어야 합니다"
        assert isinstance(data["account"]["fullname"], str), "account.fullname은 문자열이어야 합니다"
        
        # 점수/진행률은 문자열이지만 숫자로 변환 가능해야 함
        try:
            float(data["learning_progress"])
            float(data["test_score"])
            float(data["practice_score"])
        except ValueError as e:
            assert False, f"점수/진행률이 숫자로 변환 불가: {e}"
        
        # 카운트는 정수
        assert isinstance(data["submit_cnt"], int), "submit_cnt는 정수여야 합니다"
        assert isinstance(data["test_completed_cnt"], int), "test_completed_cnt는 정수여야 합니다"
    
    @allure.id("D-추가")
    @allure.story("학습자 정보 조회 (예외)")
    @allure.title("존재하지 않는 student_id 처리")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_student_info_invalid_student_id(self, dashboard_api):
        """
        4. 존재하지 않는 student_id
        """
        response = dashboard_api.get_student_info(
            student_id=DashboardConstant.INVALID_STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID
        )
        
        
        assert response.status_code == 409, f"예상: 409, 실제: {response.status_code}"
    
    @allure.id("D-추가")
    @allure.story("학습자 정보 조회 (예외)")
    @allure.title("존재하지 않는 classroom_id 처리")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_student_info_invalid_classroom_id(self, dashboard_api):
        """
        5. 존재하지 않는 classroom_id 처리
        """
        response = dashboard_api.get_student_info(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.INVALID_CLASSROOM_ID
        )
        
        assert response.status_code == 409, f"예상: 409, 실제: {response.status_code}"
    
    @allure.id("D-추가")
    @allure.story("학습자 정보 조회 (예외)")
    @allure.title("연결되지 않은 student/classroom 처리")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_student_info_mismatched_ids(self, dashboard_api):
        """
        6. 연결되지 않은 student/classroom 처리
        """
        response = dashboard_api.get_student_info(
            student_id=DashboardConstant.INVALID_STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID
        )
        assert response.status_code == 409, f"예상:409, 실제: {response.status_code}"


# ================= 과목 별 학습 현황 조회 테스트 ====================
@allure.epic("학습 대시보드")
@allure.feature("과목별 학습 현황 조회")
class TestGetCourseProgressList:
    
    @allure.id("D-추가")
    @allure.story("과목 별 학습 현황 조회 (정상)")
    @allure.title("상태코드 200 확인")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_course_progress_list_status_200(self, dashboard_api):
        """
        1. 상태코드 200 반환
        """
        response = dashboard_api.get_course_progress_list(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        assert response.status_code == 200, f"예상: 200, 실제: {response.status_code}, 응답: {response.text}"
    
    @allure.id("D-추가")
    @allure.story("과목 별 학습 현황 조회 (정상)")
    @allure.title("필수 필드 존재 확인")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_course_progress_list_required_fields(self, dashboard_api):
        """
        2. 필수 필드 존재 확인
        """
        response = dashboard_api.get_course_progress_list(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        data = response.json()
        
        # 응답이 리스트인지 확인
        assert isinstance(data, list), "응답은 리스트여야 합니다"
        
        # 데이터가 있는지 확인
        assert len(data) > 0, "과목 목록이 비어있습니다"
        
        first_course = data[0]
        
        # 최상위 필수 필드 검증
        required_fields = [
            "course",
            "learning_progress",
            "test_score",
            "practice_score",
            "submit_cnt",
            "test_completed_cnt"
        ]
    
        for field in required_fields:
            assert field in first_course, f"{field} 필드가 없습니다"
    
        # course 객체 내부 필드 존재 여부 검증
        course = first_course["course"]
        course_required_fields = ["id", "title", "course_type", "logo_url"]
        
        for field in course_required_fields:
            assert field in course, f"course.{field} 필드가 없습니다"
    
    @allure.id("D-추가")
    @allure.story("과목 별 학습 현황 조회 (정상)")
    @allure.title("데이터 타입 확인")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_course_progress_list_data_types(self, dashboard_api):
        """
        3. 데이터 타입 확인
        """
        response = dashboard_api.get_course_progress_list(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        data = response.json()
        first_course = data[0]
        
        # course 객체 타입 검증
        assert isinstance(first_course["course"], dict), "course는 딕셔너리여야 합니다"
        
        course = first_course["course"]
        
        # course 내부 필드 타입 검증
        assert isinstance(course["id"], int), "course.id는 정수여야 합니다"
        assert isinstance(course["title"], str), "course.title은 문자열이어야 합니다"
        assert isinstance(course["course_type"], int), "course.course_type은 정수여야 합니다"
        assert course["logo_url"] is None or isinstance(course["logo_url"], str), "course.logo_url은 문자열 또는 null이어야 합니다"
        
        # 점수/진행률 타입 검증 (문자열)
        assert isinstance(first_course["learning_progress"], str), "learning_progress는 문자열이어야 합니다"
        assert isinstance(first_course["test_score"], str), "test_score는 문자열이어야 합니다"
        assert isinstance(first_course["practice_score"], str), "practice_score는 문자열이어야 합니다"
        
        # 점수/진행률이 숫자 형식 문자열인지 검증
        try:
            float(first_course["learning_progress"])
            float(first_course["test_score"])
            float(first_course["practice_score"])
        except ValueError as e:
            assert False, f"점수/진행률이 숫자로 변환 불가: {e}"
        
        # 카운트 타입 검증 (정수)
        assert isinstance(first_course["submit_cnt"], int), "submit_cnt는 정수여야 합니다"
        assert isinstance(first_course["test_completed_cnt"], int), "test_completed_cnt는 정수여야 합니다"
    
    @allure.id("D-추가")
    @allure.story("과목 별 학습 현황 조회 (예외)")
    @allure.title("존재하지 않는 student_id 처리")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_course_progress_list_invalid_student_id(self, dashboard_api):
        """ 
        4. 존재하지 않는 student_id
        """
        #TODO: 404 반환으로 변경하는 것이 더 나아보임"
        response = dashboard_api.get_course_progress_list(
            student_id=DashboardConstant.INVALID_STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        assert response.status_code == 200, f"예상: 200, 실제: {response.status_code}"
        
        data = response.json()
        assert isinstance(data, list), "응답이 리스트 타입이어야 함"
        assert len(data) == 0, f"빈 배열 예상, 실제 길이: {len(data)}"
        
    @allure.id("D-추가")
    @allure.story("과목 별 학습 현황 조회 (예외)")
    @allure.title("음수 offset 값 처리")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_course_progress_list_negative_offset(self, dashboard_api):
        """
        5. 음수 offset
        """
        response = dashboard_api.get_course_progress_list(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID,
            offset=-1,
            count=5
        )
        
        assert response.status_code == 422, f"예상: 422, 실제: {response.status_code}"
    
    @allure.id("D-추가")
    @allure.story("과목 별 학습 현황 조회 (예외)")
    @allure.title("count=0 처리")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_course_progress_list_zero_count(self, dashboard_api):
        """
        6. count=0 처리
        """
        response = dashboard_api.get_course_progress_list(
            student_id=DashboardConstant.STUDENT_ID,
            classroom_id=DashboardConstant.CLASSROOM_ID,
            offset=0,
            count=0
        )
        
        assert response.status_code == 422, f"예상: 422, 실제: {response.status_code}"
        
# =================== AI 진단 ====================
@allure.epic("학습 대시보드")
@allure.feature("AI 진단")
class TestGetDiagnosis:
    
    @allure.id("TC-DB-AI-001")
    @allure.story("AI 진단 (정상)")
    @allure.title("AI 진단 전체 플로우 검증")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_diagnosis_full_flow(self, dashboard_api):
        
        with allure.step("1단계: AI 진단 요청 및 task_id 발급"):
            diagnosis_response = dashboard_api.get_diagnosis(
                classroom_id=DashboardConstant.CLASSROOM_ID,
                account_id=DashboardConstant.STUDENT_ID
            )
            
            # 상태코드 200 확인
            assert diagnosis_response.status_code == 200, f"AI 진단 요청 실패: {diagnosis_response.status_code}, 응답: {diagnosis_response.text}"
            json_data = diagnosis_response.json()
            
            # 필수 필드 존재 확인
            
            assert "task_id" in json_data, "task_id 필드가 없습니다"
            task_id = json_data["task_id"]
            assert isinstance(task_id, str), "task_id는 문자열이어야 합니다"
            assert len(task_id) > 0, "task_id가 비어있습니다"
            
            
            allure.attach(
                task_id,
                name="발급된 task_id",
                attachment_type=allure.attachment_type.TEXT
            )
        
        max_attempts = 30
        attempt = 0
        
        with allure.step(f"2단계: 작업 완료 대기"):
            max_wait_time = max_attempts * DashboardConstant.POLL_INTERVAL 
            while attempt < max_attempts:
                attempt += 1
                
                task_response = dashboard_api.get_task_result(task_id=task_id)
                assert task_response.status_code == 200, f"task 조회 실패: {task_response.status_code}"
                
                result = task_response.json()
                
                if result.get("done") == True:
                    allure.attach(
                        f"{attempt}번째 시도({attempt * DashboardConstant.POLL_INTERVAL}초)에서 완료",
                        name="완료 시점",
                        attachment_type=allure.attachment_type.TEXT
                    )
                    break
                
                time.sleep(DashboardConstant.POLL_INTERVAL)
            else:
                pytest.fail(f"작업이 {max_wait_time}초 안에 완료되지 않았습니다")
        
        with allure.step("3단계: 응답 구조 검증"):
            assert "done" in result, "done 필드가 없습니다"
            assert "data" in result, "data 필드가 없습니다"
            
            assert isinstance(result["done"], bool), "done은 boolean이어야 합니다"
            assert result["done"] == True, "done이 true가 아닙니다"
            
            data = result["data"]
            assert data is not None, "data가 null입니다"
            
            # data 안의 필수 필드
            assert "diagnosis" in data, "diagnosis 필드가 없습니다"
            assert "raise_exception" in data, "raise_exception 필드가 없습니다"
            
            # diagnosis 값 검증
            diagnosis = data["diagnosis"]
            assert isinstance(diagnosis, str), "diagnosis는 문자열이어야 합니다"
            assert len(diagnosis.strip()) > 0, "diagnosis가 비어있습니다"
            assert len(diagnosis.strip()) >= 10, "diagnosis가 너무 짧습니다 (최소 10자)"
            
            # raise_exception 검증 (에러 없어야 함)
            exception = data["raise_exception"]
            assert exception is None, f"예상치 못한 에러 발생: {exception}"
            
            allure.attach(
                diagnosis,
                name="진단 결과",
                attachment_type=allure.attachment_type.TEXT
            )