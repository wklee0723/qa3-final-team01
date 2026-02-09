"""
파일명: test_coursedashboard.py
작성자: 채은영
작성일: 2026-02-07
대분류: 학습 대시보드 페이지
목적: 
- 대시보드 API의 주요 기능에 대한 자동화 테스트 케이스 구현
- 각 API 호출이 예상대로 동작하는지 검증
- 상태코드 200 응답 확인
- 응답 데이터의 주요 필드 검증
"""

import time
from utils.config import CLASSROOM_ID, STUDENT_ID

    
# =================== 과목 > 강의 목록 조회 테스트 ====================
class TestGetCourseLectures:
    """과목 > 강의 목록 조회 API 테스트"""

    def test_get_course_lectures_status_200(self, dashboard_api):
        """
        정상 케이스: 상태코드 200 반환
        
        개념:
        - 상태코드(status code): 서버가 요청을 어떻게 처리했는지 알려주는 숫자
        - 200: 요청 성공을 의미
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=CLASSROOM_ID,  # 클래스룸 ID
            filter_title="%%",           # 전체 강의 검색 (SQL LIKE 패턴)
            skip=0,                      # 처음부터 조회
            count=40                     # 최대 40개 가져오기
        )
        
        assert response.status_code == 200, \
            f"예상: 200, 실제: {response.status_code}, 응답: {response.text}"
    
    
    def test_get_course_lectures_required_fields(self, dashboard_api):
        """
        정상 케이스: 필수 필드 존재 확인
        
        개념:
        - JSON 응답 구조 검증: API가 반환하는 데이터가 올바른 형식인지 확인
        - 필수 필드: 반드시 있어야 하는 데이터 항목들
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=CLASSROOM_ID,
            filter_title="%%",
            skip=0,
            count=40
        )
        
        data = response.json()  # JSON 형식으로 변환
        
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
        
        
    def test_get_course_lectures_data_types(self, dashboard_api):
        """정상 케이스: 데이터 타입 확인"""
        response = dashboard_api.get_course_lectures(
            classroom_id=CLASSROOM_ID,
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
    
    
    def test_get_course_lectures_invalid_classroom_id(self, dashboard_api):
        """
        네거티브 케이스: 존재하지 않는 classroom_id
        
        개념:
        - 네거티브 테스트: 잘못된 입력에 대해 올바르게 에러를 반환하는지 확인
        - 400 (Bad Request): 잘못된 요청
        - 404 (Not Found): 리소스를 찾을 수 없음
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=999999999,  # 존재하지 않는 ID
            filter_title="%%",
            skip=0,
            count=40
        )
        
        assert response.status_code in [400, 404, 422], f"예상: 400/404/422, 실제: {response.status_code}"
    
    
    def test_get_course_lectures_negative_skip(self, dashboard_api):
        """
        네거티브 케이스: 음수 skip 값
        
        개념:
        - skip: 페이지네이션에서 건너뛸 항목 수
        - 음수는 논리적으로 불가능하므로 400 에러 예상
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=CLASSROOM_ID,
            filter_title="%%",
            skip=-1, 
            count=40
        )
        
        assert response.status_code == 400, f"예상: 400, 실제: {response.status_code}, 응답: {response.text}"
    
    
    def test_get_course_lectures_excessive_count(self, dashboard_api):
        """
        네거티브 케이스: 과도한 count 값
        
        개념:
        - count: 한 번에 가져올 데이터 개수
        - 너무 큰 값은 서버 부하를 일으킬 수 있어 제한해야 함
        """
        response = dashboard_api.get_course_lectures(
            classroom_id=CLASSROOM_ID,
            filter_title="%%",
            skip=0,
            count=10000  # 비정상적으로 큰 값
        )
        
        # 방법 1: 서버가 400 에러를 반환하는 경우
        if response.status_code == 400:
            assert True, "서버가 올바르게 400 에러 반환"
        
        # 방법 2: 서버가 200을 반환하지만 데이터를 제한하는 경우
        elif response.status_code == 200:
            data = response.json()
            assert len(data) < 10000, f"서버가 데이터 개수를 제한해야 합니다. 실제 개수: {len(data)}"
        
        else:
            assert False, f"예상치 못한 상태코드: {response.status_code}"
            
