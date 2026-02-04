import pytest
import allure
from api_automation.apis.board_actions_api import BoardActionsApi

@pytest.fixture
def board_actions_api(api_client):
    """Board Actions API 사용을 위한 fixture"""
    return BoardActionsApi(api_client)

@allure.feature("게시판 API - 사용자 액션 통합")
class TestBoardActions:

    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    def test_create_article(self, board_actions_api):
        payload = {
            "title": "TC-BD-01 신규 등록",
            "content": "자동화 테스트 게시글",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = board_actions_api.edit_article(payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article(self, board_actions_api):
        payload = {
            "board_article_id": "67213",
            "title": "kobuk 포스트맨 등록 100",
            "content": "api 테스트로 수정된 내용입니다.",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = board_actions_api.edit_article(payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-03")
    @allure.story("게시글 좋아요 추가")
    def test_add_article_like(self, board_actions_api):
        response = board_actions_api.add_article_like("67213")
        assert response.status_code == 200

    @allure.id("TC-BD-04")
    @allure.story("게시글 좋아요 취소")
    def test_delete_article_like(self, board_actions_api):
        response = board_actions_api.delete_article_like("67208")
        assert response.status_code == 200

    @allure.id("TC-BD-05")
    @allure.story("댓글 작성")
    def test_add_comment(self, board_actions_api):
        payload = {"board_article_id": "67213", "content": "TC-BD-05 신규 댓글"}
        response = board_actions_api.edit_comment(payload)
        assert response.status_code == 200

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_edit_comment(self, board_actions_api):
        payload = {
            "board_article_id": "67213",
            "article_comment_id": "38121",
            "content": "TC-BD-06 수정 내용"
        }
        response = board_actions_api.edit_comment(payload)
        assert response.status_code == 200

    @allure.id("TC-BD-07")
    @allure.story("댓글 좋아요 추가")
    def test_add_comment_like(self, board_actions_api):
        response = board_actions_api.add_comment_like("67213", "38122")
        assert response.status_code == 200

    @allure.id("TC-BD-08")
    @allure.story("댓글 좋아요 취소")
    def test_delete_comment_like(self, board_actions_api):
        response = board_actions_api.delete_comment_like("67213", "38123")
        assert response.status_code == 200

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        response = board_actions_api.delete_article("67212")
        assert response.status_code == 200

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        response = board_actions_api.delete_comment("67213", "38124")
        assert response.status_code == 200