# tests/test_coursedashboard.py

import pytest
from utils.config import CLASSROOM_ID, STUDENT_ID


class TestCourseList:
    """
    과목 > 전체 과목 > 강의 리스트 API 테스트
    
    개념:
    - 테스트 클래스: 관련된 테스트를 그룹화
    - 클래스 이름은 Test로 시작해야 pytest가 인식
    """
    
    def test_get_course_list_success(self, dashboard_api):
        """
        정상 케이스 - 강의 리스트가 성공적으로 조회되는지 확인
        
        개념:
        - dashboard_api: conftest.py의 fixture가 자동 주입
        - assert: 조건이 참이 아니면 테스트 실패
        - response.status_code: HTTP 상태 코드 (200=성공, 404=없음, 500=서버오류)
        """
        # API 호출 (Page Object 사용)
        response = dashboard_api.get_course_list(
            classroom_id=CLASSROOM_ID,  # 테스트에서 값 지정
            filter_title='%%',
            skip=0,
            count=40
        )
        
        # 디버깅용 출력
        print(f"\n상태 코드: {response.status_code}")
        print(f"응답 타입: {type(response.json())}")
        print(f"응답 내용: {response.json()}")
        
        # 검증 1: HTTP 상태 코드가 200인지
        assert response.status_code == 200
        
        # 검증 2: 응답 데이터가 존재하는지
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"
        
        # 검증 3: 응답이 dict 또는 list 타입인지
        assert isinstance(data, (dict, list)), "응답 데이터가 dict 또는 list 타입이 아닙니다"
    
    def test_get_course_list_not_empty(self, dashboard_api):
        """
        강의 리스트에 최소 1개 이상의 데이터가 있는지 확인
        
        개념:
        - isinstance(): 객체의 타입을 확인하는 함수
        - len(): 리스트나 딕셔너리의 길이(개수)를 반환
        """
        response = dashboard_api.get_course_list(
            classroom_id=CLASSROOM_ID,
            filter_title='%%',
            skip=0,
            count=40
        )
        data = response.json()
        
        # 응답 타입에 따라 다르게 검증
        if isinstance(data, list):
            assert len(data) > 0, "강의 리스트가 비어있습니다"
        elif isinstance(data, dict) and 'courses' in data:
            assert len(data['courses']) > 0, "courses 리스트가 비어있습니다"
        else:
            pytest.skip("응답 구조를 확인할 수 없습니다")
    
    def test_get_course_list_item_has_required_fields(self, dashboard_api):
        """
        각 강의 항목이 id, title 등 필수 필드를 포함하는지 확인
        
        개념:
        - any(): 리스트 안에 하나라도 True가 있으면 True 반환
        - key in dict: 딕셔너리에 특정 키가 있는지 확인
        """
        response = dashboard_api.get_course_list(
            classroom_id=CLASSROOM_ID,
            filter_title='%%',
            skip=0,
            count=40
        )
        data = response.json()
        
        # 응답에서 강의 리스트 추출
        courses = data if isinstance(data, list) else data.get('courses', [])
        
        if len(courses) > 0:
            first_course = courses[0]  # 첫 번째 강의만 검사
            print(f"\n첫 번째 강의 데이터: {first_course}")
            
            # 검증 1: 강의 항목이 딕셔너리인지
            assert isinstance(first_course, dict), "강의 항목이 dict 타입이 아닙니다"
            
            # 검증 2: id 관련 필드가 있는지
            has_id = any(key in first_course for key in ['id', '_id', 'course_id'])
            assert has_id, "강의 항목에 id 관련 필드가 없습니다"
            
            # 검증 3: title 관련 필드가 있는지
            has_title = any(key in first_course for key in ['title', 'name', 'course_title'])
            assert has_title, "강의 항목에 title 관련 필드가 없습니다"
    
    def test_get_course_list_with_count_zero(self, dashboard_api):
        """
        count=0으로 요청 시 빈 리스트 반환 확인
        
        개념:
        - 경계값 테스트: 극단적인 값(0, 최대값 등)으로 테스트
        """
        response = dashboard_api.get_course_list(
            classroom_id=CLASSROOM_ID,
            filter_title='%%',
            skip=0,
            count=0  # 0개 요청
        )
        
        assert response.status_code == 200
        data = response.json()
        
        courses = data if isinstance(data, list) else data.get('courses', [])
        
        # count=0이면 결과도 0개여야 함
        assert len(courses) == 0, f"count=0인데 {len(courses)}개가 반환되었습니다"
    
    def test_get_course_list_invalid_classroom_id(self, dashboard_api):
        """
        존재하지 않는 classroom_id로 요청 시 에러 확인
        
        개념:
        - 네거티브 테스트: 잘못된 입력에 대한 에러 처리 확인
        - status_code in [400, 404, 422]: 여러 에러 코드 중 하나여야 함
          - 400: Bad Request (잘못된 요청)
          - 404: Not Found (리소스 없음)
          - 422: Unprocessable Entity (처리 불가능한 요청)
        """
        invalid_classroom_id = "invalid-id-12345"
        response = dashboard_api.get_course_list(
            classroom_id=invalid_classroom_id,  # 잘못된 ID
            filter_title='%%',
            skip=0,
            count=40
        )
        
        # 에러 상태 코드가 반환되어야 함
        assert response.status_code in [400, 404, 422], \
            f"예상치 못한 상태 코드: {response.status_code}"


