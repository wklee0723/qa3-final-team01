import pytest
import allure
import sys
import os

# 경로 설정
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_actions_api import BoardActionsApi
from api_automation.utils.api_client import ApiClient

@pytest.fixture
def board_actions_api():
    return BoardActionsApi(ApiClient())

@allure.feature("게시판 API 테스트 - 액션(CUD & Like)")
class TestBoardActions:

    # [TC-BD-01 ~ 10] 기존 케이스 유지 (생략 없이 포함)
    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    def test_create_article(self, board_actions_api):
        payload = {"title": "TC-BD-01 신규 등록", "content": "자동화 테스트", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        response = board_actions_api.edit_article(payload)
        assert response.status_code == 200
        assert "board_article_id" in response.json()

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article(self, board_actions_api):
        payload = {"board_article_id": "67214", "title": "TC-BD-02 수정", "content": "수정내용", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        response = board_actions_api.edit_article(payload)
        assert str(response.json()["board_article_id"]) == "67214"

    @allure.id("TC-BD-03")
    def test_create_article_no_title(self, board_actions_api):
        payload = {"content": "제목없음", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        assert board_actions_api.edit_article(payload).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-04")
    def test_create_article_no_content(self, board_actions_api):
        payload = {"title": "본문없음", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        assert board_actions_api.edit_article(payload).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-05")
    @allure.story("댓글 작성")
    def test_add_comment(self, board_actions_api):
        payload = {"board_article_id": "67214", "content": "TC-BD-05 댓글"}
        response = board_actions_api.edit_comment(payload)
        assert "article_comment_id" in response.json()

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_edit_comment(self, board_actions_api):
        payload = {"board_article_id": "67214", "article_comment_id": "38126", "content": "수정댓글"}
        response = board_actions_api.edit_comment(payload)
        assert str(response.json()["article_comment_id"]) == "38126"

    @allure.id("TC-BD-07")
    def test_add_comment_no_content(self, board_actions_api):
        assert board_actions_api.edit_comment({"board_article_id": "67214"}).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-08")
    def test_add_comment_no_article_id(self, board_actions_api):
        assert board_actions_api.edit_comment({"content": "ID없음"}).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        setup_payload = {"title": "삭제용", "content": "삭제용", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        target_id = str(board_actions_api.edit_article(setup_payload).json()["board_article_id"])
        assert board_actions_api.delete_article(target_id).json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        setup_res = board_actions_api.edit_comment({"board_article_id": "67214", "content": "삭제용"}).json()
        assert board_actions_api.delete_comment("67214", str(setup_res["article_comment_id"])).json().get("_result", {}).get("status") == "ok"

    # ======= 추가된 좋아요 관련 케이스 (11~14) =======

    @allure.id("TC-BD-11")
    @allure.story("게시글 좋아요")
    def test_like_article(self, board_actions_api):
        article_id = "67214"
        response = board_actions_api.set_article_like(article_id, is_like=True)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-12")
    @allure.story("게시글 좋아요 취소")
    def test_unlike_article(self, board_actions_api):
        article_id = "67213"
        response = board_actions_api.set_article_like(article_id, is_like=False)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13")
    @allure.story("댓글 좋아요")
    def test_like_comment(self, board_actions_api):
        comment_id = "38127"
        response = board_actions_api.set_comment_like(comment_id, is_like=True)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-14")
    @allure.story("댓글 좋아요 취소")
    def test_unlike_comment(self, board_actions_api):
        comment_id = "38128"
        response = board_actions_api.set_comment_like(comment_id, is_like=False)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"