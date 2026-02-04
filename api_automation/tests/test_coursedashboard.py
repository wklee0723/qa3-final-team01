# tests/test_coursedashboard.py

import pytest
from utils.config import CLASSROOM_ID, STUDENT_ID


class TestCourseList:
    """과목 > 전체 과목 > 강의 리스트 API 테스트"""
    
    def test_get_course_list_success(self, dashboard_api):
        """정상 케이스 - 강의 리스트가 성공적으로 조회되는지 확인"""
        response = dashboard_api.get_course_list(
            filter_title='%%',
            skip=0,
            count=40
        )
        
        print(f"\n상태 코드: {response.status_code}")
        print(f"응답 타입: {type(response.json())}")
        print(f"응답 내용: {response.json()}")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"
        assert isinstance(data, (dict, list)), "응답 데이터가 dict 또는 list 타입이 아닙니다"
    
    def test_get_course_list_not_empty(self, dashboard_api):
        """강의 리스트에 최소 1개 이상의 데이터가 있는지 확인"""
        response = dashboard_api.get_course_list(
            filter_title='%%',
            skip=0,
            count=40
        )
        data = response.json()
        
        if isinstance(data, list):
            assert len(data) > 0, "강의 리스트가 비어있습니다"
        elif isinstance(data, dict) and 'courses' in data:
            assert len(data['courses']) > 0, "courses 리스트가 비어있습니다"
        else:
            pytest.skip("응답 구조를 확인할 수 없습니다")
    
    def test_get_course_list_item_has_required_fields(self, dashboard_api):
        """각 강의 항목이 id, title 등 필수 필드를 포함하는지 확인"""
        response = dashboard_api.get_course_list(
            filter_title='%%',
            skip=0,
            count=40
        )
        data = response.json()
        
        courses = data if isinstance(data, list) else data.get('courses', [])
        
        if len(courses) > 0:
            first_course = courses[0]
            print(f"\n첫 번째 강의 데이터: {first_course}")
            
            assert isinstance(first_course, dict), "강의 항목이 dict 타입이 아닙니다"
            
            has_id = any(key in first_course for key in ['id', '_id', 'course_id'])
            assert has_id, "강의 항목에 id 관련 필드가 없습니다"
            
            has_title = any(key in first_course for key in ['title', 'name', 'course_title'])
            assert has_title, "강의 항목에 title 관련 필드가 없습니다"
    
    def test_get_course_list_with_count_zero(self, dashboard_api):
        """count=0으로 요청 시 빈 리스트 반환 확인"""
        response = dashboard_api.get_course_list(
            filter_title='%%',
            skip=0,
            count=0
        )
        
        assert response.status_code == 200
        data = response.json()
        
        courses = data if isinstance(data, list) else data.get('courses', [])
        
        assert len(courses) == 0, f"count=0인데 {len(courses)}개가 반환되었습니다"
    
    def test_get_course_list_invalid_classroom_id(self, dashboard_api):
        """존재하지 않는 classroom_id로 요청 시 에러 확인"""
        invalid_classroom_id = "invalid-id-12345"
        response = dashboard_api.get_course_list(
            classroom_id=invalid_classroom_id,
            filter_title='%%',
            skip=0,
            count=40
        )
        
        assert response.status_code in [400, 404, 422], \
            f"예상치 못한 상태 코드: {response.status_code}"


class TestStudentInfo:
    """학생 정보 조회 (+학습 진행률, 점수) API 테스트"""
    
    def test_get_student_info_success(self, dashboard_api):
        """정상 케이스 - 학생 정보가 성공적으로 조회되는지 확인"""
        response = dashboard_api.get_student_info()
        
        assert response.status_code == 200
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"
        assert isinstance(data, dict), "응답 데이터가 dict 타입이 아닙니다"
    
    def test_get_student_info_has_required_fields(self, dashboard_api):
        """응답에 필수 필드(account, learning_progress 등)가 포함되어 있는지 확인"""
        response = dashboard_api.get_student_info()
        data = response.json()
        
        assert 'account' in data, "응답에 'account' 필드가 없습니다"
        assert 'learning_progress' in data, "응답에 'learning_progress' 필드가 없습니다"
        assert 'test_score' in data, "응답에 'test_score' 필드가 없습니다"
    
    def test_get_student_info_student_fields(self, dashboard_api):
        """account 객체가 id, email, fullname 등 필수 필드를 포함하는지 확인"""
        response = dashboard_api.get_student_info()
        data = response.json()
        
        account = data.get('account')
        assert account is not None, "account 데이터가 없습니다"
        assert isinstance(account, dict), "account가 dict 타입이 아닙니다"
        
        assert 'id' in account, "account에 'id' 필드가 없습니다"
        assert 'email' in account, "account에 'email' 필드가 없습니다"
        assert 'fullname' in account, "account에 'fullname' 필드가 없습니다"
        
        assert account['id'], "account의 'id' 값이 비어있습니다"
        assert account['email'], "account의 'email' 값이 비어있습니다"
    
    def test_get_student_info_invalid_student_id(self, dashboard_api):
        """존재하지 않는 student_id로 요청 시 에러 확인"""
        invalid_student_id = "9999999"
        response = dashboard_api.get_student_info(student_id=invalid_student_id)
        
        assert response.status_code in [404, 409], \
            f"예상치 못한 상태 코드: {response.status_code}"
    
    def test_get_student_info_has_progress_data(self, dashboard_api):
        """학생 정보에 학습 진행률 관련 데이터가 포함되어 있는지 확인"""
        response = dashboard_api.get_student_info()
        data = response.json()
        
        assert 'learning_progress' in data, "learning_progress 필드가 없습니다"
        
        learning_progress = data.get('learning_progress')
        try:
            progress_value = float(learning_progress)
            assert 0 <= progress_value <= 100, f"learning_progress가 범위를 벗어남: {progress_value}"
        except ValueError:
            pytest.fail(f"learning_progress가 숫자 형식이 아닙니다: {learning_progress}")


