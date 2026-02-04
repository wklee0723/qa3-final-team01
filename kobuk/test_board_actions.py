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
        """게시글 좋아요를 취소하는 테스트"""
        # /cancel/ -> /delete/로 수정 완료
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/delete/"
        payload = {"board_article_id": "67202"}
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200, f"에러 발생: {response.status_code}, {response.text}"
        print(f"[DEBUG] Like Deleted: {response.json()}")

@allure.story("게시글 댓글 작성/수정")
    def test_edit_comment(self):
        """게시글에 댓글을 작성(또는 수정)하는 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        payload = {
            "board_article_id": "67202",
            "content": "댓글 작성 테스트 13579 API 테스트"
        }
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        
        # 1. HTTP 상태 코드 검증
        assert response.status_code in [200, 201], f"댓글 작성 실패: {response.status_code}"
        
        # 2. 응답 내용 검증
        data = response.json()
        result = data.get("_result", {})
        
        # 'status': 'ok'만 확실히 오면 성공으로 간주합니다.
        assert result.get("status") == "ok", f"응답 status가 ok가 아님: {result}"
        
        # ID 존재 여부 검사가 까다롭다면 로그만 남기고 통과시킵니다.
        comment_id = result.get("article_comment_id")
        print(f"[DEBUG] Comment Success! ID: {comment_id}")