# 파일명: test_board_actions_00.py
# 작성자: 김나라
# 작성일: 2026/02/05
# 대분류: 게시판 페이지
# 목적: 게시판 사용자 액션 API 테스트 (게시글 CUD, 댓글 CRUD, 좋아요/좋아요취소 )

import pytest
import allure
import sys
import os

# 경로 설정
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_actions_api import BoardApi # 조회를 위해 추가
from api_automation.apis.board_actions_api import BoardActionsApi
from api_automation.utils.api_client import ApiClient

@pytest.fixture
def board_actions_api():
    return BoardActionsApi(ApiClient())

@allure.feature("게시판 API 테스트 - 액션(CUD)")
class TestBoardActions:

    # [TC-BD-01] 게시글 등록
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
    @allure.story("게시글 등록 - 제목 미입력")
    def test_create_article_no_title(self, board_actions_api):
        payload = {"content": "제목이 없는 게시글", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        response = board_actions_api.edit_article(payload)
        assert response.json().get("_result", {}).get("status") == "fail"

    # [TC-BD-04] 게시글 등록 - 본문 누락 (예외)
    @allure.id("TC-BD-04")
    @allure.story("게시글 등록 - 본문 미입력")
    def test_create_article_no_content(self, board_actions_api):
        payload = {"title": "본문이 없는 게시글", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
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
    @allure.story("댓글 작성 - 내용 미입력")
    def test_add_comment_no_content(self, board_actions_api):
        payload = {"board_article_id": "67214"}
        response = board_actions_api.edit_comment(payload)
        assert response.json().get("_result", {}).get("status") == "fail"

    # [TC-BD-08] 댓글 작성 - 게시글 ID 누락 (예외)
    @allure.id("TC-BD-08")
    @allure.story("댓글 작성 - 게시글 ID 미입력")
    def test_add_comment_no_article_id(self, board_actions_api):
        payload = {"content": "게시글 ID가 없는 댓글"}
        response = board_actions_api.edit_comment(payload)
        assert response.json().get("_result", {}).get("status") == "fail"

    # [TC-BD-09] 게시글 삭제 (실시간 생성 후 삭제로 성공 보장)
    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        # 1. 삭제할 글을 먼저 생성
        setup_payload = {"title": "삭제용", "content": "삭제테스트", "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"}
        setup_res = board_actions_api.edit_article(setup_payload).json()
        target_id = str(setup_res["board_article_id"])
        
        # 2. 방금 만든 글 삭제
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # [TC-BD-10] 댓글 삭제 (실시간 생성 후 삭제로 성공 보장)
    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        # 1. 삭제할 댓글을 먼저 생성
        setup_payload = {"board_article_id": "67214", "content": "삭제용 댓글"}
        setup_res = board_actions_api.edit_comment(setup_payload).json()
        target_comment_id = str(setup_res