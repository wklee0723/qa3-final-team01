#파일명: board_api.py
#작성자: 김나라
#작성일: 26/2/5
#대분류: 게시판 메뉴
#목적: 게시판 접속 & 게시글 조회 (정상/엣지) API 테스트 코드



from api_automation.utils.config import BASE_REST_URL, ORG_NAME

class BoardApi:
    def __init__(self, api_client):
        self.client = api_client  # conftest에서 생성된 ApiClient 세션 사용

    def get_course_info(self, course_id):
        """TC-BD-15: 코스 정보 조회"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/course/get/"
        params = {"course_id": course_id}
        return self.client.session.get(url, params=params)

    def get_board_article_detail(self, article_id):
        """TC-BD-16: 게시글 상세 조회"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/"
        params = {"board_article_id": article_id}
        return self.client.session.get(url, params=params)