# ==================== 학습자 정보 조회 테스트 ====================

class TestGetStudentInfo:
    """학습자 정보 조회 API 테스트"""
    
    def test_get_student_info_status_code_200(self, dashboard_api):
        """
        정상 케이스: 상태코드 200 반환
        
        개념:
        - GET 요청: 데이터 조회
        - 200: 조회 성공
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
        )
        
        assert response.status_code == 200, \
            f"예상: 200, 실제: {response.status_code}, 응답: {response.text}"
    
    
    def test_get_student_info_required_fields(self, dashboard_api):
        """
        정상 케이스: 필수 필드 존재 확인
        
        개념:
        - account: 학생 계정 정보를 담은 객체
        - learning_progress: 전체 학습 진행률
        - 중첩 객체: account 안에 id, email 등이 들어있음
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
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
        assert account["id"] == int(STUDENT_ID), f"학생 ID 불일치: 요청 {STUDENT_ID}, 응답 {account['id']}"
        
        # 진행률 범위 검증 (문자열을 float로 변환)
        progress = float(data["learning_progress"])
        assert 0 <= progress <= 100, f"학습 진행률은 0~100 사이여야 합니다: {progress}"
    
    
    def test_get_student_info_data_types(self, dashboard_api):
        """
        정상 케이스: 각 필드의 데이터 타입 확인
        
        개념:
        - int: 정수 (예: 1292)
        - str: 문자열 (예: "81.34", "채은영")
        - float 변환 가능 문자열: "81.34" → 81.34
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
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
    
    
    def test_get_student_info_invalid_student_id(self, dashboard_api):
        """
        네거티브 케이스: 존재하지 않는 student_id
        
        개념:
        - 404: 리소스를 찾을 수 없음
        - 존재하지 않는 학생 → 404 응답 예상
        """
        response = dashboard_api.get_student_info(
            student_id=999999999,  # 존재하지 않는 ID
            classroom_id=CLASSROOM_ID
        )
        
        # 실제 서버 응답에 따라 조정 필요
        assert response.status_code in [400, 404, 409], f"예상: 400/404/409, 실제: {response.status_code}"
    
    
    def test_get_student_info_invalid_classroom_id(self, dashboard_api):
        """
        네거티브 케이스: 존재하지 않는 classroom_id
        
        개념:
        - UUID 형식은 맞지만 존재하지 않는 클래스룸
        - 422: 데이터 검증 실패
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id="00000000-0000-0000-0000-000000000000"  # 존재하지 않는 UUID
        )
        
        assert response.status_code in [400, 404, 422], f"예상: 400/404/422, 실제: {response.status_code}"
    
    
    def test_get_student_info_mismatched_ids(self, dashboard_api):
        """
        네거티브 케이스: 학생과 클래스룸이 연결되지 않음
        
        개념:
        - student_id는 존재하지만 해당 classroom에 속하지 않음
        - 403: 권한 없음 또는 404: 찾을 수 없음
        """
        response = dashboard_api.get_student_info(
            student_id=888888888,  # 다른 학생 ID
            classroom_id=CLASSROOM_ID
        )
        
        assert response.status_code in [400, 403, 404, 409], f"예상: 400/403/404/409, 실제: {response.status_code}"
        
    # ==================== 과목별 학습 현황 조회 API 테스트 ====================

