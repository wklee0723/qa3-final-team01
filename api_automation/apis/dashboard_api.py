# apis/dashboard_api.py

from utils.api_client import ApiClient
from utils.config import BASE_CLASSROOM_URL, BASE_DASHBOARD_URL


class DashboardApi:
    """
    Dashboard API 호출 메서드를 제공하는 Page Object
    
    개념:
    - Page Object Model(POM): API 호출 로직과 테스트 로직을 분리
    - 이 클래스는 "어떻게 API를 호출하는가"만 담당
    - 테스트 검증 로직은 test 파일에서 처리
    """
    
    def __init__(self, api_client: ApiClient):
        """
        DashboardApi 초기화
        
        개념:
        - __init__: 클래스가 생성될 때 자동으로 실행되는 특수 메서드 (생성자)
        - api_client: HTTP 요청을 보내는 클라이언트 객체
        - self.client: 이 클래스 안에서 api_client를 사용하기 위해 저장
        """
        self.client = api_client
    
    # ==================== 강의 리스트 조회 ====================
    def get_course_list(self, classroom_id, filter_title, skip, count):
        """
        클래스룸의 강의 리스트를 조회하는 API 호출
        
        개념:
        - endpoint: API의 구체적인 경로 (/classroom/{id}/course)
        - params: URL 뒤에 ?key=value 형태로 붙는 쿼리 파라미터
        - GET 요청: 데이터를 조회할 때 사용하는 HTTP 메서드
        
        Args:
            classroom_id (str): 클래스룸 ID
            filter_title (str): 강의 제목 필터 ("%%"는 모든 강의)
            skip (int): 건너뛸 개수 (페이지네이션)
            count (int): 가져올 개수
        
        Returns:
            Response: HTTP 응답 객체 (status_code, json() 등 포함)
        """
        endpoint = f"/classroom/{classroom_id}/course"
        url = f"{BASE_CLASSROOM_URL}{endpoint}"
        
        params = {
            'filter_title': filter_title,
            'skip': skip,
            'count': count
        }
        
        return self.client.session.get(url, params=params)
    
    # ==================== 학생 정보 조회 ====================
    def get_student_info(self, student_id, classroom_id):
        """
        학생의 정보, 학습 진행률, 점수를 조회하는 API 호출
        
        개념:
        - f-string: 문자열 안에 변수를 넣는 방법 (f"text {variable}")
        - params: 서버에 전달할 파라미터를 딕셔너리로 구성
        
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
        
        개념:
        - offset: skip과 비슷한 개념, API마다 용어가 다를 수 있음
        - 페이지네이션: 많은 데이터를 나눠서 가져오는 기법
        
        Args:
            student_id (str): 학생 ID
            classroom_id (str): 클래스룸 ID
            offset (int): 건너뛸 개수
            count (int): 가져올 개수
        
        Returns:
            Response: HTTP 응답 객체
        """
        endpoint = f"/student/{student_id}/course"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        params = {
            'classroom_id': classroom_id,
            'offset': offset,
            'count': count
        }
        
        return self.client.session.get(url, params=params)
    
    # ==================== AI 분석 조회 ====================
    def get_ai_analysis(self, task_id):
        """
        AI 분석 결과를 조회하는 API 호출
        
        개념:
        - task_id: 분석 작업의 고유 식별자
        - 파라미터 없는 GET 요청: URL만으로 데이터 조회
        
        Args:
            task_id (str): 작업 ID
        
        Returns:
            Response: HTTP 응답 객체
        """
        endpoint = f"/task/{task_id}"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        return self.client.session.get(url)
    
    # ==================== 클래스룸 정보 조회 ====================
    def get_classroom_info(self, classroom_id):
        """
        클래스룸의 상세 정보를 조회하는 API 호출
        
        개념:
        - 단순 조회 API: classroom_id만으로 정보 가져오기
        
        Args:
            classroom_id (str): 클래스룸 ID
        
        Returns:
            Response: HTTP 응답 객체
        """
        endpoint = f"/classroom/{classroom_id}"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        return self.client.session.get(url)