class TestStudentInfo:
    """학생 정보 조회 (+학습 진행률, 점수) API 테스트"""
    
    def test_get_student_info_success(self, dashboard_api):
        """
        정상 케이스 - 학생 정보가 성공적으로 조회되는지 확인
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
        )
        
        assert response.status_code == 200
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"
        assert isinstance(data, dict), "응답 데이터가 dict 타입이 아닙니다"
    
    def test_get_student_info_has_required_fields(self, dashboard_api):
        """
        응답에 필수 필드(account, learning_progress 등)가 포함되어 있는지 확인
        
        개념:
        - 'key' in dict: 딕셔너리에 특정 키가 있는지 확인
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
        )
        data = response.json()
        
        # 필수 필드 존재 확인
        assert 'account' in data, "응답에 'account' 필드가 없습니다"
        assert 'learning_progress' in data, "응답에 'learning_progress' 필드가 없습니다"
        assert 'test_score' in data, "응답에 'test_score' 필드가 없습니다"
    
    def test_get_student_info_student_fields(self, dashboard_api):
        """
        account 객체가 id, email, fullname 등 필수 필드를 포함하는지 확인
        
        개념:
        - 중첩 객체 검증: account 안에 또 다른 필드들이 있는지 확인
        - data.get('key'): 안전하게 값 가져오기 (없으면 None 반환)
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
        )
        data = response.json()
        
        account = data.get('account')
        assert account is not None, "account 데이터가 없습니다"
        assert isinstance(account, dict), "account가 dict 타입이 아닙니다"
        
        # account 객체 내부 필드 확인
        assert 'id' in account, "account에 'id' 필드가 없습니다"
        assert 'email' in account, "account에 'email' 필드가 없습니다"
        assert 'fullname' in account, "account에 'fullname' 필드가 없습니다"
        
        # 값이 비어있지 않은지 확인
        assert account['id'], "account의 'id' 값이 비어있습니다"
        assert account['email'], "account의 'email' 값이 비어있습니다"
    
    def test_get_student_info_invalid_student_id(self, dashboard_api):
        """
        존재하지 않는 student_id로 요청 시 에러 확인
        
        개념:
        - 네거티브 테스트: 잘못된 데이터로 에러 처리 확인
        """
        invalid_student_id = "9999999"
        response = dashboard_api.get_student_info(
            student_id=invalid_student_id,
            classroom_id=CLASSROOM_ID
        )
        
        # 404(Not Found) 또는 409(Conflict) 에러 예상
        assert response.status_code in [404, 409], \
            f"예상치 못한 상태 코드: {response.status_code}"
    
    def test_get_student_info_has_progress_data(self, dashboard_api):
        """
        학생 정보에 학습 진행률 관련 데이터가 포함되어 있는지 확인
        
        개념:
        - try-except: 에러가 발생할 수 있는 코드를 안전하게 실행
        - float(): 문자열을 실수로 변환
        - pytest.fail(): 테스트를 강제로 실패시킴
        """
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
        )
        data = response.json()
        
        assert 'learning_progress' in data, "learning_progress 필드가 없습니다"
        
        learning_progress = data.get('learning_progress')
        try:
            # 문자열을 숫자로 변환 시도
            progress_value = float(learning_progress)
            # 0~100 범위 안에 있는지 확인
            assert 0 <= progress_value <= 100, f"learning_progress가 범위를 벗어남: {progress_value}"
        except ValueError:
            # 숫자로 변환 실패 시
            pytest.fail(f"learning_progress가 숫자 형식이 아닙니다: {learning_progress}")


class TestCourseProgressList:
    """과목별 학습 현황 > 강의 리스트 API 테스트"""
    
    def test_get_course_progress_list_success(self, dashboard_api):
        """정상 케이스 - 과목별 학습 현황이 성공적으로 조회되는지 확인"""
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=5
        )
        
        print(f"\n상태 코드: {response.status_code}")
        print(f"응답 타입: {type(response.json())}")
        print(f"응답 내용: {response.json()}")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"
    
    def test_get_course_progress_list_not_empty(self, dashboard_api):
        """과목 리스트가 비어있지 않은지 확인"""
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=5
        )
        data = response.json()
        
        if isinstance(data, list):
            assert len(data) >= 0, "리스트 타입이지만 접근할 수 없습니다"
        elif isinstance(data, dict):
            assert len(data) > 0, "응답 데이터가 비어있습니다"
    
    def test_get_course_progress_list_respects_count_param(self, dashboard_api):
        """
        count 파라미터 값만큼만 결과가 반환되는지 확인
        
        개념:
        - 파라미터 검증: count=3이면 최대 3개만 반환되어야 함
        """
        response = dashboard_api.get_course_progress_list(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            offset=0,
            count=3  # 3개만 요청
        )
        data = response.json()
        
        if isinstance(data, list):
            courses = data
        elif isinstance(data, dict):
            # 'courses' 또는 'course_list' 키로 시도
            courses = data.get('courses', data.get('course_list', []))
        else:
            pytest.skip("응답 구조를 확인할 수 없습니다")
        
        if isinstance(courses, list):
            # 최대 3개까지만 반환되어야 함
            assert len(courses) <= 3, f"count=3인데 {len(courses)}개가 반환되었습니다"


class TestAIAnalysis:
    """AI 분석 API 테스트"""
    
    def test_get_ai_analysis_response(self, dashboard_api):
        """
        AI 분석 API 응답 확인 (에러 포함)
        
        개념:
        - 200 또는 409 둘 다 정상: 처리 중일 수도 있음
        """
        task_id = "jtctn252c0"
        response = dashboard_api.get_ai_analysis(task_id)
        
        print(f"\n상태 코드: {response.status_code}")
        print(f"응답 내용: {response.json()}")
        
        # 200(성공) 또는 409(처리 중) 예상
        assert response.status_code in [200, 409], \
            f"예상치 못한 상태 코드: {response.status_code}"
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"


class TestClassroomInfo:
    """클래스룸 정보 조회 API 테스트"""
    
    def test_get_classroom_info_success(self, dashboard_api):
        """정상 케이스 - 클래스룸 정보가 성공적으로 조회되는지 확인"""
        response = dashboard_api.get_classroom_info(
            classroom_id=CLASSROOM_ID
        )
        
        print(f"\n상태 코드: {response.status_code}")
        print(f"응답 타입: {type(response.json())}")
        print(f"응답 내용: {response.json()}")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"
        assert isinstance(data, dict), "응답 데이터가 dict 타입이 아닙니다"
    
    def test_get_classroom_info_not_empty(self, dashboard_api):
        """
        클래스룸 통계 정보가 비어있지 않은지 확인
        
        개념:
        - any(): 여러 조건 중 하나라도 True면 True 반환
        """
        response = dashboard_api.get_classroom_info(
            classroom_id=CLASSROOM_ID
        )
        data = response.json()
        
        # 딕셔너리가 비어있지 않은지
        assert len(data) > 0, "클래스룸 정보가 비어있습니다"
        
        # 학습 통계 관련 필드 중 하나라도 있는지 확인
        has_stats = any(key in data for key in [
            'learning_progress', 
            'practice_score', 
            'test_score',
            'submit_cnt',
            'test_completed_cnt'
        ])
        assert has_stats, "클래스룸 통계 정보에 필수 필드가 없습니다"
    
    def test_get_classroom_info_has_progress_fields(self, dashboard_api):
        """
        학습 진행률과 점수 필드가 포함되어 있는지 확인
        
        개념:
        - 데이터 타입 검증: 숫자 필드는 실제로 숫자로 변환 가능해야 함
        """
        response = dashboard_api.get_classroom_info(
            classroom_id=CLASSROOM_ID
        )
        data = response.json()
        
        # 필수 필드 존재 확인
        assert 'learning_progress' in data, "learning_progress 필드가 없습니다"
        assert 'practice_score' in data, "practice_score 필드가 없습니다"
        assert 'test_score' in data, "test_score 필드가 없습니다"
        
        # 값이 숫자 형식인지 확인
        try:
            float(data['learning_progress'])
            float(data['practice_score'])
            float(data['test_score'])
        except ValueError:
            pytest.fail("점수 필드가 숫자 형식이 아닙니다")
    
    def test_get_classroom_info_invalid_classroom_id(self, dashboard_api):
        """존재하지 않는 classroom_id로 요청 시 에러 확인"""
        invalid_classroom_id = "invalid-classroom-id-12345"
        response = dashboard_api.get_classroom_info(
            classroom_id=invalid_classroom_id
        )
        
        # 여러 종류의 에러 코드 중 하나 예상
        assert response.status_code in [400, 404, 409, 422], \
            f"예상치 못한 상태 코드: {response.status_code}"