class TestGetCourseProgressList:
    
    def test_get_course_progress_list_status_200(self, dashboard_api):
        """정상 케이스: 상태코드 200 반환"""
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        assert response.status_code == 200, f"예상: 200, 실제: {response.status_code}, 응답: {response.text}"
    
    
    def test_get_course_progress_list_required_fields(self, dashboard_api):
        """정상 케이스: 필수 필드 존재 확인"""
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        data = response.json()
        
        # 응답이 리스트인지 확인
        assert isinstance(data, list), "응답은 리스트여야 합니다"
        
        # 데이터가 있는지 확인
        assert len(data) > 0, "과목 목록이 비어있습니다"
        
        first_course = data[0]
        
        # ========== 최상위 필드 검증 ==========
        assert "course" in first_course, "course 필드가 없습니다"
        assert "learning_progress" in first_course, "learning_progress 필드가 없습니다"
        assert "test_score" in first_course, "test_score 필드가 없습니다"
        assert "practice_score" in first_course, "practice_score 필드가 없습니다"
        assert "submit_cnt" in first_course, "submit_cnt 필드가 없습니다"
        assert "test_completed_cnt" in first_course, "test_completed_cnt 필드가 없습니다"
        
        # ========== course 객체 내부 필드 검증 ==========
        course = first_course["course"]
        assert "id" in course, "course.id 필드가 없습니다"
        assert "title" in course, "course.title 필드가 없습니다"
        assert "course_type" in course, "course.course_type 필드가 없습니다"
        assert "logo_url" in course, "course.logo_url 필드가 없습니다"
        
        # ========== 타입 검증 ==========
        assert isinstance(course["id"], int), "course.id는 정수여야 합니다"
        assert isinstance(course["title"], str), "course.title은 문자열이어야 합니다"
        
        # 점수는 문자열 (숫자로 변환 가능)
        try:
            float(first_course["learning_progress"])
            float(first_course["test_score"])
            float(first_course["practice_score"])
        except ValueError as e:
            assert False, f"점수/진행률이 숫자로 변환 불가: {e}"
        
        # ========== 값 범위 검증 ==========
        progress = float(first_course["learning_progress"])
        assert 0 <= progress <= 100, f"학습 진행률은 0~100 사이여야 합니다: {progress}"
        
        test_score = float(first_course["test_score"])
        practice_score = float(first_course["practice_score"])
        assert 0 <= test_score <= 100, f"시험 점수는 0~100 사이여야 합니다: {test_score}"
        assert 0 <= practice_score <= 100, f"실습 점수는 0~100 사이여야 합니다: {practice_score}"
        
    def test_get_course_progress_list_data_types(self, dashboard_api):
        """정상 케이스: 데이터 타입 확인"""
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        data = response.json()
        first_course = data[0]
        
        # course는 딕셔너리
        assert isinstance(first_course["course"], dict), "course는 딕셔너리여야 합니다"
        
        # course 내부 필드 타입 검증
        course = first_course["course"]
        assert isinstance(course["id"], int), "course.id는 정수여야 합니다"
        assert isinstance(course["title"], str), "course.title은 문자열이어야 합니다"
        assert isinstance(course["course_type"], str), "course.course_type은 문자열이어야 합니다"
        
        # 점수/진행률은 문자열이지만 숫자로 변환 가능해야 함
        try:
            float(first_course["learning_progress"])
            float(first_course["test_score"])
            float(first_course["practice_score"])
        except ValueError as e:
            assert False, f"점수/진행률이 숫자로 변환 불가: {e}"
        
        # 카운트는 정수
        assert isinstance(first_course["submit_cnt"], int), "submit_cnt는 정수여야 합니다"
        assert isinstance(first_course["test_completed_cnt"], int), "test_completed_cnt는 정수여야 합니다"
        
    
    # ==================== AI 진단 ====================
    
    def test_get_course_progress_list_invalid_student_id(self, dashboard_api):
        """네거티브 케이스: 존재하지 않는 student_id"""
        response = dashboard_api.get_course_progress_list(
            student_id=999999999,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        # 에러 또는 빈 배열
        if response.status_code != 200:
            assert response.status_code in [400, 404], f"예상: 400/404, 실제: {response.status_code}"
        else:
            data = response.json()
            assert len(data) == 0, "존재하지 않는 학생의 데이터가 반환되었습니다"
    
    
    def test_get_course_progress_list_negative_offset(self, dashboard_api):
        """네거티브 케이스: 음수 offset"""
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=-1,
            count=5
        )
        
        assert response.status_code in [400, 422], f"예상: 400/422, 실제: {response.status_code}"
    
    
    def test_get_course_progress_list_zero_count(self, dashboard_api):
        """네거티브 케이스: count=0"""
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=0
        )
        
        assert response.status_code in [400, 422], f"예상: 400/422, 실제: {response.status_code}"
        
    # =================== AI 진단 ====================
