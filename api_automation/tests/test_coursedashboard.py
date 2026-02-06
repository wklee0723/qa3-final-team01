# 학습 대시보드 페이지 API 테스트 파일

from utils.config import CLASSROOM_ID, STUDENT_ID


"""
상태코드 200 테스트
"""


class TestDashboardApi:
    """
    DashboardApi 테스트 클래스
    
    """
    
    # =================== 과목 > 강의 목록 조회 테스트 ====================
    def test_get_course_lectures_returns_200(self, dashboard_api):
        """
        get_course_lectures API가 200 상태코드를 반환하는지 테스트

        """
        classroom_id = CLASSROOM_ID
        filter_title = "%%" 
        skip = 0  
        count = 40  

        response = dashboard_api.get_course_lectures(
            classroom_id=classroom_id,
            filter_title=filter_title,
            skip=skip,
            count=count
        )
        
        assert response.status_code == 200, \
            f"예상: 200, 실제: {response.status_code}, 응답: {response.text}"
    
        data = response.json()
        assert isinstance(data, list), "응답은 리스트여야 합니다"
        assert len(data) > 0, "강의 목록이 비어있습니다"
        first_lecture = data[0]
        assert "course_id" in first_lecture, "course_id 필드가 없습니다"
        assert "classroom_course_status" in first_lecture, \
        "classroom_course_status 필드가 없습니다"
        assert "classroom_course_progress_data" in first_lecture, \
            "classroom_course_progress_data 필드가 없습니다"
        
        # 데이터 타입 확인
        assert isinstance(first_lecture["course_id"], int), \
            "course_id는 정수(int)여야 합니다"
        assert isinstance(first_lecture["classroom_course_status"], str), \
            "classroom_course_status는 문자열(str)이어야 합니다"
        
        # 진행 상황 데이터 확인
        progress_data = first_lecture["classroom_course_progress_data"]
        assert "progress" in progress_data, "progress 필드가 없습니다"
        assert "completed_material_cnt" in progress_data, \
            "completed_material_cnt 필드가 없습니다"
        assert "total_material_cnt" in progress_data, \
            "total_material_cnt 필드가 없습니다"
        
        # 진행률이 0~100 사이인지 확인
        assert 0 <= progress_data["progress"] <= 100, \
            "진행률은 0에서 100 사이여야 합니다"
        
    # ==================== 학습자 정보 조회 테스트 ====================
    def test_get_student_info_returns_200(self, dashboard_api):
        """
        get_student_info API가 200 상태코드를 반환하는지 테스트

        """
        
        response = dashboard_api.get_student_info(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID
        )
        
        assert response.status_code == 200, \
            f"학생 정보 조회 실패 - 상태코드: {response.status_code}"
    
    
    # ==================== 과목별 학습 현황 조회 테스트 ====================
    def test_get_course_progress_list_returns_200(self, dashboard_api):
        """
        get_course_progress_list API가 200 상태코드를 반환하는지 테스트
        
        """
        student_id = STUDENT_ID
        classroom_id = CLASSROOM_ID
        offset = 0 
        count = 20  

        response = dashboard_api.get_course_progress_list(
            student_id=student_id,
            classroom_id=classroom_id,
            offset=offset,
            count=count
        )
        
        assert response.status_code == 200, \
            f"과목별 학습 현황 조회 실패 - 상태코드: {response.status_code}"
    
    
    # ==================== 학생별 강의 학습 현황 조회 테스트 ====================
    def test_get_student_lecture_progress_returns_200(self, dashboard_api):
        """
        get_student_lecture_progress API가 200 상태코드를 반환하는지 테스트

        """
        course_id = "759074"
        filter_parent_lecture_id = None 
        offset = 0
        count = 40
        
        response = dashboard_api.get_student_lecture_progress(
            student_id=STUDENT_ID,
            classroom_id=CLASSROOM_ID,
            course_id=course_id,
            filter_parent_lecture_id=filter_parent_lecture_id,
            offset=offset,
            count=count
        )
        
        # Then: 상태코드 200 검증
        assert response.status_code == 200, \
            f"강의 학습 현황 조회 실패 - 상태코드: {response.status_code}"
    
    
    # ==================== 강의 상세 정보 조회 테스트 ====================
    def test_get_lecture_details_returns_200(self, dashboard_api):
        """
        get_lecture_details API가 200 상태코드를 반환하는지 테스트

        """
        course_id = "762843"
        filter_parent_lecture_id = None  # 모든 강의의 상세 정보 조회
        offset = 0
        count = 40
        
        # When: 강의 상세 정보 조회 API 호출
        response = dashboard_api.get_lecture_details(
            classroom_id=CLASSROOM_ID,
            course_id=course_id,
            filter_parent_lecture_id=filter_parent_lecture_id,
            offset=offset,
            count=count
        )
        
        # Then: 상태코드 200 검증
        assert response.status_code == 200, \
            f"강의 상세 정보 조회 실패 - 상태코드: {response.status_code}"