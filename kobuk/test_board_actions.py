import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, ORG_NAME, COMMON_HEADERS

@allure.feature("게시판 API - 사용자 액션")
class TestBoardActions:

    @allure.story("게시글 등록 및 수정")
    def test_article_lifecycle(self):
        """게시글을 등록하고 제목을 수정하는 테스트"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        
        # 1. 등록 (ID 없이 호출)
        payload_create = {
            "title": "kobuk 신규 게시글 88",
            "content": "api 자동화 테스트 내용",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        res_create = requests.post(url, headers=COMMON_HEADERS, data=payload_create)
        article_id = res_create.json().get("board_article_id")

        # 2. 수정 (ID 포함하여 호출)
        payload_update = payload_create.copy()
        payload_update.update({"board_article_id": article_id, "title": "kobuk 포스트맨 등록 59"})
        res_update = requests.post(url, headers=COMMON_HEADERS, data=payload_update)
        
        assert res_update.status_code == 200
        assert res_update.json().get("_result", {}).get("status") == "ok"

    @allure.story("댓글 작성 및 수정")
    def test_comment_lifecycle(self):
        """댓글을 작성하고 내용을 수정하는 테스트 (포스트맨 image_6b8725 반영)"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        article_id = "67203" # 테스트 대상 게시글 ID
        
        # 1. 댓글 작성
        payload_add = {
            "board_article_id": article_id,
            "content": "최초 댓글 작성"
        }
        res_add = requests.post(url, headers=COMMON_HEADERS, data=payload_add)
        comment_id = res_add.json().get("article_comment_id") # ID는 최상위에 위치

        # 2. 댓글 수정 (ID와 새로운 내용을 포함)
        payload_edit = {
            "board_article_id": article_id,
            "article_comment_id": comment_id,
            "content": "댓글 수정 테스트 123 (수정됨)"
        }
        res_edit = requests.post(url, headers=COMMON_HEADERS, data=payload_edit)
        
        assert res_edit.status_code == 200
        assert res_edit.json().get("_result", {}).get("status") == "ok"
        print(f"[DEBUG] Comment Updated Success: {comment_id}")

    @allure.story("댓글 삭제")
    def test_delete_comment(self):
        """특정 댓글을 삭제하는 테스트 (포스트맨 image_6a9eff 반영)"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/delete/"
        payload = {"article_comment_id": "38081"} # 실제 존재하는 ID 필요
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.story("게시글 삭제")
    def test_delete_article(self):
        """게시글을 삭제하는 테스트 (포스트맨 image_6a9ebf 반영)"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/delete/"
        payload = {"board_article_id": "67204"}
        
        response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"