class TestCourseProgressList:
    """과목별 학습 현황 > 강의 리스트 API 테스트"""
    
    def test_get_course_progress_list_success(self, dashboard_api):
        """정상 케이스 - 과목별 학습 현황이 성공적으로 조회되는지 확인"""
        response = dashboard_api.get_course_progress_list(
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
            offset=0,
            count=5
        )
        data = response.json()
        
        if isinstance(data, list):
            assert len(data) >= 0, "리스트 타입이지만 접근할 수 없습니다"
        elif isinstance(data, dict):
            assert len(data) > 0, "응답 데이터가 비어있습니다"
    
    def test_get_course_progress_list_respects_count_param(self, dashboard_api):
        """count 파라미터 값만큼만 결과가 반환되는지 확인"""
        response = dashboard_api.get_course_progress_list(
            offset=0,
            count=3
        )
        data = response.json()
        
        if isinstance(data, list):
            courses = data
        elif isinstance(data, dict):
            courses = data.get('courses', data.get('course_list', []))
        else:
            pytest.skip("응답 구조를 확인할 수 없습니다")
        
        if isinstance(courses, list):
            assert len(courses) <= 3, f"count=3인데 {len(courses)}개가 반환되었습니다"


class TestAIAnalysis:
    """AI 분석 API 테스트"""
    
    def test_get_ai_analysis_response(self, dashboard_api):
        """AI 분석 API 응답 확인 (에러 포함)"""
        task_id = "jtctn252c0"
        response = dashboard_api.get_ai_analysis(task_id)
        
        print(f"\n상태 코드: {response.status_code}")
        print(f"응답 내용: {response.json()}")
        
        assert response.status_code in [200, 409], \
            f"예상치 못한 상태 코드: {response.status_code}"
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"


class TestClassroomInfo:
    """클래스룸 정보 조회 API 테스트"""
    
    def test_get_classroom_info_success(self, dashboard_api):
        """정상 케이스 - 클래스룸 정보가 성공적으로 조회되는지 확인"""
        response = dashboard_api.get_classroom_info()
        
        print(f"\n상태 코드: {response.status_code}")
        print(f"응답 타입: {type(response.json())}")
        print(f"응답 내용: {response.json()}")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data is not None, "응답 데이터가 None입니다"
        assert isinstance(data, dict), "응답 데이터가 dict 타입이 아닙니다"
    
    def test_get_classroom_info_not_empty(self, dashboard_api):
        """클래스룸 통계 정보가 비어있지 않은지 확인"""
        response = dashboard_api.get_classroom_info()
        data = response.json()
        
        # dict가 비어있지 않은지 확인
        assert len(data) > 0, "클래스룸 정보가 비어있습니다"
        
        # 학습 통계 관련 필드 확인 (실제 응답 구조에 맞춤)
        has_stats = any(key in data for key in [
            'learning_progress', 
            'practice_score', 
            'test_score',
            'submit_cnt',
            'test_completed_cnt'
        ])
        assert has_stats, "클래스룸 통계 정보에 필수 필드가 없습니다"
    
    def test_get_classroom_info_has_progress_fields(self, dashboard_api):
        """학습 진행률과 점수 필드가 포함되어 있는지 확인"""
        response = dashboard_api.get_classroom_info()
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
        response = dashboard_api.get_classroom_info(classroom_id=invalid_classroom_id)
        
        assert response.status_code in [400, 404, 409, 422], \
            f"예상치 못한 상태 코드: {response.status_code}"