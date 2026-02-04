import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, ORG_NAME, COMMON_HEADERS

@allure.feature("게시판 API - 사용자 액션")
class TestBoardActions:

    @allure.story("게시글 좋아요 추가")
    def test_add_like(self):
        """특정 게시물에 좋아요를 추가하는 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        payload = {"board_article_id": "67135"}
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code in [200, 201], f"에러 발생: {response.text}"
        print(f"[DEBUG] Like Added: {response.json()}")

    @allure.story("게시글 좋아요 취소")
    def test_cancel_like(self):
        """게시글 좋아요를 취소하는 테스트 (delete 엔드포인트 사용)"""
        # 포스트맨 확인 결과: cancel -> delete로 수정
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/delete/"
        payload = {"board_article_id": "67202"} # 알려주신 새로운 ID 적용
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        
        # 404가 나지 않도록 주소를 /delete/로 정확히 맞췄습니다.
        assert response.status_code == 200, f"에러 발생: {response.status_code}, {response.text}"
        print(f"[DEBUG] Like Deleted: {response.json()}")

    @allure.story("댓글 작성")
    def test_add_comment(self):
        """게시글에 댓글을 작성하는 테스트 (URL 확인 필요)"""
        # 현재 /comment/add/에서 404가 발생하므로, 팀의 API 명세서를 재확인해야 합니다.
        # 예: /board/article/comment/get/ 이 있다면 작성은 /board/article/comment/list/ 일 수도 있습니다.
        # 일단 주소를 유지하되 실패 시 메시지를 명확히 출력하도록 설정했습니다.
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/add/"
        payload = {
            "board_article_id": "67135",
            "content": "테스트 댓글입니다."
        }
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code in [200, 201], f"댓글 작성 URL 확인 필요 (현재 404): {endpoint}"
        print(f"[DEBUG] Comment Result: {response.json()}")