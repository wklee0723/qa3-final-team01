# apis/dashboard_api.py

from utils.api_client import ApiClient
from utils.config import BASE_CLASSROOM_URL, BASE_DASHBOARD_URL, CLASSROOM_ID, STUDENT_ID


class DashboardApi:
    """
    Dashboard API 관련 요청을 담당하는 클래스
    - 강의 리스트 조회
    - 학생 정보 조회
    - 과목별 학습 현황 조회
    - AI 분석 조회
    - 클래스룸 정보 조회
    """
    
    def __init__(self, api_client: ApiClient):
        """
        DashboardApi 초기화
        
        개념:
        - api_client: ApiClient 객체를 받아서 HTTP 요청에 사용
        - self: 클래스 자기 자신을 가리키는 키워드
        """
        self.client = api_client
    
    # ==================== 강의 리스트 조회 ====================
    def get_course_list(self, classroom_id=None, filter_title="%%", skip=0, count=40):
        """
        클래스룸의 강의 리스트를 조회합니다.
        
        개념:
        - classroom_id: 어떤 클래스룸의 강의를 볼지 지정 (기본값: config의 CLASSROOM_ID)
        - filter_title: 강의 제목 필터 ("%%"는 모든 강의를 의미)
        - skip: 건너뛸 개수 (페이지네이션용)
        - count: 가져올 개수
        
        Args:
            classroom_id (str, optional): 클래스룸 ID. 기본값은 config의 CLASSROOM_ID
            filter_title (str): 강의 제목 필터. 기본값 "%%"
            skip (int): 건너뛸 개수. 기본값 0
            count (int): 가져올 개수. 기본값 40
        
        Returns:
            Response: requests 라이브러리의 Response 객체
        """
        if classroom_id is None:
            classroom_id = CLASSROOM_ID
        
        # 엔드포인트 구성
        endpoint = f"/classroom/{classroom_id}/course"
        url = f"{BASE_CLASSROOM_URL}{endpoint}"
        
        # 쿼리 파라미터 (URL 뒤에 ?key=value 형태로 붙는 값들)
        params = {
            'filter_title': filter_title,
            'skip': skip,
            'count': count
        }
        
        # GET 요청 실행
        return self.client.session.get(url, params=params)
    
    # ==================== 학생 정보 조회 ====================
    def get_student_info(self, student_id=None, classroom_id=None):
        """
        학생의 정보, 학습 진행률, 점수를 조회합니다.
        
        개념:
        - student_id: 조회할 학생의 ID
        - classroom_id: 어떤 클래스룸에서의 정보를 볼지 지정
        
        Args:
            student_id (str, optional): 학생 ID. 기본값은 config의 STUDENT_ID
            classroom_id (str, optional): 클래스룸 ID. 기본값은 config의 CLASSROOM_ID
        
        Returns:
            Response: requests 라이브러리의 Response 객체
        """
        if student_id is None:
            student_id = STUDENT_ID
        if classroom_id is None:
            classroom_id = CLASSROOM_ID
        
        # 엔드포인트 구성
        endpoint = f"/student/{student_id}"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        # 쿼리 파라미터
        params = {
            'classroom_id': classroom_id
        }
        
        # GET 요청 실행
        return self.client.session.get(url, params=params)
    
    # ==================== 과목별 학습 현황 조회 ====================
    def get_course_progress_list(self, student_id=None, classroom_id=None, offset=0, count=5):
        """
        학생의 과목별 학습 현황을 조회합니다.
        
        개념:
        - offset: 건너뛸 개수 (skip과 비슷하지만 API마다 이름이 다를 수 있음)
        - count: 가져올 개수
        
        Args:
            student_id (str, optional): 학생 ID. 기본값은 config의 STUDENT_ID
            classroom_id (str, optional): 클래스룸 ID. 기본값은 config의 CLASSROOM_ID
            offset (int): 건너뛸 개수. 기본값 0
            count (int): 가져올 개수. 기본값 5
        
        Returns:
            Response: requests 라이브러리의 Response 객체
        """
        if student_id is None:
            student_id = STUDENT_ID
        if classroom_id is None:
            classroom_id = CLASSROOM_ID
        
        # 엔드포인트 구성
        endpoint = f"/student/{student_id}/course"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        # 쿼리 파라미터
        params = {
            'classroom_id': classroom_id,
            'offset': offset,
            'count': count
        }
        
        # GET 요청 실행
        return self.client.session.get(url, params=params)
    
    # ==================== AI 분석 조회 ====================
    def get_ai_analysis(self, task_id):
        """
        AI 분석 결과를 조회합니다.
        
        개념:
        - task_id: 분석 작업의 고유 ID
        
        Args:
            task_id (str): 작업 ID
        
        Returns:
            Response: requests 라이브러리의 Response 객체
        """
        # 엔드포인트 구성
        endpoint = f"/task/{task_id}"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        # GET 요청 실행 (파라미터 없음)
        return self.client.session.get(url)
    
    # ==================== 클래스룸 정보 조회 ====================
    def get_classroom_info(self, classroom_id=None):
        """
        클래스룸의 상세 정보를 조회합니다.
        
        개념:
        - classroom_id: 조회할 클래스룸의 ID
        
        Args:
            classroom_id (str, optional): 클래스룸 ID. 기본값은 config의 CLASSROOM_ID
        
        Returns:
            Response: requests 라이브러리의 Response 객체
        """
        if classroom_id is None:
            classroom_id = CLASSROOM_ID
        
        # 엔드포인트 구성
        endpoint = f"/classroom/{classroom_id}"
        url = f"{BASE_DASHBOARD_URL}{endpoint}"
        
        # GET 요청 실행 (파라미터 없음)
        return self.client.session.get(url)