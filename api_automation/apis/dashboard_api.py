# 학습 대시보드 페이지 API 호출 담당 페이지 ( 객체)

from itertools import count
from unittest import skip
from utils.api_client import ApiClient
from utils.config import BASE_CLASSROOM_URL, BASE_DASHBOARD_URL, BASE_REST_URL


class DashboardApi:
    """
    Dashboard API 호출 메서드를 제공하는 Page Object
    """
    
    def __init__(self, api_client: ApiClient):
        """
        DashboardApi 초기화
    
        - api_client: HTTP 요청을 보내는 클라이언트 객체
        - self.client: 이 클래스 안에서 api_client를 사용하기 위해 저장
        """
        self.client = api_client
    
    
# =================== 과목 > 강의 목록 조회 ====================
    def get_course_lectures(self, classroom_id, filter_title, skip, count):
        """
        과목 > 전체 과목 > 강의 목록 조회
        
        Args:
            classroom_id (str): 클래스룸 ID
            filter_title (str): 강의 제목 필터 ("%%"는 모든 강의)
            skip (int): 건너뛸 강의 수 (기본값: 0)
            count (int): 가져올 강의 수 (기본값: 40)
        
        Returns:
            Response: HTTP 응답 객체
        """
        endpoint = f"/classroom/{classroom_id}/course"
        url = f"{BASE_CLASSROOM_URL}{endpoint}"
        
        params = {
            'filter_title': filter_title,
            'skip': skip,
            'count': count
        }
        
        return self.client.session.get(url, params=params)
    
# ==================== 학습자 정보 조회 ====================

    def get_student_info(self, student_id, classroom_id):
        """
        학생의 정보, 학습 진행률, 점수를 조회하는 API 호출
        
        Args:
            student_id (str): 학생 ID
            classroom_id (str): 클래스룸 ID
        
        Returns:
            Response: HTTP 응답 객체
        """
        endpoint = f"/student/{student_id}"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        params = {
            'classroom_id': classroom_id
        }
        
        return self.client.session.get(url, params=params)
    
    # ==================== 과목별 학습 현황 조회 ====================
    def get_course_progress_list(self, student_id, classroom_id, offset, count):
        """
        학생의 과목별 학습 현황을 조회하는 API 호출

        """
        endpoint = f"/student/{student_id}/course"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        params = {
            'classroom_id': classroom_id,
            'offset': offset,
            'count': count
        }
        
        return self.client.session.get(url, params=params)


# ==================== 학생별 강의 학습 현황 조회 ====================
    def get_student_lecture_progress(self, student_id, classroom_id, course_id, 
                                    filter_parent_lecture_id=None, offset=0, count=40):
        """
        학습 대시보드 > 특정 학생의 강의별 학습 현황 조회
        (진도율, 실습 점수, 페이지별 점수 등)
        
        Returns:
            Response: 학생의 강의별 학습 현황(진도율, 점수, page_score 등)이 포함된 HTTP 응답 객체
        """
        endpoint = f"/student/{student_id}/lecture"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        params = {
            'classroom_id': classroom_id,
            'course_id': course_id,
            'filter_parent_lecture_id': filter_parent_lecture_id,
            'offset': offset,
            'count': count,
            'elice_course_id': course_id
        }
        
        response = self.client.session.get(url, params=params)
        return response


    # ==================== 강의 상세 정보 조회 ====================
    def get_lecture_details(self, classroom_id, course_id, 
                        filter_parent_lecture_id=None, offset=0, count=40):
        """
        학습 대시보드 > 강의 클릭 시 강의 상세 정보 조회
        (강의 소제목 목록, 점수 등)

        Returns:
            Response: 강의 상세 정보(소제목, 점수 등)가 포함된 HTTP 응답 객체

        """
        endpoint = "/lecture"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        params = {
            'classroom_id': classroom_id,
            'course_id': course_id,
            'filter_parent_lecture_id': filter_parent_lecture_id,
            'offset': offset,
            'count': count,
            'elice_course_id': course_id 
        }
        
        return self.client.session.get(url, params=params)