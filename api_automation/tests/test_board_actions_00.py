import pytest
import allure
import sys
import os
import time

# 경로 설정
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_actions_api import BoardActionsApi
from api_automation.utils.api_client import ApiClient

@pytest.fixture
def board_actions_api():
    return BoardActionsApi(ApiClient())

@allure.feature("게시판 API 테스트 - 액션(CUD & 좋아요)")
class TestBoardActions:

    # [TC-BD-01] 게시글 등록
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
        assert data.get("_result", {}).get("status") == "ok"
        assert "board_article_id" in data

    # [TC-BD-02] 게시글 수정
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
        assert str(data["board_article_id"]) == payload["board_article_id"]

    # [TC-BD-03] 게시글 등록 - 제목 누락 (예외)
    @allure.id("TC-BD-03")
    def test_create_article_no_title(self, board_actions_api):
        payload = {"content": "제목이 없는 게시글", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        response = board_actions_api.edit_article(payload)
        assert response.json().get("_result", {}).get("status") == "fail"

    # [TC-BD-04] 게시글 등록 - 본문 누락 (예외)
    @allure.id("TC-BD-04")
    def test_create_article_no_content(self, board_actions_api):
        payload = {"title": "본문이 없는 게시글", "is_secret": "false", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        response = board_actions_api.edit_article(payload)
        assert response.json().get("_result", {}).get("status") == "fail"

    # [TC-BD-05] 댓글 작성
    @allure.id("TC-BD-05")
    @allure.story("댓글 작성")
    def test_add_comment(self, board_actions_api):
        payload = {"board_article_id": "67214", "content": "TC-BD-05 신규 댓글"}
        response = board_actions_api.edit_comment(payload)
        data = response.json()
        assert response.status_code == 200
        assert "article_comment_id" in data

    # [TC-BD-06] 댓글 수정
    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_edit_comment(self, board_actions_api):
        payload = {"board_article_id": "67214", "article_comment_id": "38126", "content": "TC-BD-06 수정 내용"}
        response = board_actions_api.edit_comment(payload)
        data = response.json()
        assert response.status_code == 200
        assert str(data["article_comment_id"]) == payload["article_comment_id"]

    # [TC-BD-07] 댓글 작성 - 내용 누락 (예외)
    @allure.id("TC-BD-07")
    def test_add_comment_no_content(self, board_actions_api):
        payload = {"board_article_id": "67214"}
        response = board_actions_api.edit_comment(payload)
        assert response.json().get("_result", {}).get("status") == "fail"

    # [TC-BD-08] 댓글 작성 - 게시글 ID 누락 (예외)
    @allure.id("TC-BD-08")
    def test_add_comment_no_article_id(self, board_actions_api):
        payload = {"content": "게시글 ID가 없는 댓글"}
        response = board_actions_api.edit_comment(payload)
        assert response.json().get("_result", {}).get("status") == "fail"

    # [TC-BD-09] 게시글 삭제
    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        # 1. 삭제용 게시글 생성 (포스트맨 필수값 title, content, is_secret, classroom_id 포함)
        setup_payload = {
            "title": f"삭제용_{int(time.time())}", 
            "content": "삭제테스트", 
            "is_secret": "false", 
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        setup_res = board_actions_api.edit_article(setup_payload).json()
        
        # 문법 오류가 났던 지점 수정 (not in)
        if "board_article_id" not in setup_res:
            pytest.fail(f"삭제 테스트를 위한 게시글 생성 실패: {setup_res}")
            
        target_id = str(setup_res["board_article_id"])
        
        # 2. 삭제 실행 (포스트맨 방식: board_article_id만 전송)
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # [TC-BD-10] 댓글 삭제
    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        setup_res = board_actions_api.edit_comment({"board_article_id": "67214", "content": "삭제용 댓글"}).json()
        target_comment_id = str(setup_res["article_comment_id"])
        
        response = board_actions_api.delete_comment("67214", target_comment_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # [TC-BD-11] 게시글 좋아요 추가
    @allure.id("TC-BD-11")
    @allure.story("게시글 좋아요 추가")
    def test_add_article_like(self, board_actions_api):
        response = board_actions_api.add_article_like("67214")
        assert response.json().get("_result", {}).get("status") == "ok"

    # [TC-BD-12] 게시글 좋아요 취소
    @allure.id("TC-BD-12")
    @allure.story("게시글 좋아요 취소")
    def test_delete_article_like(self, board_actions_api):
        response = board_actions_api.delete_article_like("67214")
        assert response.json().get("_result", {}).get("status") == "ok"

    # [TC-BD-13] 댓글 좋아요 추가
    @allure.id("TC-BD-13")
    @allure.story("댓글 좋아요 추가")
    def test_add_comment_like(self, board_actions_api):
        response = board_actions_api.add_comment_like("67214", "38126")
        assert response.json().get("_result", {}).get("status") == "ok"

    # [TC-BD-14] 댓글 좋아요 취소
    @allure.id("TC-BD-14")
    @allure.story("댓글 좋아요 취소")
    def test_delete_comment_like(self, board_actions_api):
        response = board_actions_api.delete_comment_like("67214", "38126")
        assert response.json().get("_result", {}).get("status") == "ok"