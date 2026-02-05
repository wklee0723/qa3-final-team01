import pytest
import allure
import sys
import os
import time # 랜덤 제목 생성을 위해 추가

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_actions_api import BoardActionsApi
from api_automation.utils.api_client import ApiClient

@pytest.fixture
def board_actions_api():
    return BoardActionsApi(ApiClient())

@allure.feature("게시판 API 테스트 - 전체 액션")
class TestBoardActions:

    # [01~08] 생략 없이 모두 포함 (기존 성공 확인된 로직)
    @allure.id("TC-BD-01")
    def test_create_article(self, board_actions_api):
        payload = {"title": "TC-BD-01 등록", "content": "내용", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        res = board_actions_api.edit_article(payload).json()
        assert "board_article_id" in res

    @allure.id("TC-BD-02")
    def test_update_article(self, board_actions_api):
        payload = {"board_article_id": "67214", "title": "수정", "content": "내용", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        res = board_actions_api.edit_article(payload).json()
        assert str(res["board_article_id"]) == "67214"

    @allure.id("TC-BD-03")
    def test_create_article_no_title(self, board_actions_api):
        assert board_actions_api.edit_article({"content": "x", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-04")
    def test_create_article_no_content(self, board_actions_api):
        assert board_actions_api.edit_article({"title": "x", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-05")
    def test_add_comment(self, board_actions_api):
        res = board_actions_api.edit_comment({"board_article_id": "67214", "content": "댓글"}).json()
        assert "article_comment_id" in res

    @allure.id("TC-BD-06")
    def test_edit_comment(self, board_actions_api):
        res = board_actions_api.edit_comment({"board_article_id": "67214", "article_comment_id": "38126", "content": "수정"}).json()
        assert str(res["article_comment_id"]) == "38126"

    @allure.id("TC-BD-07")
    def test_add_comment_no_content(self, board_actions_api):
        assert board_actions_api.edit_comment({"board_article_id": "67214"}).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-08")
    def test_add_comment_no_article_id(self, board_actions_api):
        assert board_actions_api.edit_comment({"content": "x"}).json().get("_result", {}).get("status") == "fail"

    # [09] 게시글 삭제 (KeyError 방지 로직 추가)
    @allure.id("TC-BD-09")
    def test_delete_article(self, board_actions_api):
        # 중복 방지를 위해 제목에 현재 시간 추가
        setup_payload = {"title": f"삭제용_{int(time.time())}", "content": "삭제테스트", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        setup_res = board_actions_api.edit_article(setup_payload).json()
        
        if "board_article_id" not in setup_res:
            pytest.fail(f"글 생성 실패로 삭제 테스트 불가: {setup_res}")
            
        target_id = str(setup_res["board_article_id"])
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # [10] 댓글 삭제
    @allure.id("TC-BD-10")
    def test_delete_comment(self, board_actions_api):
        setup_res = board_actions_api.edit_comment({"board_article_id": "67214", "content": "삭제용댓글"}).json()
        if "article_comment_id" not in setup_res:
            pytest.fail(f"댓글 생성 실패로 삭제 테스트 불가: {setup_res}")
        
        target_comment_id = str(setup_res["article_comment_id"])
        response = board_actions_api.delete_comment("67214", target_comment_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # [11~14] 좋아요 관련 케이스 (반드시 포함 확인)
    @allure.id("TC-BD-11")
    @allure.story("게시글 좋아요")
    def test_like_article(self, board_actions_api):
        assert board_actions_api.set_article_like("67214", is_like=True).json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-12")
    @allure.story("게시글 좋아요 취소")
    def test_unlike_article(self, board_actions_api):
        assert board_actions_api.set_article_like("67214", is_like=False).json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13")
    @allure.story("댓글 좋아요")
    def test_like_comment(self, board_actions_api):
        assert board_actions_api.set_comment_like("38126", is_like=True).json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-14")
    @allure.story("댓글 좋아요 취소")
    def test_unlike_comment(self, board_actions_api):
        assert board_actions_api.set_comment_like("38126", is_like=False).json().get("_result", {}).get("status") == "ok"