class TestGetDiagnosis:
    
    def test_get_diagnosis_full_flow(self, dashboard_api):
        """정상 케이스: 전체 플로우"""
        # 1단계: task_id 가져오기
        diagnosis_response = dashboard_api.get_diagnosis(
            classroom_id=CLASSROOM_ID,
            account_id=STUDENT_ID
        )
        
        print(f"\n[DEBUG] 1단계 응답:")
        print(f"  상태: {diagnosis_response.status_code}")
        print(f"  본문: {diagnosis_response.text}")
        
        assert diagnosis_response.status_code == 200, f"1단계 실패: {diagnosis_response.status_code}, {diagnosis_response.text}"
        
        json_data = diagnosis_response.json()
        assert json_data is not None, "응답이 None입니다"
        assert "task_id" in json_data, \
            f"task_id가 응답에 없습니다. 실제 키: {list(json_data.keys())}"
        
        task_id = json_data["task_id"]
        print(f"  task_id: {task_id}")
        
        # 작업이 완료될 때까지 반복 확인
        max_attempts = 30  # 최대 30번 시도
        attempt = 0
        
        while attempt < max_attempts:
            attempt += 1
            print(f"\n[DEBUG] {attempt}번째 시도 (최대 {max_attempts}번)")
            
            # 2단계: 진단 결과 조회
            task_response = dashboard_api.get_task_result(task_id=task_id)
            
            print(f"  상태: {task_response.status_code}")
            print(f"  본문: {task_response.text[:200]}...")
            
            assert task_response.status_code == 200, f"결과 조회 실패: {task_response.status_code}"
            
            result = task_response.json()
            
            # 작업 완료 확인
            if result.get("done") == True:
                print("  작업 완료!")
                break
            else:
                print(f" 작업 진행 중... (done: {result.get('done')})")
                time.sleep(2)  # 2초 대기 후 재시도
        else:
            # while 루프가 break 없이 끝난 경우
            pytest.fail(f"작업이 {max_attempts * 2}초 안에 완료되지 않았습니다")
        
        # ========== 개념: data가 None이 아닌지 확인 ==========
        data = result.get("data")
        assert data is not None, f"data가 여전히 None입니다. 전체 응답: {result}"
        
        # 내용 검증
        diagnosis = data["diagnosis"]
        
        assert diagnosis.strip(), "diagnosis가 비어있습니다"
        assert len(diagnosis.strip()) >= 10, f"diagnosis가 너무 짧습니다: '{diagnosis}'"
        
        print(f"\n✅ 진단 결과 (길이: {len(diagnosis)}):")
        print(f"  {diagnosis[:100]}...")  # 처음 100자만 출력
        
    def test_get_diagnosis_invalid_classroom_id(self, dashboard_api):
        """네거티브 케이스: 존재하지 않는 classroom_id"""
        # 개념: 잘못된 클래스룸 ID로 요청 시 에러 반환 확인
        response = dashboard_api.get_diagnosis(
            classroom_id="00000000-0000-0000-0000-000000000000",
            account_id=STUDENT_ID
        )
        
        assert response.status_code in [400, 404, 409], f"예상: 400/404/409, 실제: {response.status_code}"
    
    
    def test_get_diagnosis_invalid_account_id(self, dashboard_api):
        """네거티브 케이스: 존재하지 않는 account_id"""
        # 개념: 잘못된 학생 ID로 요청 시 에러 반환 확인
        response = dashboard_api.get_diagnosis(
            classroom_id=CLASSROOM_ID,
            account_id=999999999
        )
        
        assert response.status_code in [400, 404, 409], f"예상: 400/404/409, 실제: {response.status_code}"
    
    
    def test_get_task_result_invalid_task_id(self, dashboard_api):
        """네거티브 케이스: 존재하지 않는 task_id"""
        # 개념: 잘못된 작업 ID로 결과 조회 시 에러 반환 확인
        response = dashboard_api.get_task_result(
            task_id="invalid-task-id-12345"
        )
        
        assert response.status_code in [400, 404, 409], f"예상: 400/404/409, 실제: {response.status_code}"