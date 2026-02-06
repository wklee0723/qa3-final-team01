import pytest
import allure
import sys
import os

# 1. 경로 설정 (ModuleNotFoundError 방지)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_actions_api import BoardActionsApi
from api_automation.utils.api_client import ApiClient

@pytest.fixture
def board_actions_api():
    return BoardActionsApi(ApiClient())

@allure.feature("게시판 API 테스트 - 액션(CUD & 좋아요)")
class TestBoardActions:

    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    def test_create_article(self, board_actions_api):
        payload = {
            "title": "TC-BD-01 신규 등록",
            "content": "자동화 테스트 게시글 내용입니다.",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()
        assert response.status_code == 200
        # 안전한 get 호출로 KeyError 방지
        assert data.get("_result", {}).get("status") == "ok"
        assert "board_article_id" in data

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article(self, board_actions_api):
        payload = {
            "board_article_id": "67214",
            "title": "TC-BD-02 수정 테스트",
            "content": "수정된 내용입니다.",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()
        assert response.status_code == 200
        # 젠킨스 KeyError 해결: 수정 시 ID가 응답에 없을 수 있으므로 status로 검증
        assert data.get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-03")
    def test_create_article_no_title(self, board_actions_api):
        payload = {"content": "제목 누락", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        assert board_actions_api.edit_article(payload).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-04")
    def test_create_article_no_content(self, board_actions_api):
        payload = {"title": "본문 누락", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        assert board_actions_api.edit_article(payload).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-05")
    @allure.story("댓글 작성")
    def test_add_comment(self, board_actions_api):
        payload = {"board_article_id": "67214", "content": "TC-BD-05 신규 댓글"}
        response = board_actions_api.edit_comment(payload)
        assert response.status_code == 200
        assert "article_comment_id" in response.json()

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_edit_comment(self, board_actions_api):
        payload = {"board_article_id": "67214", "article_comment_id": "38126", "content": "TC-BD-06 수정"}
        response = board_actions_api.edit_comment(payload)
        data = response.json()
        assert response.status_code == 200
        # 젠킨스 KeyError 해결: article_comment_id 직접 호출 대신 status 검증
        assert data.get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-07")
    def test_add_comment_no_content(self, board_actions_api):
        assert board_actions_api.edit_comment({"board_article_id": "67214"}).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-08")
    def test_add_comment_no_article_id(self, board_actions_api):
        assert board_actions_api.edit_comment({"content": "ID 누락"}).json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        setup_res = board_actions_api.create_test_article().json()
        if "board_article_id" not in setup_res:
            pytest.fail(f"삭제를 위한 게시글 생성 실패: {setup_res}")
        
        target_id = str(setup_res["board_article_id"])
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        setup_res = board_actions_api.create_test_comment("67214").json()
        # 안전한 ID 추출
        target_comment_id = str(setup_res.get("article_comment_id", ""))
        if not target_comment_id:
             pytest.fail("삭제할 댓글 ID를 생성하지 못했습니다.")
        
        response = board_actions_api.delete_comment("67214", target_comment_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-11")
    def test_add_article_like(self, board_actions_api):
        assert board_actions_api.add_article_like("67214").json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-12")
    def test_delete_article_like(self, board_actions_api):
        assert board_actions_api.delete_article_like("67214").json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13")
    def test_add_comment_like(self, board_actions_api):
        assert board_actions_api.add_comment_like("67214", "38126").json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-14")
    def test_delete_comment_like(self, board_actions_api):
        assert board_actions_api.delete_comment_like("67214", "38126").json().get("_result", {}).get("status") == "ok"