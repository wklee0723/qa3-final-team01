import pytest
import allure
from api_automation.utils.config import BASE_REST_URL, ORG_NAME

@allure.feature("게시판 API - 사용자 액션")
class TestBoardActions:

    @allure.story("게시글 좋아요 추가")
    def test_add_like(self):
        """특정 게시물에 좋아요를 추가하는 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        payload = {"board_article_id": "67135"}
        
        # 팁: COMMON_HEADERS와 requests를 직접 써도 되지만, 
        # 팀 공통 모듈인 api_client를 쓰면 로그가 더 예쁘게 남을 수 있습니다.
        import requests
        from api_automation.utils.config import COMMON_HEADERS
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code in [200, 201]
        print(f"[DEBUG] Like Added: {response.json()}")

    @allure.story("게시글 좋아요 취소")
    def test_cancel_like(self):
        """게시글 좋아요를 취소하는 테스트 (URL 확인 필요)"""
        # 보통 취소는 cancel/ 혹은 delete/ 등의 경로를 가집니다.
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/cancel/"
        payload = {"board_article_id": "67135"}
        
        from api_automation.utils.config import COMMON_HEADERS
        import requests
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        print(f"[DEBUG] Like Cancelled: {response.json()}")

    @allure.story("댓글 작성")
    def test_add_comment(self):
        """게시글에 댓글을 작성하는 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/add/"
        payload = {
            "board_article_id": "67135",
            "content": "테스트 댓글입니다. (Gemini 작성)"
        }
        
        from api_automation.utils.config import COMMON_HEADERS
        import requests
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code in [200, 201]
        print(f"[DEBUG] Comment Result: {response.json()}")