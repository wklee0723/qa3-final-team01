# 파일명: test_board_actions_00.py
# 작성자: 김나라
# 작성일: 2026/02/05
# 대분류: 게시판 페이지
# 목적: 게시글 및 댓글의 생성, 수정, 삭제 기능 검증 (서버 응답 규격 반영본)

import pytest
import allure
import pprint
import sys
import os

# 1. 경로 설정 (ModuleNotFoundError 방지)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_actions_api import BoardActionsApi
from api_automation.utils.api_client import ApiClient

@pytest.fixture
def board_actions_api():
    return BoardActionsApi(ApiClient())

@allure.feature("게시판 API 테스트 - 액션(CUD)")
class TestBoardActions:

    # ======= [TC-BD-01] 게시글 등록 =======
    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    def test_create_article(self, board_actions_api):
        """정상 케이스: 신규 게시글 등록 및 생성된 ID 필드 검증"""
        payload = {
            "title": "TC-BD-01 신규 등록",
            "content": "API 자동화 테스트 게시글 작성합니다.",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()
        
        assert response.status_code == 200
        assert data.get("_result", {}).get("status") == "ok"
        # 수정: 서버는 'board_article' 객체 대신 'board_article_id' 필드를 반환함
        assert "board_article_id" in data 

    # ======= [TC-BD-02] 게시글 수정 =======
    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article(self, board_actions_api):
        """정상 케이스: 기존 게시글 수정 및 응답 ID 일치 여부 검증"""
        payload = {
            "board_article_id": "67214",
            "title": "kobuk 포스트맨 등록 110",
            "content": "api 테스트로 수정된 내용입니다.",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()

        assert response.status_code == 200
        assert data.get("_result", {}).get("status") == "ok"
        # 수정: KeyError 방지를 위해 1단계 depth인 'board_article_id' 직접 참조
        assert str(data["board_article_id"]) == payload["board_article_id"]

    # ======= [TC-BD-05] 댓글 작성 =======
    @allure.id("TC-BD-05")
    @allure.story("댓글 작성")
    def test_add_comment(self, board_actions_api):
        """정상 케이스: 댓글 작성 후 생성된 comment_id 필드 검증"""
        payload = {"board_article_id": "67214", "content": "TC-BD-05 신규 댓글"}
        response = board_actions_api.edit_comment(payload)
        data = response.json()

        assert response.status_code == 200
        assert data.get("_result", {}).get("status") == "ok"
        # 수정: 실제 서버 응답 필드명인 'article_comment_id' 사용
        assert "article_comment_id" in data 

    # ======= [TC-BD-06] 댓글 수정 =======
    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_edit_comment(self, board_actions_api):
        """정상 케이스: 댓글 수정 반영 여부 검증"""
        payload = {
            "board_article_id": "67214",
            "article_comment_id": "38126",
            "content": "TC-BD-06 수정 내용"
        }
        response = board_actions_api.edit_comment(payload)
        data = response.json()

        assert response.status_code == 200
        assert data.get("_result", {}).get("status") == "ok"
        # 수정: 계층 구조 에러 방지를 위해 'article_comment_id' 직접 비교
        assert str(data["article_comment_id"]) == payload["article_comment_id"]

    # ======= [TC-BD-09] 게시글 삭제 =======
    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        """삭제 시도 및 응답 확인 (실패 시 원인 로그 출력)"""
        article_id = "67203"
        response = board_actions_api.delete_article(article_id)
        data = response.json()

        print(f"\n[DEBUG TC-BD-09] 삭제 응답: {data}") # 실패 원인 파악을 위한 로그
        assert response.status_code == 200
        # 삭제 실패(fail)가 뜬다면 article_id가 이미 삭제되었는지 확인이 필요합니다.
        assert data.get("_result", {}).get("status") == "ok"

    # ======= [TC-BD-10] 댓글 삭제 =======
    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        """댓글 삭제 시도 및 응답 확인"""
        article_id = "67214"
        comment_id = "38129"
        response = board_actions_api.delete_comment(article_id, comment_id)
        data = response.json()

        print(f"\n[DEBUG TC-BD-10] 댓글 삭제 응답: {data}")
        assert response.status_code == 200
        assert data.get("_result", {}).get("status") == "ok"